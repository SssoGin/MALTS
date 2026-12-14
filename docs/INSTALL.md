# Install MALTS

Install MALTS into the Agent tools you choose. One shared core supplies project work, continuity, verification and experience workflows; each tool receives its own native entry. Current version: **2.3.0**. Installation is review-first and does not call a model, install the Host application or adopt existing projects.

## Prerequisites

- Windows with Python 3.11+ and PowerShell; PowerShell 7 is recommended. Current protected v2 content uses Windows current-user DPAPI.
- At least one installed Host: **Codex, Claude Code, OpenCode, DeepSeek Harness, Antigravity or Qoder International**.
- A reviewed public repository checkout, or an explicitly verified offline package.
- A lifecycle root outside every selected tool configuration root; a new plan path outside the distribution tree.

The lifecycle root stores generations, registry, plans and transaction recovery. Tool roots contain native projections and `MALTS_BOOT.md`, not another copy of the implementation. Choose actual Host configuration roots; the examples below use generic current-user defaults and disclose no maintainer machine paths.

The Host must already be usable on its own. MALTS adds workflows and state/recovery integration; it does not configure a provider account or purchase model access. For evidence protected with current-user DPAPI, keep the relevant Windows user identity and recovery conditions available; copying encrypted state to another account is not sufficient restoration.

Use short, explicit roots with no ambiguous links/protected overlaps. Lifecycle planning checks supported path bounds before mutation. Long generated paths can fail even when a repository itself opens normally, so shorten the intended lifecycle/tool root instead of bypassing checks.

## Repository Installation (Primary)

