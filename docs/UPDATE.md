# Update MALTS

An update selects verified source content and changes the chosen installation through a reviewed transaction. The updater preserves project work and user-owned configuration according to its plan; it does not select a new goal or migrate projects automatically. Current version: **2.5.0**.

## Before Updating

Inspect the installed identity, intended source, workspace binding, user edits, relevant writers and pending effects. Preserve recovery materials. The manual updater does not pull Git and performs no automatic repository selection, automatic ZIP download, provider call or implicit project migration. Current version remains **2.5.0**.

Compare the active source kind/hash, intended repository/package identity and actual selected tool roots. Identify whether a normal version update or same-version content consolidation is needed. Preserve required transaction snapshots and project backups for their different recovery purposes.

Check relevant writers and unsettled effects before changing shared installations. Do not use PAUSED or a missing response as process-stop evidence. A documentation-only update may reuse unchanged runtime behavior results, but the new payload identity, instructions and installed correspondence require current checks.

<a id="team-update"></a>
## Shared updates for personal and team projects

**Upgrade the original installation to 2.5.0 or later once.** An older Boot or checkout entry can use an isolated project copy. It cannot enroll the whole machine in this policy. Keep the original Host root. A personal project needs no team profile or new initialization. The scope is one user's installation and its selected clients. Independent installation roots have separate policies.

At the first authorized work on a new task in an existing v2 workspace, the Agent runs this local entry once from the verified active generation. Add `--idle` only after confirming that related writers have stopped and shared updates are permitted. Without it the entry can register a selection and report status, but cannot start a download or switch.

~~~powershell
python -I -B tools/malts_team.py project --workspace "<local-workspace>" --tool-root "<original-host-root>" --idle
~~~

Ordinary read-only questions, opening a folder and continuing the same conversation do not start an update. A client must load its managed instructions and allow tool execution. No timer, background process or separate model call is required. A due update can add latency to that task.

