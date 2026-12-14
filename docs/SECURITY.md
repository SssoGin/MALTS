# Security

Security and privacy apply to the whole MALTS workflow, installation and distribution. Current version: **2.5.0**.

## Verify Before Use

Check actual repository/ref, VERSION, release identity and closed inventories. Verify ZIP before extraction; discover the installed runtime through the tool Boot and registry/pointer. Names and old receipts are not current integrity checks.

Check both provenance and current bytes. A trusted repository name does not prove that a local checkout is complete or that an extracted archive has safe paths. The lifecycle verifies declared inventories and rejects unexpected content before activation; discovery then checks the installation identity chain.

Use the actual source selected for this operation. A historical signature/hash or prior successful installation applies to its own input, not an edited guide/tree under the same version string. Preserve the mismatch for diagnosis and requalify the changed source instead of copying a trusted label onto it.

## Installed Provenance Privacy

Installed provenance binds source kind and content identity without exposing maintainer machine/source paths. Public repository/archive exclude private controls, databases, sessions, credentials and local evidence. Generic placeholder/current-user examples are not an invitation to publish real paths.

## Keep Local Data Local

Sensitive definitions/content use Windows current-user DPAPI and descriptors for owner, sensitivity, allowed purposes and retention. Encryption is not redaction or cross-user recovery proof. Derivatives require reviewed lineage and eligible purposes; withdrawal stops dependent reuse.

Evidence descriptors bind owner/target, classification, sensitivity, review, retention and allowed purposes. A body can be eligible for recovery while ineligible for derivation or Growth. Copying it into a report or changing its label does not satisfy those checks.

Current evidence derivation is a controller-reviewed operation with exact source identities and retained lineage; it is not an automatic sanitizer. Before reuse, the transitive source closure checks current bindings and access. Source withdrawal or expiry can stop a derivative even when its stored bytes are intact.

DPAPI protects content under the current Windows user profile. It does not certify that text is redacted or safe to publish, nor does it establish cross-user restore capability. Keep the original purpose checks and Host permissions in addition to encryption.

## Review Before Mutation

Grants bind actors/resources/effects and current task revisions; services check dependency, budget, epoch and admission. Preserve preimages. UNKNOWN effects are reconciled under original identities, not blindly retried. Managed fencing does not exclude arbitrary external editors. Protect secrets from shell arguments/history as well as output.

A managed adapter checks exact task/grant/resource/effect and current lease/epoch at its boundary. It can reject an old actor or changed file without proving that every other program on the machine is stopped. Inspect external editor/service writers when they affect the target.

For updates, preserve the current opened-file preimage and compare its hash before writing. If the result becomes uncertain, inspect the original operation and observed target; do not issue the same effect through a new actor/ID to evade the rejection. Recovery records must retain consumption and late observations.

The same principle applies to publication: review the exact staged paths and source identity, exclude private material, then verify the hosted result. An authorized repository push is not permission to export workspace databases or raw acceptance bodies.

## Retention And Recovery

Preserve binding/source-seals, original acceptance, uncertain effects and required backups. Age and candidate names are insufficient for cleanup. Restore within current v2 and reconcile later work/consumption; do not revive old permission.

## Report Security Issues

Send a minimal redacted reproduction through the [repository](https://github.com/SssoGin/MALTS). Never include keys, raw sessions or protected evidence bodies. See [State Contract](V2_STATE_CONTRACT.md).

## Governed adoption boundary

`legacy-adoption-preflight` checks an owned internal management layout or explicit external layout and Windows control-input support before persistent preparation; a valid layout grants no write permission. `legacy-adoption-apply` defaults to preview, binds the exact plan hash and current runtime, and uses real source seals, Windows input guards and SQLite definition rechecks. Its built-in profile covers reviewed MALTS control inputs and legacy transaction admission; it does not isolate arbitrary external applications or take over a business root.

Failure preserves the original adoption ID, plan, owned seals and private handoff evidence. Do not replay under a new ID or delete binding files to restore legacy authority. `workspace` distinguishes a legacy source, unbound imported store and sealed recovery scene. Adopted entry rechecks Project/plan/Task/dependency bodies and reports LONG_PROJECT, phase_ready and blockers. This is governance readiness, not a Grant or business acceptance. Effects on external roots need separately reviewed resources and adapters. See [adoption and upgrade](V2_PREVIEW_USAGE.md#v2-migration).

## Workspace Management Data and Migration

Ordinary new workspaces use `workspace-init` to place task state, managed evidence and recovery data under an owned `.malts` directory; explicit external layouts remain supported. Installation updates do not move existing projects. Healthy adopted stores can relocate through a read-only plan, backup/restore, current-effect review and formal forward switch. The new epoch does not restore old Grants/acceptance or activate a Phase automatically. Retain old stores, external historical references and source capsules according to their actual dependencies. See [workspace management and store relocation](MANAGEMENT_AND_RELOCATION.md) for steps and limits.

## Installed MCP Integration

Host configurations can contain credentials and private paths. The installer preserves their unrelated bytes, does not publish them or include their values in configuration plans, and retains exact local preimages only for recovery. Standard MCP startup and tool errors do not echo arbitrary input values. Default MCP access is read-only; selecting a workspace is not execution permission. Dependency packages are installed into the lifecycle-owned environment, never into a provider or another application’s environment.

New project configuration plans use current-user DPAPI for afterimages and recovery preimages, bound to Host, operation and exact target. Metadata remains private. Closed shapes and byte limits precede decryption; approved edits use exclusive single-link file handles and reject changed layers. Interrupted operations retain their original journal and block lifecycle mutation until recovery.

### Real Agent permission and evidence boundaries

Real Agent qualification is not authentication of arbitrary same-user callers. Controller-owned receipts require matching bytes, identity and supported checks; no Worker MCP endpoint records qualification or launches successors. Process-local allow lists and Task-bound MCP Grants restrict mediated effects without certifying every native tool or external writer. Transport logs omit raw output, reasoning and arguments; candidate bodies remain private and protected. Host-owned session logs follow their own retention rules. See [Real Agent scheduling](AGENT_SCHEDULING.md).

## Shared checkouts

Review the source of a shared helper before running it. A trusted layout describes relative directories and optional project context. It cannot set a download source, grant access or choose another member. Keep local bindings, private evidence, credentials and active state databases out of shared configuration. Treat setup conflicts as review items. Use [the setup preview](UPDATE.md#team-setup) before sharing changes.

## Maintenance notes

The optional [offline verifier](RELEASE_ARTIFACT.md#detached) requires a trusted verifier, current trust policy, independent digest and a reliable local clock. A digest from the same transport does not identify a publisher. Signed evidence authenticates bytes within that trust policy. It does not prove software quality or authorize installation.

The shared updater executes only through the verified original installation and approved Host scope. A checkout entry or profile cannot authorize global changes. The automatic path uses the publisher account, HTTPS and the GitHub asset digest. For a stricter offline policy use `pause-all` and manually verify trusted releases.
