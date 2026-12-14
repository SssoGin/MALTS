# MALTS for DeepSeek Harness Desktop

Use the selected `DSH_HOME` as the tool root. It defaults to `~/.dsh`.
The installer maintains its `AGENTS.md` block, `MALTS_BOOT.md`, native
`skills/malts-*/SKILL.md` bridges and standard read-only MCP entry.
Preserve personal instructions, other plugin patches and unrelated servers.

Review `profiles/desktop/cordis.patch.yml` for the `malts-default` entry
of `@deepseek-ai/dsh-mcp-client`. A previous `profiles/default` patch
does not establish Desktop discovery. The formal install or update plan
covers Desktop and existing profiles. If a profile changes after planning,
review the current plan again. Never duplicate a managed entry manually.

Reload Desktop and check `malts_installation` before reading a workspace
Task. CLI, headless and Web behavior require separate verification.
Avoid copying the bridges to a project or another tool root.
