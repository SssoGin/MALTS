# MALTS for Qoder International

## Choose the user installation

Select `-Tool Qoder` for a new installation. Its default user directory is `~/.qoder`. If the client uses `QODER_CONFIG_DIR`, pass that same absolute directory as `-ToolRootQoder`. To include Qoder with the five original Hosts, use `-Tool AllIncluded -ToolRootQoder (Join-Path $HOME '.qoder')`. For an existing installation, retain all its roots and add Qoder on a [version upgrade](../../docs/UPDATE.md#team-update). Check the plan before applying it.

| Check | Location |
|---|---|
| User instructions | Managed block in `AGENTS.md`, linked to `MALTS_BOOT.md`. Check [memory](https://docs.qoder.com/cli/memory) if a custom context filename is in use. |
| Nine workflows | `skills/malts-*/SKILL.md` points to the selected runtime. See [Skills](https://docs.qoder.com/cli/Skills) and [workflow list](../../docs/USAGE.md#workflow-list). |
| Standard MCP | `mcpServers.malts` under `settings.json`. Reload the [connector](https://docs.qoder.com/qoder/connectors) and query `malts_installation`. |

## Continue an existing Task

Use the original Host root for the weekly check in an opted-in workspace. Follow its selected runtime for this task, then verify the existing Phase, Task and evidence. Inspect user settings, project `.qoder/settings.json`, project `.mcp.json` and local `.qoder/settings.local.json` in that order. A later same-name entry replaces the earlier one. [Trust, approvals, plugins and command-line options](https://docs.qoder.com/cli/mcp-reference) can change what actually loads. Preserve user choices and other servers.

## Review capability

The optional [CLI](https://docs.qoder.com/cli/cli-reference) profile is limited to a single review in a separate directory with built-in tools, external MCP and session persistence disabled for the invocation. The profile is unqualified until independently verified. Local checks cover configuration, protocol samples and the read-only MALTS server. Desktop loading, authentication, credits, live model output and native session resumption require separate evidence. No writing Worker route is provided.
