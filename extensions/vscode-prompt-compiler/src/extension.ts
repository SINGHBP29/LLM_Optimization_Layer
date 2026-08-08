import { spawn } from "child_process";
import * as vscode from "vscode";

interface CompileResult {
  original_prompt: string;
  compiled_prompt: string;
  changed: boolean;
  changes: Array<{ kind: string; detail: string }>;
  code_block_count: number;
  metrics: {
    original_tokens: number;
    compiled_tokens: number;
    saved_tokens: number;
    estimated_input_cost: number;
    estimated_saved_cost: number;
    input_cost_per_million_tokens: number;
    estimation_method: string;
  };
  cost_notice: string;
}

interface AgentProfile {
  id: string;
  label: string;
  command: string;
  args: string[];
}

export function activate(context: vscode.ExtensionContext): void {
  context.subscriptions.push(
    vscode.commands.registerCommand("promptCompiler.compilePrompt", async () => {
      const prompt = await getPrompt();
      if (!prompt) return;
      try {
        const result = await compile(prompt);
        await saveLastCompilation(context, result);
        showComparison(result);
      } catch (error) {
        showError(error);
      }
    }),
    vscode.commands.registerCommand("promptCompiler.submitPrompt", async () => {
      const prompt = await getPrompt();
      if (!prompt) return;
      try {
        const result = await compile(prompt);
        await saveLastCompilation(context, result);
        await handoffToAgent(result.compiled_prompt, vscode.workspace.getConfiguration("promptCompiler").get<string>("defaultAgentId")!);
      } catch (error) {
        showError(error);
      }
    }),
    vscode.commands.registerCommand("promptCompiler.showLastCompilation", () => {
      const result = context.globalState.get<CompileResult>("lastCompilation");
      if (!result) {
        void vscode.window.showInformationMessage("No compiled prompt is available yet.");
        return;
      }
      showComparison(result);
    }),
    vscode.commands.registerCommand("promptCompiler.checkService", async () => {
      try {
        await checkService();
        void vscode.window.showInformationMessage("Prompt Compiler local service is healthy.");
      } catch (error) {
        showError(error);
      }
    }),
  );
}

async function getPrompt(): Promise<string | undefined> {
  return selectedEditorPrompt() ?? vscode.window.showInputBox({
    prompt: "Enter a prompt (select editor text for multi-line prompts)",
    placeHolder: "Describe the coding task you want your agent to perform",
    ignoreFocusOut: true,
  });
}

async function saveLastCompilation(context: vscode.ExtensionContext, result: CompileResult): Promise<void> {
  await context.globalState.update("lastCompilation", result);
}

function selectedEditorPrompt(): string | undefined {
  const editor = vscode.window.activeTextEditor;
  if (!editor || editor.selection.isEmpty) return undefined;
  const selected = editor.document.getText(editor.selection);
  const isCode = !["plaintext", "markdown", "text"].includes(editor.document.languageId);
  if (vscode.workspace.getConfiguration("promptCompiler").get<boolean>("protectSelectedCode") && isCode) {
    return `\`\`\`${editor.document.languageId}\n${selected}\n\`\`\``;
  }
  return selected;
}

async function compile(prompt: string): Promise<CompileResult> {
  const endpoint = validatedEndpoint();
  await checkService(endpoint);
  const config = vscode.workspace.getConfiguration("promptCompiler");
  const response = await fetchWithTimeout(endpoint.toString(), {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      prompt,
      input_cost_per_million_tokens: config.get<number>("inputCostPerMillionTokens")!,
      remove_duplicate_sentences: config.get<boolean>("enableDuplicateRemoval")!,
      remove_safe_filler_prefixes: config.get<boolean>("enableFillerRemoval")!,
    }),
  });
  if (!response.ok) throw new Error(`Compiler API returned ${response.status}: ${await response.text()}`);
  return validateCompileResult(await response.json());
}

