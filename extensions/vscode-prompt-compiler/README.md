# Prompt Compiler for VS Code

This extension compiles a prompt through the local Prompt Compiler API, then opens a comparison view. It never calls an LLM or sends a prompt to an external service.

## Run locally

From the repository root, start the local adapter:

```bash
uv run uvicorn prompt_compiler.apps.api.main:app --host 127.0.0.1 --port 8765
```

Then, from this directory:

```bash
npm install
npm run compile
```

Open this folder in VS Code and press `F5` to launch an Extension Development Host. Run **Prompt Compiler: Compile and Compare Prompt** from the Command Palette.

For a multi-line prompt or prompt containing code, select it in an editor before running the command. Without a selection, the command opens a short prompt input box.

## Normal workflow

Use **Prompt Compiler: Compile and Submit Prompt**. It compiles the selected/input prompt and sends it directly to the configured default agent, without opening the comparison view. Use **Prompt Compiler: Show Last Compilation Details** only when you want to inspect the original prompt, compiled prompt, audit trail, and token/cost estimate afterwards.

## Comparison and cost

The view shows both prompt versions, applied rules, fenced-code count, estimated lexical tokens, and estimated input-cost savings. Configure the provider's input cost in **Prompt Compiler: Input Cost Per Million Tokens**. The displayed amount is an estimate, because providers tokenize and bill differently.

## Agent handoff

The comparison view can submit the reviewed compiled prompt to Codex CLI. It asks for confirmation and streams the agent's response to the matching **Prompt Compiler: Codex** output channel. Configure `promptCompiler.codexExecutable` if `codex` is not on your `PATH`. The default `promptCompiler.codexSandbox` setting is `read-only`; set it to `workspace-write` only when you intend Codex to change files in the open workspace.

For any other CLI-based coding agent, add a `promptCompiler.agentProfiles` setting with its executable and fixed arguments. Prompt Compiler supplies the compiled prompt through standard input and does not shell-interpolate it. For GUI-only agents, use **Copy compiled prompt** and paste the reviewed prompt into the agent chat.

The extension only permits loopback API endpoints by default. Remote endpoints require both HTTPS and an explicit `promptCompiler.allowRemoteEndpoint` opt-in.