- The original Boot, registry and active identity must agree. On first use the entry records only the verified local binding. No sibling workspace is discovered. The installation shares one feed clock, ZIP by digest and compatible generation. The first eligible idle task after seven days checks GitHub. Network failures back off for one hour. Busy work can retry at a later safe point.
- Only a stable v2 release from SssoGin/MALTS with a matching distribution ZIP and SHA-256 is eligible. The weekly path trusts the publisher and HTTPS. [Detached verification](RELEASE_ARTIFACT.md#detached) is a separate offline check. The updater sends no project content.
- Automatic activation checks known workspaces, active runs, effects, task snapshots, runtime contracts, configuration and the installation plan. It allows only managed replacement or supported merging without cleanup. Missing workspaces, incompatible changes and local edits can defer the switch. External writers and workspaces that have never entered this installation still require the caller's idle check. A task cancelled after an explicit pause no longer blocks future updates by itself. A cancellation alone does not prove the worker stopped. Pending effects, active dispatches and recovery records still defer activation.
- `UPDATED` and `RECOVERED_UPDATE` require fresh discovery, workspace and Task checks. Use the selected CLI and canonical Skills. Compare `malts_installation` with the active version and artifact. `--mcp-version` and `--mcp-artifact` accept these observed values for a comparison. Reconnect a stale client or use the matching CLI. No running client is killed or silently reloaded.
- `DEFER_UNTIL_IDLE` or `DEFERRED_*` keeps the verified selection. `BLOCKED` requires resolving the stated identity or original transaction before proceeding. A normal task waits up to two seconds for the shared selection lock. Retry `BUSY_RETRY_ENTRY` locally after a longer operation clears the lock. More than 128 registered workspaces defer automatic changes. Never repeat an uncertain apply. An interrupted switch is reconciled only with matching activation audit, plan, identity, Doctor and workspace checks. Preserve `state/shared-updates/pending.json` and the [lifecycle journals](LIFECYCLE.md) otherwise.

### Choose a version or pause updates

Use the same original Host and workspace arguments. Replace `project` with one of the following commands. Settings stay local. A project file cannot grant update permission or change the download URL.

| Request | Command | Effect |
|---|---|---|
| Check current selection | `inspect` | Read-only status, tracked count, previous version and pending state |
| Pause this project's checks | `pause` | Other projects can advance the shared version |
| Keep this project on a version | `hold` or `hold --pin 2.5.0` | Use the current or an installed compatible generation from 2.5.0 onward |
| Return to the last shared version | `rollback` | Pin this workspace to the last compatible generation retained by a successful shared update |
| Follow the shared version | `resume` | Remove this project's hold or pause |
| Stop or resume automatic checks for this installation | `pause-all` or `resume-all` | Manual lifecycle operations remain separate |
| Remove an obsolete local reference | `forget --idle` | Forget only the exact workspace record. Release a live hold first. Preserve the database |

When `runtime_root` is returned, read its canonical Skills and use its CLI. A held `malts_v2.py request` takes `--retained-workspace <returned-path>`, the exact state directory and the original `--tool-root`. Never use the current generation's MCP for a different held version. Rollback changes only that project's selection. It does not restore data or downgrade the global installation.

An old explicit `team-v1` enrollment must first be reviewed and withdrawn with `disable` for its registered workspaces. The previous project cache remains available. An old pause or hold starts paused. Check selection before resuming. A newer private version or an identity conflict requires review. The legacy `enable`, `enter` and `now` commands are unavailable on the new shared installation.

<a id="team-setup"></a>
### Project profiles

Ask your Agent to use [`malts-team-project-init`](../skills/malts-team-project-init/SKILL.md) to set up the current shared checkout for Studio with members in Workspaces. Preview before applying the authorized setup. The default name comes from the checkout. Studio becomes MALTS_Studio. Non-ASCII names remain in the guide with a stable short identifier for v1 compatibility. The members directory must exist. Setup preserves root instructions and stops on conflicts. It leaves member workspaces and global installations intact.

Put MALTS/project.json at the trusted checkout root. Personal installations need no file. The identifier is a label. Each member owns a direct child of the relative members directory. The optional context_manifest field can be omitted.

~~~json
{"schema":"malts.project/v1","id":"MALTS_Studio","members":"Workspaces","context_manifest":"Tools/workspace.json"}
~~~

Only project_file is read from the optional tooling manifest. It is relative to the checkout root, for example Game/Example.proj. Missing context returns a hint. A shared root or game directory cannot select a member. Absolute paths, parent traversal, links, duplicate keys and unrecognized profile fields are rejected.

Run python -I -B tools/malts_team.py locate --workspace "<checkout>/Workspaces/Alex/Design" for a local routing preview. It does not contact the network, edit files or grant access. The project, pause, hold, resume and board commands share this resolver. Child folders select the same selection. Without a profile pass the exact workspace or verified early standalone state directory. On MEMBER_WORKSPACE_REQUIRED select the workspace identified by the task. Do not scan peers or initialize a new workspace. Verify Boot and the actual binding before work.

Distribute just the profile, a short task instruction and a trusted copy of tools/malts_team.py for older clients. Prefer the local installation when it supports the same command. Keep runtime generations, private settings, credentials and active databases out of the profile.

#### Maintainer walkthrough

Run from the verified MALTS root. Replace `<checkout>` with a trusted shared checkout containing an existing `Workspaces` directory. Never target a member workspace. The second line writes files and needs approved scope. The last line must return `CURRENT`.

```powershell
python -I -B tools/malts_team_init.py --root "<checkout>" --name Studio --members Workspaces
python -I -B tools/malts_team_init.py --root "<checkout>" --name Studio --members Workspaces --apply
python -I -B tools/malts_team_init.py --root "<checkout>" --name Studio --members Workspaces
```

| Output | Review before sharing |
|---|---|
| `MALTS/project.json` | Relative paths and display ID. Use `--context-manifest Tools/workspace.json` on all three calls only if that file and its referenced project already exist. |
| `MALTS/README.md`, `MALTS/malts_team.py` | Member instructions and a compatibility entry for older v2 installations. |
| `AGENTS.md`, `CLAUDE.md` | Append a managed section when safe. Existing user text stays in place. |

`PREVIEW` lists proposed changes. `APPLIED` confirms the writes. On `BLOCKED`, compare the existing entry with the preview and resolve conflicts deliberately. After interruption inspect files and preview again. Setup does not commit files, install a Host or initialize a member. Share only reviewed files. A personal project needs no profile.

For an existing member, run `python -I -B tools/malts_team.py locate --workspace "<checkout>/Workspaces/Alex"`. Check the returned workspace and optional project reference. A successful setup alone cannot establish that a member has a valid binding. If a member is new, use the long-project workflow in that member directory. A project upgrade does not refresh an already loaded native Skill menu.

<a id="project-cache"></a>
## Project recovery and cache inspection

### Shared versions and older project copies

From the verified active generation run `python -I -B tools/malts_cache.py shared-list --workspace "<local-workspace>" --tool-root "<original-host-root>"`. This reports generations, pin and rollback protection, package slots and logical bytes. An inactive generation requires the separate [retirement plan](LIFECYCLE.md). Never remove the active directory, a held generation, the available rollback or recovery records.

Existing projects follow the compatible shared installation without copying a database. For a verified private copy, `migrate` previews releasing the legacy active and previous references to history. `unmigrate` restores those references after all required slots are present. Neither action changes the shared selection. Use `resume` first if appropriate and resolve an earlier opt-out explicitly. Run the preview, check its paths and hash, then repeat the same command with `--apply --idle --expected-hash <hash>` only when writers have stopped and the action is approved. A mismatch requires a new preview.

`retire-package --slot <16-hex>` and `restore-package --slot <16-hex>` use the same review process for a verified, older shared download. Moves between `state/shared-updates/pkg` and `retired` are reversible and free zero bytes. A new version is checked against the entire digest and extracted contents before reusing a download. Interrupted or unrecognized material needs review.

### Compatibility entry for older installations

The following statuses concern isolated private slots created by earlier v2 clients. Use the legacy listing and move commands with a 12-character slot. Supply the original `--tool-root` on both preview and apply, especially after migration.

The project entry checks the local Boot, pointer, registry and installed payload against the saved package inventory. Each attempt uses a separate directory. A verified candidate becomes active only after a second workspace and task check and an atomic channel write. An interrupted attempt or a failed write cannot replace the selection. A reply lost after the switch is reconciled by reading the channel on re-entry.

- `RECOVERED_PREVIOUS` or `RECOVERED_BASE` selects an intact fallback. Rediscover its root and recheck the original task. The damaged selection stays available for inspection. There is no database rollback.
- `DEFERRED_…` keeps the usable selection. A pending intent, unknown operation, active writer or unconfirmed host exit needs review before another attempt. Never reconstruct a task or repeat an uncertain write.
- `BLOCKED` requires checking the original identity and transaction. Preserve the directory and journal.

Use the installed tools in a verified generation. The first command lists logical sizes, references and protection reasons. The second previews one historical version with `action=retire`.


~~~powershell
$workspace = '<verified-local-workspace>'
$tool = '<original-tool-root>'
python -I -B .\tools\malts_cache.py list --workspace $workspace --tool-root $tool
$slot = '<eligible-slot>'
python -I -B .\tools\malts_cache.py retire --workspace $workspace --tool-root $tool --slot $slot
~~~

Review the original path, target, bytes and hash. Close related processes and confirm there are no writers. Apply only that preview.


~~~powershell
python -I -B .\tools\malts_cache.py retire --workspace $workspace --tool-root $tool --slot $slot --apply --idle --expected-hash '<reviewed-preview-hash>'
~~~

To restore, replace `retire` with `restore` in both steps and use the new preview hash. This returns the directory to its original path without activating it. Current, rollback, untracked, incomplete, linked or user-populated slots remain protected. If a live or rollback version fails verification, recover the channel before retiring more history. Versions from older clients without ownership evidence require manual review. The reversible move stays on the same volume and frees **zero bytes**. It never clears the global installation, package history or workspace.

## Repository Update Review

Choose the reviewed repository revision, then create a plan:

```powershell
.\scripts\Update-MALTS.ps1 -RepositoryRoot (Get-Location).Path -UseDefaultRoots -Tool AllIncluded
```

The example uses the original five clients. Always supply every registered root. To add Qoder International during an update to a new generation, keep the existing set and add `-ToolRootQoder (Join-Path $HOME '.qoder')` using a root with no existing MALTS Boot. Include it on subsequent updates. Review destinations, ownership and recovery before applying the plan.

```powershell
.\scripts\Update-MALTS.ps1 -Apply -PlanPath '<reviewed-plan-path>' -ExpectedPlanHash '<reviewed-plan-sha256>'
```

### DeepSeek Harness Update

Keep an existing `profiles/default`. Check `profiles/desktop/cordis.patch.yml` in the installation or update plan. If profile directories change, preview a new plan. Closed audits use the recorded layer list. Execution and recovery check live directories. Selecting a project version leaves native MCP configuration untouched. [DeepSeek Harness](../adapters/deepseek-harness/README.md) · [Antigravity](../adapters/antigravity/README.md) · [Qoder International](../adapters/qoder/README.md)

For Harness, use `-ToolRootDeepSeekHarness` if customized. For Qoder use the directory holding `settings.json`. Verify the same runtime identity from each selected Boot before planning.

Saving and activation remain separate. Review the source, registered client mappings, personal-content merges and recovery preimages, then execute the actual path/hash. For changed bytes under the same version, use the reviewed `finalize` transaction described below; do not edit the active generation or change the version to bypass verification. Installation updates do not change project state, accounts, model configuration or sessions.

## Version Migration And Collision Handling

An identical installed source can return NO_OP. Different bytes under the same semantic version require the reviewed current-v2 finalize transaction, preserving target snapshots and the exact source binding. Do not patch the generation, delete it first, change VERSION to bypass a collision or rewrite the old publication. Retained original packages/tag snapshots remain historical. Current main, the version tag and Release package must identify the reviewed current source; preserve old receipts instead of rewriting them to match the new revision.

## Optional Offline Archive Update

Verify and safely extract the selected fixed archive, use its ReleaseRoot and the same plan/hash sequence. Harness and other Hosts registered to the same installation use the same entry. Choose the current archive by its stated source commit and digest; a retained older package remains historical input and must not be presented as the latest guides. See [Release Archive](RELEASE_ARTIFACT.md).

## User Modifications And Cleanup

| Class | Meaning | Treatment |
|---|---|---|
| U0 | Missing/exactly MALTS-owned | Only planned replacement/removal |
| U1 | Mergeable marked instruction block | Preserve surrounding personal content |
| U2 | Deterministic evidence-backed merge | Validate the recorded merge |
| U3 | User-owned or ambiguous | Preserve pending a specific decision |
| U4 | Sensitive/unsafe conflict | Fail closed |

Do not apply a whole-file replacement merely because an adapter changed. Cleanup is separate from update and assesses ownership, references and recovery. Preserve unknown objects and necessary snapshots.

U1 applies to recognizable mixed-ownership instruction blocks: update MALTS content while keeping personal prose outside the markers. U3 covers edited or ambiguous files that cannot be automatically classified as safe replacement; resolve the specific ownership/treatment rather than relabel them U0. U4 preserves the fail-closed boundary for unsafe or sensitive conflicts.

Snapshot availability is a recovery facility, not permission to discard unreviewed user edits. Review merge results and reload the actual Host. Do not restore an entire older configuration solely because one generated bridge needs repair; that can remove later user changes.

Retained generations, snapshots and evidence can remain after update because they serve recovery/history. Audit or Scan before a separate cleanup decision. Neither version age nor successful activation proves those originals are unnecessary.

## Diagnose Before Repair

Use read-only Doctor with all Host roots registered to the shared lifecycle. Inspect core trust before choosing a repair source. DoctorRepairPlan prepares a review; Execute uses the reviewed hash. Do not edit journals/locks or change permissions to bypass a failed precondition.

If a Host has reformatted its registered MCP entry without changing any values, use the explicitly reviewed [formatting repair](MCP_CONFIGURATION.md#repair-formatting-or-management-markers). A normal update does not silently accept that drift. Repair against the exact installed release first, then prepare the new update plan.

## Update Workspace Controls

Installation does not adopt projects. Before v2 adoption, review current facts, mappings, writers, unknown effects and backups. Adopted workspaces use current task services; preserve binding/source-seals and do not run old Markdown initialization/reorganization writes. Current Core reads/writes Schema69 only; changing a version field is not a development-store migration.

Adoption must preserve the original goal, current stage/task obligations, retained outputs and unresolved effects. The mapping should identify imported historical claims separately from current verified acceptance. A legacy DONE row is not promoted into current business proof just because import parsed successfully.

Verify the adopted binding, selected state root and epoch before current services operate. Preserve both historical source seals and any post-adoption work. If a store becomes unavailable, use reviewed current forward-recovery contracts with explicit gaps; do not remove the adoption markers to restart legacy writes.

Installation restoration and project restoration need not have the same destination or journal. Recover each using its own identity and then check their correspondence. An installation transaction never silently grants fresh project budgets or acceptance.

## Recovery

When adding Qoder International during an upgrade, check which registered set survived the original transaction. A rollback keeps the previous client set. After a committed update include the new root in Doctor. The [lifecycle guide](LIFECYCLE.md) describes the additional recovery audit records.

Follow the original transaction and observed recovery decision. Project restoration uses a new epoch and reconciles post-backup work, unknown effects and budget consumption. It revives no old Grant/Host/acceptance or legacy runtime. Cross-user DPAPI restoration, arbitrary-writer exclusion and GUI model cancellation remain uncertified.

## Post-Update Discovery

Managed instructions identify the exact MALTS_BOOT_PATH; use that pointer even if it differs from the instruction-file directory. Reload each selected Host, resolve its exact Boot, run discovery and Doctor, and verify actual native Skills/MCP. Preserve AGENTS.override.md and outside-block content; installation does not create/remove that override. Recheck workspace binding separately. Report version, exact content identity, actual checks, recovery location and unresolved items. See [Lifecycle](LIFECYCLE.md).

## Workspace Management Data and Migration

Ordinary new workspaces use `workspace-init` to place task state, managed evidence and recovery data under an owned `.malts` directory; explicit external layouts remain supported. Installation updates do not move existing projects. Healthy adopted stores can relocate through a read-only plan, backup/restore, current-effect review and formal forward switch. The new epoch does not restore old Grants/acceptance or activate a Phase automatically. Retain old stores, external historical references and source capsules according to their actual dependencies. See [workspace management and store relocation](MANAGEMENT_AND_RELOCATION.md) for steps and limits.

## Native Store Relocation and Path Recovery

Healthy native and adopted stores use the formal relocation workflow. An unlocated native store requires its explicit old state directory while preserving the Project business resource root. Unified commands are `store-relocation-preflight`, `store-relocation-prepare`, `store-relocation-status`, `store-relocation-plan` and `store-relocation-apply`; formal writes use the current installation and reviewed plan hash. Recovery review grants no execution permission, and Phase activation remains explicit after cutover. Ordinary service writes to the superseded native store are rejected as well.

Long managed-file paths use internal extended-path I/O without registry changes or relaxed source/link checks. An incomplete v2.0.2 preparation continues with its original plan, hash and operation journal, retaining backups, failed attempts, locator preimages and receipt. See [workspace management and relocation](MANAGEMENT_AND_RELOCATION.md) for prerequisites, commands, diagnostics and limits.

## Installation Integrity and Recovery Verification

Deep entry verification separates the exact installed user payload from reproducible interpreter caches. Source, metadata and hash chains must still match; a current-interpreter cache is accepted only when reproduced from verified source. Other interpreter caches, corrupt caches, extra files and source changes fail closed without deleting caches or editing manifests. CLI deep entry and MCP malts_entry_status share safe cause codes. Recovery results distinguish registered effects from external writer coverage; compatible format, business acceptance, isolated recovery and writer quiescence are separate conclusions. See [management and recovery verification](MANAGEMENT_AND_RELOCATION.md) for staged preservation, UTF-8 plans and isolated recovery commands.

## State and Continuation After Recovery

Entry, package checking, workspace authority, governance readiness, Task continuation and execution permission are verified separately. Relocation status supplies original-journal next actions; workspace-final-verify produces a read-only current closure; recovery-next-task-actions explains paused Tasks. Reviewed task.resume-after-recovery prepares only its matching Task as READY, retaining budgets and invalid old Grants/acceptance; new execution still follows current permission/effect contracts. See [recovery verification](MANAGEMENT_AND_RELOCATION.md#7-entry-reports-relocation-next-actions-and-final-verification) for responsibilities, strict exits and executable requests.

## Discovery And External MCP References

Read the exact installed `MALTS_BOOT_PATH` from the selected tool's managed instruction, then require successful discovery before selecting the runtime or update source. Do not substitute a historical root or a machine-global Boot file.

The update plan includes the required MCP environment and every selected Host’s managed `malts` entry. It retains unrelated settings and detects changes to the managed entry before activation. Package dependencies are checked against their pinned versions; the fixed launcher resolves the new active generation on its next start. An exact same-generation update performs connection checks without rewriting the installation.

Dependency or configuration failure is an installation failure, not an advisory success. Before activation, the previous installation is retained. After v2 activation starts, preserve the original operation and use lifecycle recovery to complete it forward; already written exact configuration after-images are recognized without replaying under a new identity. Local configuration preimages remain under `runtime/mcp/history/<operation-id>` and are excluded from public packages. Recovery refuses divergent user content. A missing managed installation may require an explicit repair plan.

Older manually configured project endpoints remain separate and retain their own scope and permission settings. External-reference diagnostics for those endpoints remain read-only. Restart or reconnect clients that still use an old process and verify `malts_installation` in the actual Host. See [MCP configuration](MCP_CONFIGURATION.md).

### Project MCP Entries And Upgrade Checks

Ordinary read-only projects inherit the global standard entry. Dedicated bindings, interpreters, environments or permissions can retain a project endpoint. Select `--workspace` / `--host-config` for update, Doctor and retirement checks; configuration precedence and actual Host loading are verified separately. `mcp-config --stable` follows the active generation while retaining fixed state and policy. MALTS provides six-Host reviewed entry changes, layer fingerprints, protected preimages and original-operation recovery without recreating project state; native scope and actual Host loading remain separate. See [MCP configuration](MCP_CONFIGURATION.md#selected-project-configuration) for commands and limits.

### Real Agent route evidence after update

After updating the controller or Host, inspect the selected execution route and its exact input binding. Relevant executable/configuration changes invalidate old qualification; a published version number does not refresh proof. Preserve original journals and results when updating during recovery. See [Real Agent scheduling](AGENT_SCHEDULING.md) for route selection, qualification and original-dispatch recovery.

The installer also distinguishes an unowned MCP entry, a modified managed entry and formatting-only drift. Formatting reconciliation remains an explicit plan against the exact installed source; semantic user changes are still protected.

The offline bootstrap verifier now checks v2.5.0 archives with matching internal version and tag. The release lint validates both values to catch future drift.

### Antigravity

Antigravity can share the MALTS installation with Codex, Claude Code, OpenCode and DeepSeek Harness. Select `-Tool Antigravity` for a new installation or `AllIncluded` for the original five Hosts. To include Qoder International, also pass `-ToolRootQoder` with its actual configuration directory. On an existing four-Host installation, use the update command introduced in 2.1.6 with all five roots to register Antigravity in the same transaction. The installer places the global instruction and skills under `~/.gemini/config` and manages the `malts` entry in `mcp_config.json`. Refresh MCP servers in Antigravity and call `malts_installation` to check the loaded version. Global integration provides the standard read-only MCP and task workflows. Managed Agent dispatch retains its existing Host qualifications.