async function checkService(endpoint = validatedEndpoint()): Promise<void> {
  const response = await fetchWithTimeout(new URL("/health", endpoint).toString());
  if (!response.ok) throw new Error(`Compiler service health check returned ${response.status}.`);
  const body: unknown = await response.json();
  if (!isRecord(body) || body.status !== "ok" || body.llm_usage !== "none") {
    throw new Error("Compiler service returned an unexpected health response.");
  }
}

function validatedEndpoint(): URL {
  const config = vscode.workspace.getConfiguration("promptCompiler");
  let endpoint: URL;
  try { endpoint = new URL(config.get<string>("endpoint")!); } catch { throw new Error("Prompt Compiler endpoint is not a valid URL."); }
  const localHosts = new Set(["127.0.0.1", "localhost", "::1"]);
  if (!localHosts.has(endpoint.hostname) && (!config.get<boolean>("allowRemoteEndpoint") || endpoint.protocol !== "https:")) {
    throw new Error("Only loopback endpoints are allowed. Remote endpoints require HTTPS and explicit opt-in.");
  }
  return endpoint;
}

async function fetchWithTimeout(url: string, init?: RequestInit): Promise<Response> {
  const timeoutMs = vscode.workspace.getConfiguration("promptCompiler").get<number>("requestTimeoutMs")!;
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), timeoutMs);
  try { return await fetch(url, { ...init, signal: controller.signal }); }
  catch (error) {
    if (controller.signal.aborted) throw new Error(`Compiler service did not respond within ${timeoutMs} ms.`);
    throw error;
  } finally { clearTimeout(timeout); }
}

function validateCompileResult(value: unknown): CompileResult {
  if (!isRecord(value) || typeof value.original_prompt !== "string" || typeof value.compiled_prompt !== "string" || !Array.isArray(value.changes) || !isRecord(value.metrics) || typeof value.cost_notice !== "string" || typeof value.code_block_count !== "number" || typeof value.changed !== "boolean") {
    throw new Error("Compiler service returned an invalid response shape.");
  }
  return value as unknown as CompileResult;
}

function agentProfiles(): AgentProfile[] {
  const config = vscode.workspace.getConfiguration("promptCompiler");
  const codexSandbox = config.get<"read-only" | "workspace-write">("codexSandbox")!;
  const codex: AgentProfile = {
    id: "codex", label: `Codex (${codexSandbox})`, command: config.get<string>("codexExecutable")!,
    args: ["exec", "-s", codexSandbox, "--ephemeral", "-"],
  };
  const configured = config.get<unknown[]>("agentProfiles", []);
  const profiles = configured.flatMap(parseAgentProfile);
  return [codex, ...profiles];
}

function parseAgentProfile(value: unknown): AgentProfile[] {
  if (!isRecord(value) || typeof value.id !== "string" || typeof value.label !== "string" || typeof value.command !== "string") return [];
  const args = Array.isArray(value.args) && value.args.every((arg) => typeof arg === "string") ? value.args : [];
  return [{ id: value.id, label: value.label, command: value.command, args }];
}

function showComparison(result: CompileResult): void {
  const panel = vscode.window.createWebviewPanel("promptCompilerComparison", "Prompt Compiler: Comparison", vscode.ViewColumn.Beside, { enableScripts: true });
  panel.webview.html = comparisonHtml(result);
  panel.webview.onDidReceiveMessage((message: { command: string }) => {
    if (message.command === "copyCompiled") {
      void vscode.env.clipboard.writeText(result.compiled_prompt);
      void vscode.window.showInformationMessage("Compiled prompt copied to the clipboard.");
    }
    if (message.command === "handoffToAgent") void handoffToAgent(result.compiled_prompt);
  });
}