Check the [public repository](https://github.com/SssoGin/MALTS) and your selected revision. Confirm `MALTS_RELEASE.json` and `VERSION` both identify 2.3.0. Documentation revisions on `main` can retain a version while changing the tree identity. Keep business files and caches outside the verified tree.

| Host | Entry | Scope |
|---|---|---|
| Codex | `Install-MALTS.ps1 -Tool Codex` | Selected Codex root |
| Claude Code | `Install-MALTS.ps1 -Tool ClaudeCode` | Selected Claude Code root |
| OpenCode | `Install-MALTS.ps1 -Tool OpenCode` | Selected OpenCode root |
| DeepSeek Harness | `Install-MALTS.ps1 -Tool DeepSeekHarness` | Selected Harness root, shared default lifecycle |
| Antigravity | `Install-MALTS.ps1 -Tool Antigravity` | `~/.gemini/config` |
| Qoder International | `Install-MALTS.ps1 -Tool Qoder` | `~/.qoder` |

Shared plan with the original five Hosts:

```powershell
.\scripts\Install-MALTS.ps1 -RepositoryRoot (Get-Location).Path -UseDefaultRoots -Tool AllIncluded
```

`AllIncluded` keeps the original five Hosts. For all six, also pass `-ToolRootQoder (Join-Path $HOME '.qoder')`. Use the actual root if customized.

[Qoder International](../adapters/qoder/README.md) uses `AGENTS.md`, `skills/malts-*/SKILL.md` and `settings.json`. To plan one Host with the default roots, replace `AllIncluded` with `Qoder` in the command above. Only use the review profile with matching qualification. Live model behavior is unverified.

### DeepSeek Harness Installation

Harness shares the formal installation with Codex, Claude Code, OpenCode and Antigravity and uses the same entry. Plan for the original five Hosts with:

```powershell
.\scripts\Install-MALTS.ps1 -RepositoryRoot (Get-Location).Path -UseDefaultRoots -Tool AllIncluded
```

The default shared lifecycle root is `~/.agent-system/lifecycle`; the Harness configuration root is `~/.dsh`. Use `-ToolRootDeepSeekHarness` for an explicit Host path. Accounts, sessions and model settings stay with each Host rather than being copied or merged into the MALTS installation.

The installer saves the plan and reports its path/hash. Review the source, actual selected roots, personal-content merges and recovery preimages before the execution step below. Use the update workflow for an existing formal installation; manually editing Boot, registration or an active generation is not installation. This workflow installs MALTS integration; the Harness application and models remain managed by their own installer.

## Review And Execute

The ordinary Install command creates a plan and reports its exact path/hash. Review selected destinations, source identity, ownership, personal-content merges, recoverable preimages and postchecks. For the selected Hosts, use the actual output values:

```powershell
.\scripts\Install-MALTS.ps1 -Apply -PlanPath '<reviewed-plan-path>' -ExpectedPlanHash '<reviewed-plan-sha256>'
```

Source, target or plan drift rejects execution. Identical installed content may return `NO_OP`. Different bytes with the same version use a reviewed lifecycle `finalize` transaction with preserved snapshots; do not overwrite the active generation or invent another version. See [Lifecycle](LIFECYCLE.md).

| Observed result | Meaning | Next step |
|---|---|---|
| Plan/hash returned | Reviewable preparation exists | Review exact source, roots and merge/recovery decisions |
| NO_OP | Exact intended installation is already present | Verify discovery/loading instead of forcing a rewrite |
| Successful execution | Planned transaction reached its checked result | Read back registry/Boot/projections and native loading |
| Drift/conflict rejection | A reviewed precondition no longer matches | Preserve the scene and review a new plan/source decision |
| Interrupted transaction | Effect/activation may be incomplete | Inspect/recover the original operation |

Do not replace a meaningful failure with a manual file copy or a success label. Installation and project adoption remain separate; an old project can still require explicit migration after the new runtime is installed.

## Optional Offline Archive

Use the exact source commit and SHA-256 from the [2.3.0 release](https://github.com/SssoGin/MALTS/releases/tag/v2.3.0). Compare the checksum with `MALTS-2.3.0.zip` before extraction. GitHub source snapshots have a different layout and digest. Use the verifier for the selected archive.

```powershell
.\scripts\Verify-MALTSBootstrap.ps1 -ArchivePath .\MALTS-2.3.0.zip
.\scripts\Verify-MALTSBootstrap.ps1 -ArchivePath .\MALTS-2.3.0.zip -ExtractOutput '<new-extraction-root>' -Apply
```

Obtain the verifier from the matching reviewed source. Run the extracted payload's lifecycle entry with `-ReleaseRoot '<extracted-package-root>'`, then the same plan/hash sequence. Harness uses the same lifecycle entry with ReleaseRoot and every Host registered to that installation. Never copy a payload into an active generation. See [Release Archive](RELEASE_ARTIFACT.md).

<a id="offline-wheels"></a>
## Install with a local wheel bundle

A release ZIP contains MALTS code. A first-time offline install also needs compatible binary dependencies, a local Python with bundled pip and an installed client. Use the same interpreter family, minor version and platform for preparation and installation. The verified profile here is 64-bit Windows CPython 3.11.

**While connected**, start with an empty directory outside the source, tools and lifecycle roots. Use a reviewed wheel source and inspect its provenance. Preparation compares the entire directory with a local pip resolution. Missing or surplus distributions block the manifest. Every selected wheel has its own SHA-256. Keep only the wheels for this interpreter and platform.


~~~powershell
$wheels = '<absolute-path-to-dedicated-wheelhouse>'
python -I -B -m pip download --only-binary=:all: --dest $wheels -r .\tools\v2_mcp_requirements.txt
python -I -B .\tools\malts_offline.py prepare --wheelhouse $wheels
python -I -B .\tools\malts_offline.py prepare --wheelhouse $wheels --apply
~~~

Keep the returned digest separately. Copy the complete folder including `MALTS-OFFLINE.json`. A manifest received from the same untrusted source as a replacement wheel is insufficient. For [detached verification](RELEASE_ARTIFACT.md#detached) use the verified `offline_sha256`.

**While offline**, first verify the bundle. Stop on any error. This example creates a plan from a reviewed repository. For an extracted package run the scripts under `lifecycle_artifact/payload` and replace `-RepositoryRoot (Get-Location).Path` with `-ReleaseRoot '<absolute-release-root>'`.


~~~powershell
$wheels = '<absolute-path-to-dedicated-wheelhouse>'
$pin = '<independently-reviewed-sha256>'
python -I -B .\tools\malts_offline.py verify --wheelhouse $wheels --expected-sha256 $pin
.\scripts\Install-MALTS.ps1 -RepositoryRoot (Get-Location).Path -Tool Codex -UseDefaultRoots -OfflineBundle $wheels -OfflineSha256 $pin
~~~

Plan, apply and recover with the same verified installer that supports this bundle. A prior v2 installer may not enforce the offline binding. Use the reviewed plan hash for apply without repeating offline options. Update planning accepts the same pair. A fresh environment uses only hash-locked wheels, checks package versions and imports, then tests the client connections. A compatible existing managed environment is verified and reused. A missing or altered file blocks the offline plan or its execution without falling back to the network. Restore the reviewed folder before recovery. Changing the folder or digest needs a new plan. This option does not bundle Python, client applications or model access.

## Verify The Installed Runtime

Read the selected tool's exact Boot and use its MALTS_ROOT:

```powershell
$runtime = '<MALTS_ROOT-from-tool-boot>'
$toolRoot = '<selected-tool-config-root>'
python -B "$runtime/tools/malts_lifecycle.py" discover --tool-root $toolRoot
python -B "$runtime/tools/malts_v2.py" capabilities
```

Require discovery PASS with matching registration, active pointer, generation identity and VERSION. Doctor checks installation trust and drift without applying repairs. Supply all registered roots for the shared installation:

```powershell
$shared = Join-Path $env:USERPROFILE '.agent-system/lifecycle'
.\scripts\Invoke-MALTSLifecycle.ps1 `
  -Command Doctor -LifecycleRoot $shared `
  -ToolRootCodex (Join-Path $env:USERPROFILE '.codex') `
  -ToolRootClaudeCode (Join-Path $env:USERPROFILE '.claude') `
  -ToolRootOpenCode (Join-Path $env:USERPROFILE '.config/opencode') `
  -ToolRootDeepSeekHarness (Join-Path $env:USERPROFILE '.dsh') `
  -ToolRootAntigravity (Join-Path $env:USERPROFILE '.gemini/config')
```

Supply every registered root to Doctor for the shared lifecycle. After reloading, check native Skills, the MCP connection and the selected Task per Host. Keep Harness Desktop, headless and Web results separate.

## Verify The Workspace Lifecycle

Installation changes only selected installation/tool roots. It does not migrate or initialize projects. Check an existing workspace with the verified runtime:

```powershell
python -B "$runtime/tools/malts_v2.py" workspace --workspace '<project-workspace>'
```

An adopted result must have a verified binding before current task services are used. A pre-adoption workspace keeps its verified contract until explicit adoption. Do not run legacy initialization against an adopted workspace. See [State Contract](V2_STATE_CONTRACT.md).

## First Use

Use the installed MALTS workflow matching your goal: project setup, long-workspace setup, current tasks, handoff, review or approved collaboration. Ordinary entry creates no unrelated entities. Start with [Getting Started](GETTING_STARTED.md), then [Usage](USAGE.md). For Harness-specific loading and profile limits, see the [adapter guide](../adapters/deepseek-harness/README.md).

## Optional Cleanup Of Old Generations

Installation and ordinary updates retain earlier generations. To remove an unused `retiring` generation, use the explicit Python CLI retirement workflow in [Lifecycle](LIFECYCLE.md#retiring-unused-generations). It verifies the exact inactive target and approved recycler before removing its registry record; the active version and project state are preserved. It does not empty the Recycle Bin or fall back to permanent deletion.

## Workspace Management Data and Migration

Ordinary new workspaces use `workspace-init` to place task state, managed evidence and recovery data under an owned `.malts` directory; explicit external layouts remain supported. Installation updates do not move existing projects. Healthy adopted stores can relocate through a read-only plan, backup/restore, current-effect review and formal forward switch. The new epoch does not restore old Grants/acceptance or activate a Phase automatically. Retain old stores, external historical references and source capsules according to their actual dependencies. See [workspace management and store relocation](MANAGEMENT_AND_RELOCATION.md) for steps and limits.

## Installation Integrity and Recovery Verification

Deep entry verification separates the exact installed user payload from reproducible interpreter caches. Source, metadata and hash chains must still match; a current-interpreter cache is accepted only when reproduced from verified source. Other interpreter caches, corrupt caches, extra files and source changes fail closed without deleting caches or editing manifests. CLI deep entry and MCP malts_entry_status share safe cause codes. Recovery results distinguish registered effects from external writer coverage; compatible format, business acceptance, isolated recovery and writer quiescence are separate conclusions. See [management and recovery verification](MANAGEMENT_AND_RELOCATION.md) for staged preservation, UTF-8 plans and isolated recovery commands.

CPython marshal serialization can vary in immutable-object sharing and reference numbering after modules are imported. Cache verification compares a bounded structural digest against freshly compiled verified source, including every code field, constant, bytecode, filename and line/exception table. It checks header/source metadata and the exact observed cache-file hash, rejects unsupported, cyclic, mutable or trailing data, and never loads or executes cache code. The returned derived-cache inventory is separate from the unchanged user-purity identity; it is current local verification, not an added package trust source. The structure profiles cover CPython 3.11–3.13; other interpreter cache profiles fail closed.

## Checking Host MCP Configuration

When the planning interpreter lacks a YAML parser, the plan seals the exact configuration bytes and desired managed entry with `yaml_preparation_deferred=true`. After dependency setup and before activation, the installer parses the structure, checks ownership/conflicts and binds the exact after-image to the original plan. Failure at this step stops before Host configuration or installation activation.

MCP is a required part of the installation for every selected Host. The same reviewed plan includes its dependency environment, fixed launcher, managed `malts` entry, exact configuration preimages and a real stdio connection check. Success requires `mcp_installation.status=READY`; file deployment alone is insufficient. There is no separate enable-MCP switch.

The managed Python environment lives outside immutable generations at `runtime/mcp/env-<requirements-digest>`. The launcher checks this Host’s Boot, registry and active pointer. Codex uses `config.toml`, Claude Code the sibling `.claude.json`, and OpenCode the existing `opencode.json` and `opencode.jsonc` with identical managed entries when both exist. Install and update plans for [DeepSeek Harness](../adapters/deepseek-harness/README.md) include `profiles/desktop/cordis.patch.yml` and existing profiles. [Antigravity](../adapters/antigravity/README.md) uses `mcpServers.malts` in `mcp_config.json`. Other settings and servers are preserved. Unowned name conflicts and local edits to managed entries block overwrites. Qoder uses `mcpServers.malts` in the user `settings.json`.

For a first offline installation, supply a [verified local dependency bundle](#offline-wheels) matching the target Python and platform. The MALTS ZIP excludes dependency wheels. An existing compatible managed environment can be reused after verification. A failed offline dependency check stops the operation without switching to a network source. The installer records dependency versions, ignores external pip configuration and leaves PATH and other applications’ Python environments unchanged.

Reload the Host if it does not reload configuration automatically, then call `malts_installation`. It should report `MCP_READY` and version `2.3.0`. A cold connection check establishes a newly started server; it cannot switch an already running Host process. For existing project-specific endpoints and detailed diagnostics, see [MCP configuration](MCP_CONFIGURATION.md).

### Project MCP Entries And Upgrade Checks

Ordinary read-only projects inherit the global standard entry. Dedicated bindings, interpreters, environments or permissions can retain a project endpoint. Select `--workspace` / `--host-config` for update, Doctor and retirement checks; configuration precedence and actual Host loading are verified separately. `mcp-config --stable` follows the active generation while retaining fixed state and policy. MALTS provides six-Host reviewed entry changes, layer fingerprints, protected preimages and original-operation recovery without recreating project state; native scope and actual Host loading remain separate. See [MCP configuration](MCP_CONFIGURATION.md#selected-project-configuration) for commands and limits.

### Agent execution prerequisites

The real-Agent controller uses an already installed, authenticated Host executable and the existing MALTS MCP Python. It installs no account, model or Agent application. User Host configuration stays unchanged; Harness launch configuration is task-owned and refers to existing credentials when required. Installation does not create route qualification or enable delegation. See [Real Agent scheduling](AGENT_SCHEDULING.md).


### Dependency preparation on Windows paths

Dependency subprocesses discard inherited `PIP_*` settings and disable external pip configuration files. External target, prefix and user-install settings therefore cannot redirect the managed installation. Standard proxy and TLS environment settings remain available.

The installer creates an empty lifecycle-owned Python environment, then installs the pinned pip into that exact environment before preparing the remaining fixed dependencies. This avoids first installing the base interpreter's older bundled setuptools test files, whose nested paths can exceed Windows path limits. It changes no global Python installation or registry setting. Failure remains a preparation/rollback result, not an activated installation. Dependency installation runs in a separate subprocess under the target interpreter; see [pip's subprocess invocation guidance](https://pip.pypa.io/en/stable/user_guide/#using-pip-from-your-program).

Internal transaction snapshots, restoration and owned-tree cleanup use extended Windows file I/O while retaining ordinary paths in plans and records. This covers generation and Host-file snapshots that become longer during a transaction. Planned staging and Host-projection paths still undergo the existing bounds checks before execution; choose roots that pass that preflight. This does not certify arbitrary path lengths, unsupported filesystem layouts or external applications' long-path behavior.

### Antigravity

Antigravity can share the MALTS installation with Codex, Claude Code, OpenCode and DeepSeek Harness. Select `-Tool Antigravity` for a new installation or `AllIncluded` for the original five Hosts. To include Qoder International, also pass `-ToolRootQoder` with its actual configuration directory. On an existing four-Host installation, use the update command introduced in 2.1.6 with all five roots to register Antigravity in the same transaction. The installer places the global instruction and skills under `~/.gemini/config` and manages the `malts` entry in `mcp_config.json`. Refresh MCP servers in Antigravity and call `malts_installation` to check the loaded version. Global integration provides the standard read-only MCP and task workflows. Managed Agent dispatch retains its existing Host qualifications.

## Project versions and task entry

After installation, Agents that load Host instructions check for stable releases weekly in existing v2 workspaces. Pause before first use if needed. Project runtimes are stored separately without writing global configuration. See [operating instructions](UPDATE.md#team-update).

## Verify workflows after installation

After the client reloads, compare the active version and native Skill names with the [workflow list](USAGE.md#workflow-list). Check that `malts-team-project-init` resolves to the selected installation before setting up a shared checkout. A private project update can select new command-line tools while the already open client's picker still shows older entries. Check the original Host installation separately. [Team setup](UPDATE.md#team-setup).
