# Release and distribution

Prompt Compiler has two installable components:

1. The Python package exposes `prompt-compiler-server`, which starts the local API.
2. The VS Code extension provides the editor UI and agent handoff adapters.

## Local installation

Install the Python package from its source checkout:

```bash
uv sync
uv run prompt-compiler-server
```

Build and install the extension:

```bash
cd extensions/vscode-prompt-compiler
npm install
npm run package
code --install-extension prompt-compiler-0.1.0.vsix
```

## Agent profiles

All configured profiles receive the compiled prompt through standard input; no shell interpolation is used. The built-in Codex profile is read-only. Add another CLI agent only when its documentation confirms that it accepts prompt text on standard input.

To let Codex make edits, explicitly choose the workspace permission in VS Code settings:

```json
{
  "promptCompiler.codexSandbox": "workspace-write"
}
```

The extension asks for handoff confirmation before invoking the agent. Keep `read-only` for reviews and investigations.

```json
{
  "promptCompiler.agentProfiles": [
    {
      "id": "my-agent",
      "label": "My local coding agent",
      "command": "my-agent",
      "args": ["run", "--read-only", "-"]
    }
  ]
}
```

For GUI-only agents, use **Copy compiled prompt** and paste the reviewed result into the agent chat.

## Native agent chat limitation

The VS Code extension cannot universally intercept the Submit button inside another vendor's chat extension. The automatic path is therefore **Prompt Compiler: Compile and Submit Prompt**, which launches an installed CLI agent. Native in-chat interception requires a separate adapter using that vendor's supported extension API.

## Marketplace release checklist

- Create a Visual Studio Marketplace publisher and replace the `publisher` value in the extension manifest with its permanent ID.
- Replace the placeholder repository URL in the extension manifest.
- Run the full test suite and `npm run package`.
- Create a GitHub release containing the VSIX for private/manual installation.
- Publish with `npx vsce publish` only after publisher authentication is configured.

Marketplace publication cannot be automated from this repository without the owner's publisher identity and publishing credentials.