async function handoffToAgent(prompt: string, preferredId?: string): Promise<void> {
  const profiles = agentProfiles();
  const preferredProfile = preferredId ? profiles.find((profile) => profile.id === preferredId) : undefined;
  const profile = preferredProfile ?? await vscode.window.showQuickPick(profiles, { placeHolder: "Choose an agent to receive the compiled prompt" });
  if (!profile) return;
  if (vscode.workspace.getConfiguration("promptCompiler").get<boolean>("confirmAgentHandoff")) {
    const confirmation = await vscode.window.showWarningMessage(
      `Submit this compiled prompt to ${profile.label}? It may use that agent's configured account.`,
      { modal: true }, "Submit",
    );
    if (confirmation !== "Submit") return;
  }
  const channel = vscode.window.createOutputChannel(`Prompt Compiler: ${profile.label}`);
  channel.show(true);
  channel.appendLine(`Submitting compiled prompt to ${profile.label}...`);
  const child = spawn(profile.command, profile.args, { cwd: vscode.workspace.workspaceFolders?.[0]?.uri.fsPath, shell: false, windowsHide: true });
  child.stdout.on("data", (data: Buffer) => channel.append(data.toString()));
  child.stderr.on("data", (data: Buffer) => channel.append(data.toString()));
  child.on("error", (error) => channel.appendLine(`Failed to start agent: ${error.message}`));
  child.on("close", (code) => channel.appendLine(`\nAgent exited with code ${code ?? "unknown"}.`));
  child.stdin.write(prompt);
  child.stdin.end();
}

function comparisonHtml(result: CompileResult): string {
  const m = result.metrics;
  const cost = m.input_cost_per_million_tokens === 0 ? "Set Prompt Compiler: Input Cost Per Million Tokens to calculate currency savings." : `Estimated input cost saved: ${m.estimated_saved_cost.toFixed(6)} (configured currency).`;
  const changes = result.changes.length === 0 ? "No rules changed this prompt." : `<ul>${result.changes.map((change) => `<li>${escapeHtml(change.kind)}: ${escapeHtml(change.detail)}</li>`).join("")}</ul>`;
  return `<!doctype html><html><body><h1>Prompt comparison</h1><p>${result.changed ? "The compiled prompt differs from the original." : "No content change."}</p><div class="grid"><section><h2>Original</h2><textarea readonly>${escapeHtml(result.original_prompt)}</textarea></section><section><h2>Compiled</h2><textarea readonly>${escapeHtml(result.compiled_prompt)}</textarea><button id="copy">Copy compiled prompt</button><button id="handoff">Submit to an agent</button></section></div><h2>Impact</h2><table><tr><th></th><th>Original</th><th>Compiled</th><th>Saved</th></tr><tr><td>Estimated lexical tokens</td><td>${m.original_tokens}</td><td>${m.compiled_tokens}</td><td>${m.saved_tokens}</td></tr></table><p>${escapeHtml(cost)}</p><p><small>${escapeHtml(result.cost_notice)} Method: ${escapeHtml(m.estimation_method)}.</small></p><h2>Applied rules</h2>${changes}<p>Detected fenced code blocks: ${result.code_block_count}</p><script>const vscode=acquireVsCodeApi();document.getElementById('copy').onclick=()=>vscode.postMessage({command:'copyCompiled'});document.getElementById('handoff').onclick=()=>vscode.postMessage({command:'handoffToAgent'});</script><style>body{font-family:var(--vscode-font-family);padding:16px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}textarea{width:100%;height:260px;box-sizing:border-box;font-family:var(--vscode-editor-font-family)}button{margin:8px 8px 0 0}table{border-collapse:collapse}td,th{border:1px solid var(--vscode-editorWidget-border);padding:6px;text-align:left}</style></body></html>`;
}

function showError(error: unknown): void {
  const message = error instanceof Error ? error.message : String(error);
  void vscode.window.showErrorMessage(`Prompt Compiler: ${message}`);
}

function isRecord(value: unknown): value is Record<string, unknown> { return typeof value === "object" && value !== null; }

function escapeHtml(value: string): string {
  const replacements: Record<string, string> = { "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&#39;", "\"": "&quot;" };
  return value.replace(/[&<>'"]/g, (character) => replacements[character] ?? character);
}
