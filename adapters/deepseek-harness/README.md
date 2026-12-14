# MALTS for DeepSeek Harness

## Installation and discovery

Select `-Tool DeepSeekHarness` for a new installation or `-Tool AllIncluded` for the original five Hosts. Supply the actual `DSH_HOME` with `-ToolRootDeepSeekHarness`. It defaults to `~/.dsh`. For an existing installation supply all registered roots as described in [Update](../../docs/UPDATE.md#deepseek-harness-update).

| Check | Location |
|---|---|
| Entry and nine Skills | `AGENTS.md`, `MALTS_BOOT.md` and `skills/malts-*/SKILL.md` in the tool root. See [Usage](../../docs/USAGE.md#workflow-list) |
| Desktop MCP | `malts-default` in `profiles/desktop/cordis.patch.yml` uses `@deepseek-ai/dsh-mcp-client` with server name `malts` |
| Existing profiles | Keep `profiles/default` and other profiles. Check home `cordis.patch.yml` and explicit overrides for disabled entries |

The installation plan lists Desktop and existing profiles. A `default` patch alone cannot establish Desktop discovery. Reload the app and check `malts_installation`, selected workspace and Task. Review interpreter paths and permissions of project-specific entries before resolving conflicts. See [Installation](../../docs/INSTALL.md#deepseek-harness-installation).

## Project continuity

When local execution is allowed, enter the [weekly check](../../docs/UPDATE.md#team-update) with the original tool root. Use the returned version and workspace. Project selection preserves Desktop configuration. Resume Tasks, Phases and evidence without reinitializing or duplicating native Skills in the project.

## Execution and limits

The Desktop app owns the `desktop` profile. Delegation uses `dsh --profile headless` with a per-dispatch patch. Check model, permissions, tools and receipts separately. Keep Desktop, CLI, Web, process exit and task acceptance evidence distinct. Windows Desktop 0.2.0-rc.2 observations covered sessions, reopen, terminals and the associated backend. The 0.2.2-rc.5 checks covered standard and read-only project MCP. GUI cancellation and arbitrary external writer isolation remain unqualified. See [Scheduling](../../docs/AGENT_SCHEDULING.md).
