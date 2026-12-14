# Changelog

## v2.5.0 — 2026-12-14

### English

#### Shared updates for personal and team workspaces

Upgrade the original installation once. Personal and team workspaces using that installation share one download and one update for the selected clients. The first eligible idle task checks for a stable v2 release. After a successful check, the next check waits at least seven days. Tasks, phases and evidence stay in their existing stores.

- An active run or unresolved effect defers the switch. A task cancelled after an explicit pause no longer blocks future updates by itself. A cancellation alone does not prove the worker stopped. Check the original transaction before retrying if an outcome is uncertain.
- Use `hold` to keep one project on an installed compatible generation. `pause` stops checks from this project. `pause-all` stops automatic updates for this installation.
- Inspect the shared inventory before retiring a version. Legacy cache references can be migrated and restored separately. An archive move frees no disk space.

#### Client and workflow support

Codex, Claude Code, OpenCode, DeepSeek Harness, Antigravity and optional Qoder International use the same nine workflows. The installer updates managed Skills and MCP configuration for selected clients. An open session may still use the earlier version. Reconnect its MCP server or use the matching CLI. Checks cover installation, routing and new connections. Model execution was outside the test scope.

#### Upgrade

Use the verified repository or distribution ZIP to update the original installation. Review the plan, selected tool roots and plan hash. An old project script alone cannot upgrade the shared installation. Existing v2 workspaces need no reinitialization. See `docs/UPDATE.md` for holds and recovery.

#### Package and verification

Check `MALTS-2.5.0.zip` against its published SHA-256 before extraction. GitHub source archives use a different layout. See `docs/RELEASE_ARTIFACT.md` and `docs/INSTALL.md` for verification and offline prerequisites. The weekly channel checks GitHub digests. Offline signature verification requires independent trust material.

### 简体中文

#### 个人和团队工作区共享更新

先将原有的全局安装升级一次。个人和团队工作区共用同一套安装时，新版只需下载一次，所选客户端一起更新。首次符合条件的空闲任务会检查稳定版。检查成功满 7 天后，下一个符合条件的任务再检查。已有任务、阶段和证据保留在原工作区。

- 其他任务正在运行或存在未决操作时推迟切换。任务主动暂停后再取消，保留的检查点不再单独阻止更新。仅有取消记录仍不足以证明执行已停止。结果不确定时先核对原事务。
- 用 `hold` 让当前项目引用已安装的兼容代际。`pause` 暂停当前项目发起检查，`pause-all` 暂停整套安装的自动更新。
- 归档旧版本前先查看共享版本清单。旧项目的版本引用可以单独迁移和还原，归档本身不会释放空间。

#### 客户端与技能

Codex、Claude Code、OpenCode、DeepSeek Harness、Antigravity 和可选的 Qoder 国际版共用 9 项技能。安装器同步更新所选客户端的受管技能与 MCP 配置。已打开的会话可能仍在使用旧版本，请重连 MCP 或使用与当前版本匹配的命令行。本次核验覆盖安装、技能路由和新连接，未调用真实模型。

#### 升级

使用核验过的仓库或分发 ZIP 升级原有安装，核对更新计划、客户端目录和计划哈希。仅替换旧项目脚本不能升级全局安装。已有 v2 工作区无需重新初始化。锁定与恢复见 `docs/zh-CN/UPDATE.md`。

#### 包体与校验

解压前核对 `MALTS-2.5.0.zip` 与发布页的 SHA-256。GitHub 源码归档的结构不同。包校验和离线前提见 `docs/zh-CN/RELEASE_ARTIFACT.md` 与 `docs/zh-CN/INSTALL.md`。周检查使用 GitHub 附件摘要。离线验签另需独立可信材料。

## v2.3.0 — 2026-12-14

### English

#### Project continuity and recovery

Existing v2 projects keep their tasks, stages and evidence. On eligible tasks the project entry checks for a stable update once seven days have passed since the last successful check. It verifies the selected runtime, checks workspace compatibility and can return to the previous verified version or the original installation. Resolve any uncertain effects before retrying an interrupted operation.

- Inspect cache size, references and retention reasons. Retire or restore a verified historical version without deleting its files.
- Growth distinguishes repeated evidence from independent support and keeps counterexamples and revoked evidence visible for review.
- A separate wheel bundle can supply offline dependencies. The optional Ed25519 verifier checks a separately signed archive and, when covered by that signature, its dependency manifest. This release uses the standard GitHub digest and has no detached production signature.

#### Client and workflow support

Codex, Claude Code, OpenCode, DeepSeek Harness and Antigravity remain the default set. Harness Desktop has an explicit profile. Antigravity keeps its own MCP configuration and a read-only delegated CLI route. Qoder International is an optional sixth client with nine workflow entries and read-only MCP. Its model execution has not been verified.

#### Upgrade

Use the verified repository or distribution ZIP. Review the installation plan and its hash, retain registered tool roots and reload the client after upgrading. Existing v2 workspaces need no reinitialization. If you distribute a standalone project entry, refresh it from the verified package to use the new recovery checks.

#### Package and verification

Compare the SHA-256 of `MALTS-2.3.0.zip` with the release page before extraction. See `docs/RELEASE_ARTIFACT.md` and `docs/INSTALL.md` for verification and offline prerequisites. The ZIP does not include dependency wheels or trust keys.

### 简体中文

#### 项目接续与异常恢复

已有 v2 项目保留原任务、阶段和证据。距上次成功检查满七天后，项目入口会在下一次符合条件的任务开始时检查稳定版。入口核对运行文件和工作区兼容性，必要时可回退到已核验的上一版或原安装。遇到执行结果不明的操作，先确认原操作的影响再重试。

- 可以查看各版本缓存大小、引用和保留原因，手动移出或还原已核验的历史版本，保留原文件。
- 成长系统区分重复证据和独立验证，保留反例和已撤回证据，方便复核。
- 安装器可使用另行准备的离线依赖包。可选的 Ed25519 验签工具能核验另行签名的归档，以及签名覆盖的依赖清单。本次发行使用 GitHub 摘要校验，未提供独立正式签名。

#### 客户端与技能

默认安装仍覆盖 Codex、Claude Code、OpenCode、DeepSeek Harness 和 Antigravity。DeepSeek Harness 增加桌面端配置。Antigravity 使用独立的 MCP 配置，命令行委派限只读审查。Qoder 国际版可单独选装，提供九项技能入口与只读 MCP，尚未验证真实模型执行。

#### 升级

使用已核验的仓库或分发 ZIP。审阅安装计划和哈希，保留已登记的客户端配置根，升级后重新加载客户端。已有 v2 工作区无需重新初始化。团队若单独分发项目入口，请从已核验的正式包同步入口脚本以使用新的恢复检查。

#### 包体与校验

解压前请核对 `MALTS-2.3.0.zip` 的 SHA-256 与发布页是否一致。校验步骤和离线准备分别见 `docs/zh-CN/RELEASE_ARTIFACT.md` 和 `docs/zh-CN/INSTALL.md`。分发包不含离线依赖和信任密钥。

## v2.2.2 — 2026-12-14

### English

#### Team project setup

The new `malts-team-project-init` Skill prepares the shared entry for a trusted checkout. A maintainer can ask an Agent to set up Studio with members in Workspaces. The preview shows five intended files. Existing instructions are preserved and conflicting entries stop setup. Repeat the preview to check that the entry is current.

The fixed path is `MALTS/project.json`. Studio becomes `MALTS_Studio`. Each member continues in their own v2 workspace. Setup does not initialize workspaces, change the shared installation or publish files.

#### Documentation

The English and Simplified Chinese guides now cover all nine workflows, weekly project updates, member selection and recovery. They distinguish the current read-only task board from proposed workbench capabilities.

#### Upgrade

Use the verified repository or distribution ZIP to update the shared installation. Reload the selected client to discover the new Skill. Existing project profiles remain valid. Personal projects need no team setup. Weekly checks can select a compatible project runtime without replacing the shared installation or reinitializing a workspace.

### 简体中文

#### 团队项目初始化

新增 `malts-team-project-init` 技能。维护者可以让 Agent 为受信任的共享检出建立团队入口，例如团队名为 Studio，成员目录为 Workspaces。助手先预览涉及的五个文件，保留已有手写指令，发现冲突时停止。应用后再次预览即可检查入口是否已就绪。

入口固定为 `MALTS/project.json`，Studio 对应 `MALTS_Studio`。成员继续使用各自的 v2 工作区。建立入口不会初始化成员工作区、修改共享安装或自动提交文件。

#### 文档更新

中英文指南覆盖全部九项工作流，补齐每周项目更新、成员定位与异常恢复说明，并区分现有的只读任务看板和后续工作台构想。

#### 升级

用已核验的仓库或分发包更新共享安装，重新加载客户端后检查新技能。已有项目配置继续有效，个人项目无需团队初始化。每周检查可选用兼容的项目版本，保留共享安装和已有工作区。


## v2.2.1 — 2026-12-13

### English

Teams can share one data-only project profile. Start in a member directory or a child folder to select the corresponding v2 workspace. A read-only locate command shows the selection and optional project context. Shared roots never select a member by guessing. Profiles cannot choose a feed, grant access, run a command or override personal update preferences.

Weekly checks now keep the local fast path when discovery crosses a clock second. Existing workspaces and the stable project entry remain compatible. No profile is required for personal use.

### 简体中文

团队可以共享一份纯数据项目配置。从个人目录或其子目录进入时，按路径选择对应的 v2 工作区。只读 locate 命令显示选择结果和可选的工程信息。从共享根进入不会猜测成员。项目配置不能指定下载源、授予权限、运行命令或覆盖个人更新选择。

修复首次检查跨秒时多做一次本地预检的问题。保持按周检查、原工作区和已有项目入口。个人使用无需配置。

## v2.2.0 — 2026-12-13

### English

Windows v2 workspaces now check stable releases on the first eligible task after seven days. No enrollment prompt is needed for project updates. A verified private runtime can serve that project without changing editor settings. Offline or busy workspaces keep their working version. Shared installation changes remain separate.

Added a read-only task board, a Growth workflow reference and five-host capability metadata. Completed neutral trials remain visible without vetoing later successful evidence. Harmful evidence continues to block validation. Existing v2 workspaces retain their state and never run initialization during an update.

### 简体中文

Windows 上的 v2 工作区默认每七天在首次符合条件的任务前检查稳定版。无需发送启用指令。新版通过验证后供当前项目单独使用，保留编辑器设置。离线或忙碌时继续使用可用版本。共享安装的升级单独管理。

增加只读任务看板、成长工作流参考和五端技能元数据。已结束的中性试验保留记录，允许后续独立成功证据参与审查。有害结果仍然阻止验证。已有 v2 工作区保留状态，升级不会重新初始化。

## v2.1.7 — 2026-11-24

### English

From Antigravity Desktop, MALTS can delegate a read-only review to the signed-in `agy` CLI and bring the result back to the chat. Dispatch is tied to the selected Task, reviewed profile, route qualification and project budget. A CLI failure before conversation creation is reported separately from a failed turn. The controller can inspect the original dispatch after an interruption. This route is for reviewing supplied material and returning text. File edits require a separately qualified Worker route.

On Windows, the local Antigravity profile can use the current manual system proxy for CLI dispatch. Explicit proxy environment variables remain available.

### 简体中文

现在可以在 Antigravity 桌面聊天中通过 MALTS 向已登录的 `agy` CLI 派发只读审查任务，并在同一聊天收回结果。派发绑定所选任务、已审阅配置、路线资格及项目预算。CLI 在创建会话前失败时，诊断会区分启动失败和会话中的执行失败。中断后可按原派发 ID 查询。本路线适用于审阅已提供的材料并返回文本。文件编辑仍需要具有对应资格的 Worker 路线。

Windows 上可在本机 Antigravity 配置中选用当前手动系统代理，供 CLI 派发使用。也可为控制端显式设置代理环境变量。

## v2.1.6 — 2026-11-23

### English

Antigravity can share the MALTS installation with Codex, Claude Code, OpenCode and DeepSeek Harness. Select `-Tool Antigravity` for a new installation or `AllIncluded` for all five Hosts. On an existing four-Host installation, run the 2.1.6 update with all five roots to register Antigravity in the same transaction. The installer places the global instruction and skills under `~/.gemini/config` and manages the `malts` entry in `mcp_config.json`. Refresh MCP servers in Antigravity and call `malts_installation` to check the loaded version. Global integration provides the standard read-only MCP and task workflows. Managed Agent dispatch retains its existing Host qualifications.

### 简体中文

Antigravity 可以与 Codex、Claude Code、OpenCode 和 DeepSeek Harness 共用 MALTS。首次安装时用 `-Tool Antigravity` 选择该宿主，或用 `AllIncluded` 选择全部五端。已有四端共享安装的用户可从 2.1.6 运行更新，选中原四端和 Antigravity，在同一事务中完成升级和登记。安装器在 `~/.gemini/config` 下部署全局指令和技能，并维护 `mcp_config.json` 中的 `malts` 条目。在 Antigravity 中刷新 MCP 服务后，调用 `malts_installation` 可查看实际加载的版本。此适配提供标准只读 MCP 和任务工作流。受管 Agent 调度仍按各宿主已有的验证范围使用。

## v2.1.5 — 2026-11-04

### English

Correct original-operation recovery routing: exact operation selection separates controller execution, registered Host evidence and restored-store review. Context explains unobserved liveness and the existing result-recording contract without enabling writes, replaying commands or replenishing budgets. Task, recovery and handoff instructions follow the same boundaries.

### 简体中文

修正原操作恢复路径：精确选择操作后区分控制端执行、受管 Host 证据与恢复状态库审查。上下文解释未观测的写者状态及已有结果登记合同，不开启写权限、不重放命令、不补充额度。任务、恢复和交接说明同步采用这些边界。

## v2.1.4 — 2026-11-04

### English

Task context distinguishes the connected endpoint's read/write policy from unobserved project-specific connections, with an optional caller-reported chat directory comparison. A separate bounded recovery view surfaces original pending operations even when history pagination shows older results. Lease expiry, absent Runs and missing receipts remain insufficient to claim writer shutdown or completed effects. This change does not migrate workspaces, grant permission or automatically reconcile operations.

### 简体中文

任务上下文区分当前端点的读写策略与尚未观察到的项目专用连接，并可比较调用者自报的聊天工作目录。独立、有界的恢复视图会列出原未结清操作，避免它们被普通历史分页中的旧结果遮住。租约到期、Run 缺失和没有回执仍不能证明写入者已停止或效果已完成。本次变更不迁移工作区、不授予权限、不自动结算操作。

## v2.1.3 — 2026-11-04

### English

Operation refusals now identify whether a grant, Task or Project has reached its operation limit and show the number of committed intents against that limit. The controller can inspect a selected grant with the read-only budget command; a pinned Worker sees its own grants' consumption and remaining allowance in its existing context.

The CLI and write-enabled MCP distinguish expired or revoked grants, stale Task revisions, Phase and dependency blockers, request mismatches, pending effects, resource and lease conflicts, and a stale runtime or unfinished installation. Existing state-conflict handlers can still use `STATE_CONFLICT`. Contention for the runtime admission mutex now reports `STATE_CONFLICT / RUNTIME_BUSY` instead of a generic input error. Reports use fixed descriptions without exposing private paths, identifiers or raw exception text.

Update the shared installation and reconnect clients still running an older MCP process. No workspace migration is required. Existing grants, operation history, budget consumption and recovery obligations retain their previous meaning.

The installer also distinguishes an unowned MCP entry, a modified managed entry and formatting-only drift. Formatting reconciliation remains an explicit plan against the exact installed source; semantic user changes are still protected.

The offline bootstrap verifier now checks v2.1.3 archives with matching internal version and tag. The release lint validates both values to catch future drift.

### 简体中文

操作被额度限制拒绝时，现可区分单份授权、任务和项目三个层级，并显示已登记的执行次数与上限。控制端可通过只读预算命令查询指定授权；绑定到任务的 Worker 可在原有上下文中查看自己名下授权的已用和剩余次数。

CLI 与启用写入的 MCP 也能区分授权到期或撤销、任务修订过期、阶段或依赖未就绪、请求不匹配、未结清的效果、资源或租约冲突，以及旧运行时和未完成的安装事务。既有客户端仍可处理顶层 `STATE_CONFLICT`；运行时准入锁被占用时，现在返回 `STATE_CONFLICT / RUNTIME_BUSY`，不再报通用输入错误。错误说明使用固定文本，不包含私人路径、标识符或原始异常内容。

更新四端共享安装后，重连仍在运行旧 MCP 进程的客户端即可。无需迁移工作区。既有授权、操作历史、累计消耗及未解决事项的恢复规则保持原义。

安装器也区分未受管理的 MCP 条目、受管条目的内容变化与仅格式变化。格式修复仍需以准确匹配的已安装来源生成明确计划；用户对配置内容的改动继续受到保护。

离线引导校验脚本的内部版本与标签现统一为 v2.1.3，能够正确校验当前分发包。发布静态检查同时核对两项值，避免后续只更新标签而遗漏内部版本。

## v2.1.2 — 2026-10-30

### Native responsibilities and controlled changes

The Codex native relay accepts Planner, Explorer, Memory Curator, Verifier and Worker. Qualification records use a separate route ID for each responsibility, preventing a later read-only role record from displacing another role. Existing records retain their original meaning and are not upgraded automatically.

Native Workers can return a closed file-change proposal for explicit controller review. The controller previews and applies a selected create/update using the original Task revision, dispatch actor, existing Grant and file adapters. Exact retained output and current inputs are rechecked; updates preserve a reviewed preimage, completed operations are not repeated, and cancelled dispatches cannot introduce effects. Standard MCP remains read-only. The Planner instruction uses current Task/Phase authority for adopted workspaces. See [Real Agent scheduling](docs/AGENT_SCHEDULING.md) for commands and assurance limits. Installation, source verification and real-role qualification remain separate results.

Native close-tool exceptions can be retained against the original admitted call without inventing an acknowledgement. A separate actual wait must establish shutdown/not-found; a still-running observation retains cancellation and consumed budgets.

New dispatches retain a protected runtime binding. Reopening the service without its optional runtime argument restores the original binding for new work; selecting another runtime is rejected. Legacy dispatches remain available for reconciliation but do not acquire proposal-effect rights implicitly. Existing workspaces keep their state format and do not need adoption again. Update through the shared four-Host lifecycle, then reconnect clients that still hold an older loaded process.

### 简体中文

Codex 原生桥接接受 Planner、Explorer、Memory Curator、Verifier 和 Worker 五种职责。资格记录为每种职责使用独立路线 ID，防止后登记的只读角色使另一角色的记录失效。已有记录保留原含义，不自动升级。

原生 Worker 可以返回闭合文件变更提案，由控制端明确审阅，使用原 Task 修订、派发 actor、已有 Grant 及文件适配器预览、应用所选创建或更新。执行前重新检查实际保留的返回和当前输入；更新保留已审阅前像，已完成操作不重复执行，取消后的派发不能引入效果。标准 MCP 保持只读。Planner 在已采用工作区中使用当前 Task/Phase 权威。命令与保证边界见[真实 Agent 调度](docs/zh-CN/AGENT_SCHEDULING.md)。安装、源码验证和真实角色资格仍分别判定。

原生关闭工具异常可保留在原已准入调用下，不伪造关闭确认；须由另一条真实等待确认停止／不存在。若仍运行，则保留取消意图和已消费预算。

新派发保留受保护的运行时绑定；重开服务时即使省略可选运行时参数，新工作仍恢复原绑定，选择其他运行时会被拒绝。旧派发保留对账路径，不隐式获得提案效果权限。既有工作区保持状态格式，不需要重新采用；通过四端共享生命周期更新，尚持有旧进程的客户端需重连。

## v2.1.1 — 2026-10-29

### Real Agent execution and qualification

Immediately before exposing the first native spawn, MALTS compares the queued profile binding and rechecks the captured input files. All four CLI profiles carry the selected installation binding into the process supervisor, which checks lifecycle admission at actual process launch. Configuration drift blocks new execution while original-dispatch queries, cancellation and already admitted receipt capture remain available for reconciliation. Execution receipts use `malts.agent-case-receipt.v2` and bind the route, capability, reviewed-input digest and profile binding at capture. Reusing an older receipt with new inputs, another route or another mode is rejected. Earlier unbound v1 execution receipts remain historical evidence and cannot qualify current execution; capture a new bounded real case instead of relabeling the old bytes.

MALTS adds reviewed CLI profiles for Codex, Claude Code, OpenCode and DeepSeek Harness, plus a separate Codex native-tool relay. The existing dispatch service retains Task identity, grants, cumulative budgets and uncertain-start recovery. Qualification is per route/mode/input binding and requires retained execution/output checks; synthetic cases, missing receipts, drift or contradictory outcomes cannot establish real qualification. Raw reasoning and transport output remain excluded from public logs. Native session closure and owned CLI process-tree exit retain different assurance boundaries.

The controller rejects mismatched workspace/state/Project profiles and dispatches belonging to another Task or revision. Codex native qualification also binds the selected responsibility. Upgrade through the existing four-Host lifecycle; qualification is local evidence and is not supplied by a version number or installation. Commands and limitations are in [Real Agent scheduling](docs/AGENT_SCHEDULING.md).

The installer also corrects dependency preparation on some longer Windows paths containing spaces or Chinese characters. It bootstraps the pinned pip directly into an empty owned environment, avoiding the base interpreter's older setuptools fixture paths, while preserving preparation rollback and global Python settings.

Transaction snapshots, restoration and owned-tree cleanup now handle extended internal Windows paths without changing persisted path identities or bypassing staged/projection path preflight. Explicitly reviewed MCP formatting repair accepts only registered entries whose semantic values still match the installation record. It restores Codex markers around the exact selected table, preserves unrelated settings and retains private preimages; ordinary updates continue to reject drift, and semantic changes remain conflicts. TOML table editing also preserves unrelated arrays of tables and quoted names containing `#`.

The owned MCP dependency profile updates to MCP 1.30.0, pip 26.2.2, setuptools 84.1.0 and certifi 2026.10.23; jsonschema 4.25.1 and PyYAML 6.0.2 remain pinned. Installation prepares these dependencies in its own environment. This addresses the audited dependency advisories without replacing global Python, changing stdio transport or broadening execution permissions.

Dependency subprocesses discard inherited `PIP_*` settings and disable external pip configuration files. External target, prefix and user-install settings therefore cannot redirect the managed installation. Standard proxy and TLS environment settings remain available.

### 简体中文

首次输出原生创建调用前，MALTS 比较排队时的配置绑定并重新核对输入文件。四端 CLI 执行配置均向监督器传递所选安装绑定，在实际进程启动时检查生命周期准入。配置漂移阻止新执行，原派发的查询、取消和已准入回执保存仍可用于对账。 执行回执使用 `malts.agent-case-receipt.v2`，在采集时绑定路线、能力、已审阅输入摘要及配置绑定。不能将旧回执重新登记为新输入、其他路线或其他模式的证据。旧的无输入绑定 v1 执行回执仍是历史资料，不能认证当前执行；应补充新的有界真实案例，不改写旧回执字节。

MALTS 新增 Codex、Claude Code、OpenCode、DeepSeek Harness 的已审阅 CLI 执行配置，并提供独立的 Codex 原生工具桥接。现有派发服务继续维护 Task 身份、授权、累计预算和启动不明时的恢复。资格按路线、模式和输入绑定记录，要求保留执行及产物检查；合成案例、缺失回执、输入漂移或矛盾结果不能认证真实资格。公共日志继续排除原始推理和传输输出。原生会话关闭与所属 CLI 进程树退出保留各自保证范围。

控制端拒绝工作区、状态库、Project 不匹配的配置，以及属于其他 Task 或修订的派发；Codex 原生资格还绑定所选职责。升级使用现有四端生命周期流程；资格属于本机执行证据，版本号或安装本身不提供资格。命令与限制见[真实 Agent 调度](docs/zh-CN/AGENT_SCHEDULING.md)。


安装器同时修正部分较长中文或空格路径下的依赖准备：向空的自有环境直接安装固定版本 pip，避免基础解释器旧 setuptools 测试数据的嵌套路径，保留准备失败回滚及全局 Python 设置。

事务快照、恢复及受管理目录清理支持内部 Windows 扩展路径，计划中的路径身份及暂存／投影路径预检保持。明确审阅的 MCP 格式修复仅接受解析值仍与安装记录一致的已登记条目，将 Codex 标记恢复到准确的所选配置表周围，保留无关设置及私有前像；普通更新仍拒绝漂移，值的变化仍视为冲突。TOML 配置表编辑同时保留无关的表数组和名称中包含 `#` 的引号键。

自有 MCP 依赖配置更新为 MCP 1.30.0、pip 26.2.2、setuptools 84.1.0、certifi 2026.10.23，继续固定 jsonschema 4.25.1 和 PyYAML 6.0.2。安装在自己的环境中准备这些依赖，处理已审计的依赖公告，不替换全局 Python、不改变 stdio 通信，也不扩大执行权限。

依赖子进程忽略继承的 `PIP_*` 设置并禁用外部 pip 配置文件，防止外部目标目录、安装前缀及用户级安装设置重定向受管理安装；普通代理及 TLS 环境设置继续保留。



## v2.1.0 — 2026-10-14

### Accurate native MCP diagnostics

Healthy Harness profile entries no longer report global shadowing when no same-name baseline is being overridden. Diagnostics preserve the Host's actual scope instead of classifying every non-user location as a project. Codex, Claude Code, OpenCode and Harness use the same advisory guards while retaining their own precedence rules. Installer-managed standard entries are verified against the recorded location and both entry and managed-byte fingerprints; healthy entries recommend retention, not moving them or creating an extra home copy.

### Inheritance advice follows the real plan

Inheritance is offered only after the actual preserving-edit strategy passes a read-only preview and has a real change to perform. Missing or disabled standard baselines, dedicated bindings, aliases, special policy, different interpreters and unsupported layouts remain explicit reasons to retain or review the entry. For Harness the baseline may be the managed profile; other Hosts use their user entry. Recommendations create no plans, journals, Projects, Grants or configuration changes.

### Interface and upgrade

The effective report's `source` can now express `LOCAL`, `PROFILE`, `HOME`, `HOME_DIRECTORY` and `OVERLAY` as well as `USER` and `PROJECT`. Consumers should not assume only two source labels. New `baseline_source`, `installation_managed`, `management_status` and `inherit_global` fields explain the evidence and action preconditions. Unknown ownership remains null. These additions do not change Schema69, existing state/binding/permissions or the readonly default MCP service.

Upgrade through the ordinary reviewed four-Host lifecycle and reconnect clients that have not reloaded. No manual profile relocation, new home entry or workspace adoption is needed. Original configuration and recovery policy remain in force; legacy operation records and published evidence are not rewritten.

### Verification limits

Checks cover the reported profile-only case, genuine cross-layer overrides, all four native formats, managed identity/drift, eligible and rejected inheritance, read-only preservation, compatibility and actual service connections. Disk analysis remains bounded to selected layers. Existing Host sessions, trust/managed requirements, unselected overrides and Harness dynamic/group/include/bundle composition remain separate observations; this release does not claim support for those advanced compositions or model/business performance.

## 简体中文

发布日期：2026-10-14（北京时间，UTC+08:00）。

### 准确的原生 MCP 诊断

Harness 的健康 Profile 条目在没有覆盖同名基线时，不再误报全局遮蔽。诊断保留宿主实际作用域，不把全部非用户位置都归为项目。Codex、Claude Code、OpenCode 与 Harness 共用建议守卫，同时保持各自优先级。标准受管条目按登记位置、条目指纹及受管字节指纹核验；健康条目建议保留，不要求搬移或额外创建 Home 副本。

### 继承建议与实际计划一致

仅当真正的保留式编辑策略通过只读预览、且确有可移除的合格覆盖时，才提供继承建议。缺少或禁用的标准基线、专用绑定、别名、专用策略、不同解释器及不支持的布局，均给出明确保留或审阅原因。Harness 可继承已核实的受管 Profile；其他宿主使用用户级条目。建议不创建计划、日志、Project、Grant，也不修改配置。

### 接口与升级

有效配置报告的 `source` 除 `USER`、`PROJECT` 外，还可表达 `LOCAL`、`PROFILE`、`HOME`、`HOME_DIRECTORY`、`OVERLAY`，调用方不应假定只有两种来源。新增的 `baseline_source`、`installation_managed`、`management_status`、`inherit_global` 说明证据及操作前提，未知归属保持 null。不改变 Schema69、既有状态／绑定／权限或默认只读 MCP。

通过普通四端生命周期审阅升级，再重连尚未加载的客户端。不需要手工搬 Profile、新建 Home 条目或重复采用工作区。原配置及恢复策略保持，旧操作记录和发布证据不改写。

### 验证边界

检查覆盖反馈中的单独 Profile、真实跨层覆盖、四种原生格式、受管身份与漂移、可行及被拒绝的继承、只读保全、兼容性及实际服务连接。磁盘解析仍限于所选层；既有宿主会话、信任／受管要求、未选择覆盖，以及 Harness 的动态／分组／include／bundle 组合需分别核实。本版不宣称补齐这些高级组合，也不宣称模型或业务性能收益。


## v2.0.9 — 2026-10-14

### Four-Host configuration management

Claude Code project/local entries, OpenCode JSON/JSONC layers and DeepSeek Harness selected profile/home/explicit overlays use the same reviewed plan, preserving execution and original-operation recovery as Codex. Diagnosis follows native precedence; actual Host loading, trust and unselected overrides remain separately unverified. Interpreter, binding, environment, permissions and unrelated configuration are retained.

Shared four-Host workspace checks keep each native format in its own resolver; JSON and Cordis files are not treated as Codex TOML when all Hosts are selected together.

### Configuration safety and recovery

New configuration plans and recovery preimages protect whole-file payloads with Windows current-user DPAPI instead of exposing reversible hex. Closed plan validation binds context, target identities, layer fingerprints and bounded payloads. Writers reject hardlinks and changed file identities. Recovery supports interrupted multi-file operations and configurations whose protected plans exceed 1 MiB; divergent external edits require review. Unsettled project operations block lifecycle mutation. Native Harness expressions outside MALTS are preserved without evaluation.

### MCP dependency fixes

The MCP Python SDK pin becomes 1.28.1, including upstream fixes for experimental tasks, authenticated HTTP sessions and WebSocket origin validation. MALTS standard and dedicated services retain stdio; no network transport or experimental task API is enabled. The ordinary installation lifecycle prepares the new owned environment; independently selected project interpreters remain their owner's responsibility.

The owned environment also pins pip 26.2 and setuptools 83.0.0. Its installer upgrades pip before SDK installation and requires binary wheels, avoiding source-build execution. This repairs recorded installer-package advisories without changing global Python or provider environments; unavailable compatible wheels stop installation for review.

### Upgrade and verification

Use the ordinary reviewed four-Host update, then reconnect clients that have not reloaded their configuration. Existing Projects, stores, bindings, Grants and Phase/Task history retain their contracts; no workspace adoption or business-state relocation is performed. Project interpreters remain explicitly selected. Protected plans require their original Windows user; divergent external edits require review before recovery.

Verification includes four native configuration formats and scope rules, secret-free plan previews, preserving apply/restore and interrupted multi-file recovery, hardlink rejection, lifecycle admission, two actual competing processes, eight actual standard/dedicated stdio connections and dependency advisory checks. These checks do not establish that every existing Host session reloaded. Harness bundle/group/include composition and dynamic MALTS expressions remain outside the bounded disk editor; native trust/managed and unselected overrides remain unobserved.

## 简体中文

发布日期：2026-10-14（北京时间，UTC+08:00）。

### 四端配置管理

Claude Code 的项目与本地条目、OpenCode 的 JSON/JSONC 配置层，以及 DeepSeek Harness 的所选 Profile、Home 和显式覆盖层，共用与 Codex 相同的审阅计划、保留原配置的执行和原操作恢复流程。诊断遵循原生优先级；实际宿主加载、信任和未选择的覆盖层分别保留未知。解释器、绑定、环境、权限及无关配置保持原选择。

四端联合检查同一工作区时，各原生格式由对应解析器处理；不会把其他宿主的 JSON 或 Cordis 文件当作 Codex TOML 解析。

### 配置安全与恢复

新计划及恢复前像通过 Windows 当前用户 DPAPI 保护整份配置，替代可逆十六进制内容。封闭格式校验绑定上下文、目标身份、层指纹及有界载荷。写入拒绝硬链接和文件身份漂移；恢复支持文件间中断及加密计划超过 1 MiB 的配置，外来修改须审阅。未结清的项目操作阻止生命周期变更；无关 Harness 原生表达式保留但不求值。

### MCP 依赖修复

MCP Python SDK 固定版本更新为 1.28.1，包含上游实验任务、HTTP 会话主体和 WebSocket 来源校验的安全修复。MALTS 标准及专用服务仍使用 stdio；不启用新的网络传输或实验任务接口。新依赖环境通过普通安装生命周期准备，项目自己选择的解释器仍由其所有者维护。

所属环境同时固定 pip 26.2 与 setuptools 83.0.0。安装器先更新 pip，再安装 SDK，并要求二进制 wheel，避免执行源码构建。这修复安装工具的已知公告对应版本，不改变全局 Python 或宿主环境；没有兼容 wheel 时停止安装并说明。



### 升级与验证范围

通过普通四端更新计划完成升级，再重连尚未加载新配置的宿主。已有 Project、状态库、binding、Grant 和 Phase／Task 历史保持原合同；不重复采用工作区，不搬动业务状态。专用项目的解释器保持明确选择；加密计划需原 Windows 用户解密，外来修改须先审阅再恢复。

验证覆盖四种原生配置格式与作用域、计划预览不暴露敏感值、保留配置的应用和恢复、文件间中断、硬链接拒绝、生命周期互斥、两个真实进程竞争、八次标准／专用服务 stdio 连接及依赖公告检查。这些结果不证明全部已有宿主会话重新加载。Harness 的 bundle、group、include 组合及 MALTS 动态表达式仍不在有界磁盘编辑范围；宿主信任、受管层及未选择的覆盖仍待实际核实。

## v2.0.8 — 2026-10-13


### Project-aware MCP diagnostics

MALTS now explains the selected project's MCP entry separately from the installed payload and the global service connection. Codex user and selected project layers are merged within a bounded scope. Reports show the effective source, standard or dedicated endpoint, enabled state, generation and same-name shadowing. A same-version dedicated entry is recognized as a different interface, and partial disabled overrides and differently named servers are handled separately. Inspection does not edit configuration or create project state.

Ordinary read-only projects inherit the installer-owned global `malts` entry and choose their existing workspace per request. Dedicated project bindings, interpreters, environments and restricted write policies remain supported. Project trust, Profile/CLI overrides and the currently loaded Host session remain explicitly unverified when unavailable; a cold connection is not reported as proof that an open chat has switched.

### Stable dedicated endpoints

All four Host configuration fragments can use `mcp-config --stable` with the verified tool root. The fixed launcher selects the active generation on each start while retaining the existing Project, store, resource root, actor, authority, Task/dispatch and permission contract. The chosen project interpreter is preserved. This removes the need to rewrite a generation directory after each upgrade, while fixed state bindings still require review after relocation. The standard endpoint remains read-only and no new execution rights are issued.

### Reviewed configuration changes

New `mcp-project-plan`, `mcp-project-execute` and `mcp-project-recover` commands support an explicitly selected Codex project TOML file. The `stable-project` strategy changes only launch arguments. Explicit `inherit-global` removes only an eligible same-name project entry and child tables, preserving other servers, comments, encoding and settings. Different interpreters, environments, disabled/custom policy and protected or bounded write settings are rejected for inheritance and retained for review.

Plans bind target and inspected-layer fingerprints. Windows exclusive handles protect application; local preimages and the original operation journal support forward recovery and guarded restoration. Divergent user edits are preserved. No whole-file deletion, silent server renaming, automatic project adoption or new global project database is introduced.

### Update and retirement consistency

Ordinary install/update planning, Doctor and generation retirement share repeated explicit workspace/configuration inputs. PowerShell installation and update entry points expose `-Workspace` and `-HostConfig`. Updates reject selected project-file drift and return the selected diagnostic scope after completion. Retirement rejects known selected references to the retiring generation, unreadable selected configurations and changed reference guards. Scope is reported rather than claiming a complete computer-wide reference inventory; active old processes require separate authorized inspection and reconnection.

### Upgrade and verification limits

Update through the normal reviewed lifecycle from the public repository, then reconnect the affected Hosts. Schema69, existing stores, bindings and Task/Phase history are retained; MCP configuration work does not rerun adoption or reactivate a project. A dedicated endpoint can retain its existing versioned form, use the new stable fragment, or be explicitly reviewed for global inheritance.

Verification covers selected-layer diagnostics, configuration preservation and drift, operation recovery, known-reference retirement blocking, isolated lifecycle installation/update, actual stdio connections and existing MCP/lifecycle regressions. Codex's preserving project editor is qualified on Windows. Other Hosts' project-layer precedence and automatic project editors, all already-open Host sessions, arbitrary external writers and business/model performance are not claimed as verified.

## 简体中文

发布日期：2026-10-13（北京时间，UTC+08:00）。

### 面向所选项目的 MCP 诊断

MALTS 将所选项目入口与安装载荷、全局服务连接分别说明，在有界范围内合并 Codex 用户级与项目配置层。报告给出生效来源、标准或专用端点、启用状态、代际及同名覆盖。同版本专用条目仍被识别为不同接口；局部禁用覆盖和不同名称服务器分别处理。检查不编辑配置，不创建项目状态。

普通只读项目继承安装器维护的全局 `malts`，每次请求选择既有工作区。固定项目、解释器、环境和受限写策略继续支持。项目信任、Profile 或命令行覆盖及当前宿主会话无法观测时明确保留未知；冷连接成功不证明已经打开的聊天切换入口。

### 稳定的项目专用入口

四端配置片段均可通过 `mcp-config --stable` 与已核实工具根生成。固定启动器每次启动选择活动代际，同时保留原 Project、状态库、资源根、actor、authority、Task、dispatch 和权限合同，项目解释器保持原选择。后续升级不必手改代际目录；状态库迁址后的固定绑定仍须审阅。标准端点保持只读，不增加执行权限。

### 审阅后调整配置

新增 `mcp-project-plan`、`mcp-project-execute`、`mcp-project-recover`，用于明确选择的 Codex 项目 TOML 文件。`stable-project` 只改启动参数；明确选择 `inherit-global` 后，才移除符合条件的同名项目条目和子表，保留其他服务器、注释、编码和设置。不同解释器、专用环境、禁用或自定义策略、受保护内容捕获和限定写权限不自动合并，留待审阅。

计划绑定目标和所检查配置层的指纹，应用使用 Windows 独占句柄；本机前像和原操作记录用于前向恢复及受校验的还原。用户后续修改保留。不删除整个配置文件、不无声重命名服务器、不自动采用项目，也不建立混合项目的全局数据库。

### 更新与退役检查一致

普通安装更新计划、Doctor 和代际退役接受同一组显式工作区及配置输入；PowerShell 安装更新入口提供 `-Workspace`、`-HostConfig`。更新拒绝所选项目文件漂移，完成后仍报告所选范围。退役拒绝已知所选文件对待退役代际的引用、不可读配置及变化的引用指纹。报告说明范围，不宣称全机无引用；旧运行进程仍须另外获得授权后检查和重连。

### 升级与验证边界

从公开仓库按普通生命周期预览、审阅和更新，再重新连接受影响宿主。Schema69、既有状态库、绑定及 Task、Phase 历史保留；MCP 配置调整不重新采用或自动激活项目。专用端点可以保留原版本路径、采用稳定片段，或明确审阅后继承全局。

验证覆盖所选层诊断、配置保持和漂移、原操作恢复、已知引用退役阻塞、隔离安装更新、实际标准输入输出连接以及既有 MCP 和生命周期回归。Codex 项目保留式编辑按 Windows 配置验证。其他宿主项目层优先级及自动编辑、全部既有宿主会话重载、任意外部写者和业务或模型性能没有作为已验证结论。

## v2.0.7 — 2026-10-13

### English

Release date: 2026-10-13, Asia/Shanghai (UTC+08:00).

MALTS retains its full project, task, verification, recovery, collaboration and experience workflows. This maintenance release makes MCP part of ordinary installation and updates for Codex, Claude Code, OpenCode and DeepSeek Harness.

### Required MCP setup

- Installation creates a lifecycle-owned Python environment with pinned MCP, JSON-schema and safe YAML dependencies. It registers the enabled `malts` service for each selected Host; a separate opt-in step is no longer needed.
- OpenCode JSON and JSONC global layers can coexist. The installer preserves both files and maintains the same owned entry in their merged configuration.
- A fixed launcher resolves the active generation through verified Host Boot/registry/pointer identity, so future version updates do not leave the managed service pointing at a retired script.
- Configuration edits preserve unrelated model settings, accounts, other MCP servers, comments and text encoding. Only installer-owned entries are maintained; conflicting unowned entries and user edits stop the affected operation. Local configuration preimages remain available for recovery and never enter public packages.

### Workspace use and permission

- Installation status and packaged workflows are available before a project exists. Project tools take the current workspace and verify its existing native/adopted locator per request, including the current state directory after relocation.
- Available tools cover version/readiness, workflow reference, workspace entry, project contract, Task context and current acceptance evidence. The default service is read-only; installation does not create a global Project, adopt a workspace, issue Grants, launch Agents or activate a Phase. Explicit controller execution and bounded write endpoints retain their existing policy.

### Update, recovery and verification

- Dependency preparation precedes activation. Managed configuration and actual stdio connections must pass before installation reports success. An exact same-generation update checks connections without rewriting the installed generation.
- Failure after v2 activation retains the original transaction for forward recovery. Exact already-written configuration after-images are recognized; divergent user content is preserved for review. Uninstall removes only the owned service entry and retains other settings/recovery material.
- Four-Host configuration formats and isolated cold connections are checked. A cold connection proves a newly started server, not that every already-running Host session has reloaded. Reconnect/restart such clients and invoke `malts_installation` to confirm 2.0.7.

### Upgrade requirements and limits

Use the ordinary reviewed Update plan for the installation’s actual registered Hosts. Core state remains Schema69; this update performs no business-project migration. First MCP setup needs the pinned Python packages; the ZIP does not bundle their wheels, so offline setup requires an existing verified environment or an available local package source. Existing manually configured project endpoints retain their own bindings and permissions. No model performance, cost saving, arbitrary external-writer fencing or automatic write authority is claimed.

### 中文说明

发布日期：2026-10-13，采用 Asia/Shanghai（UTC+08:00）。

MALTS 保留完整的项目、任务、验证、恢复、协作与经验工作流。本次维护版本将 MCP 纳入 Codex、Claude Code、OpenCode 和 DeepSeek Harness 的普通安装与更新。

### 必需的 MCP 配置

- 安装建立生命周期维护的独立 Python 环境，包含固定版本的 MCP、JSON Schema 和安全 YAML 依赖；为每个所选宿主注册并启用 `malts` 服务，不再需要另行选择开启。
- OpenCode 全局 JSON 与 JSONC 配置可同时存在。安装器保留两个文件，在合并配置层中维护相同的受管理条目。
- 固定入口通过核实后的宿主 Boot、注册表和活动指针解析当前代际，避免后续更新让受管理服务继续引用已退役脚本。
- 配置修改保留无关模型设置、账号、其他 MCP 服务、注释及文本编码。仅维护安装器拥有的条目；未经管理的同名条目和用户修改会阻止相关操作。本机配置前像用于恢复，不进入公开包。

### 工作区使用与权限

- 项目尚未建立时即可读取安装状态及工作流说明。项目工具接收当前工作区，每次请求核验已有原生或采用定位，包括重定位后的当前状态目录。
- 工具覆盖版本与就绪状态、工作流说明、工作区入口、项目合同、任务上下文和当前验收证据。默认服务只读；安装不创建全局项目、不采用工作区、不发放 Grant、不启动 Agent，也不激活阶段。控制端执行和明确限定的写端点继续遵循原有策略。

### 更新、恢复与验证

- 激活前准备依赖；受管理配置和实际 stdio 连接必须通过，安装才报告成功。准确的同代际更新检查连接，不重写已安装代际。
- v2 激活后失败保留原事务用于前向恢复；已经写入且完全匹配的配置后像可以识别，不同的用户内容保留供审阅。卸载仅移除受管理服务条目，保留其他设置及恢复资料。
- 检查四端配置格式和隔离冷连接。冷连接证明新启动服务可用，不能证明所有已有宿主会话已重新加载。必要时重连或重启客户端，调用 `malts_installation` 确认 2.0.7。

### 升级要求与限制

使用普通审阅后的更新计划，传入该安装实际登记的宿主。核心状态仍为 Schema69，不进行业务项目迁移。首次 MCP 配置需要取得固定版本的 Python 依赖；ZIP 不包含其 wheel，离线配置须已有核验过的环境或可用的本地包源。已有人工配置的项目端点保留各自绑定和权限。不声明模型性能、费用节省、任意外部写者阻断或自动写入权限。

## v2.0.6 — 2026-10-13

### English

Release date: 2026-10-13 in Asia/Shanghai (UTC+08:00).

- Added a shared read-only MCP configuration inspector for Codex, Claude Code, OpenCode and DeepSeek Harness. It checks recognized MALTS entries, generation registration, script existence, state directories and Project/resource bindings, with separate results for missing, unsupported and failed checks.
- Added `mcp-config --check <file>` to compare a deployed entry with the selected binding. It reports differences without replacing the file or exposing unrelated credentials; authority values are redacted.
- Added external Host configuration diagnostics to `doctor` and regeneration advice after installation/update, shared-root consolidation and state relocation. Drift does not invalidate a committed transaction or imply that the installed payload is corrupt.
- Clarified that project Markdown controls accept UTF-8 with or without BOM. No BOM warning or validator change is introduced; Skill front matter and other file formats retain their existing encoding contracts.
- Scope remains bounded to known locations and explicitly selected files. Block YAML needs an available optional safe parser; unsupported formats and absent parser support remain unverified. Configuration checks do not prove a live MCP connection or grant execution authority.

### 中文说明

发布日期：2026-10-13，采用 Asia/Shanghai（UTC+08:00）。

- 新增 Codex、Claude Code、OpenCode、DeepSeek Harness 共用的只读 MCP 配置检查。检查已识别的 MALTS 条目、安装代际登记、脚本存在性、状态目录及项目／资源绑定，分别报告缺失、不支持和检查失败。
- 新增 `mcp-config --check <file>`，对比落地条目与所选绑定。报告差异，不覆盖文件、不展示无关凭据；授权字段的值经过遮蔽。
- `doctor` 增加外部宿主配置诊断；安装、更新、统一安装根和状态迁址后提示需要重新生成的配置。漂移不撤销已提交的事务，也不等同于安装载荷损坏。
- 明确项目 Markdown 控制文件接受带或不带 BOM 的 UTF-8。不新增 BOM 警告、不修改校验器；Skill 前置区及其他文件格式仍遵循各自编码合同。
- 范围限定为已知位置与明确选择的文件。块式 YAML 需要可用的可选安全解析器；格式不支持或解析器缺失时保留未验证结论。配置检查不证明 MCP 实际连接，也不授予执行权限。


## 2.0.5 — 2026-10-12

Released 2026-10-12 (Asia/Shanghai, UTC+08:00). MALTS retains the full project planning, task continuity, controlled execution, verification, recovery, collaboration and experience workflow through the shared core for Codex, Claude Code, OpenCode and DeepSeek Harness.

## Added and improved

- **Separate entry and package outcomes.** Runtime discovery, valid workspace binding and optional deep-package checking retain their own conclusions. Package checking distinguishes not performed, unavailable, failed and verified. A failed or unavailable check does not manufacture installation integrity or execution permission. Default entry reporting remains compatible; `--strict` supplies nonzero condition-failure exits for automation.
- **Original-journal next actions.** Relocation status explains preparation, quarantined restore, reconciliation, forward readiness/cutover and active Phase readiness through completion_level and next_required_actions. Suggestions do not execute automatically, replace the operation ID or drop failed attempts.
- **One current final verification report.** `workspace-final-verify` checks runtime, binding/locator, selected epoch, original cutover/old-authority closure, current Project/Phase plan, Tasks and dependency structure, and fingerprints the report. It preserves distinctions between active store, ready governance, paused business work and ungranted execution. The database snapshot and rechecked files are not an atomic external-process snapshot.
- **Explicit continuation after restore.** `recovery-next-task-actions` and task-queue show recovery dispositions, revision/Phase/dependency blockers and formal next steps. The controller-only `task.resume-after-recovery` prepares a matching paused Task as READY after current-epoch review and dependency/effect checks; it creates no Run, grants no permission, restores no old acceptance and replenishes no budget. Replanning and ordinary owned-checkpoint resume remain separate workflows.
- **Clear authority and assurance labels.** Adopted binding, located native state and explicit native state are distinguished. Adopted projects need no native.json. Operation success, workspace verification, governance readiness, execution authorization and operator-attested coverage are reported separately; external isolation remains UNKNOWN without independent proof.
- **Public Windows long-path regression.** Public CI adds an owned native relocation case covering 260+ managed backup/restore paths, actual handoff, old-store fencing, original-ID replay and continuation guidance. It records the runner's registry setting without changing it. Existing local zero-setting and native/adopted interruption evidence retain their scopes.
- **Bilingual integration guidance.** Existing product guides add complete final-verification, strict-report and recovery continuation examples. Project-specific missing Unity helpers are identified as integration work, with a real MALTS entry alternative and separate Editor-check responsibilities.

## Upgrade and limits

Use the normal four-tool shared lifecycle update. Schema69, project bindings and cumulative budgets remain unchanged; installation does not relocate or resume business projects. Cache integrity and safe diagnostics introduced in2.0.4 remain supported. Follow the [management/recovery guide](https://github.com/SssoGin/MALTS/blob/v2.0.5/docs/MANAGEMENT_AND_RELOCATION.md).

Checks use owned fixtures and actual installed interfaces. Governance readiness is not business acceptance or a Grant. External writer isolation, authenticated native Agent qualification, cross-user/machine recovery and universal model/performance claims remain unqualified. The feedback author's Unity project is unavailable on this maintenance host; its missing local helper is not fabricated or declared repaired.

## 中文说明

发布日期为2026-10-12，采用 Asia/Shanghai（UTC+08:00）。MALTS 保留完整的项目规划、任务接续、受控执行、验证、恢复、协作及经验工作流，Codex、Claude Code、OpenCode、DeepSeek Harness 沿用四端共享核心。

### 新增与改进

- **分离入口与包检查结论。** Runtime发现、有效工作区binding和可选深度包检查分别报告。包检查区分未执行、不可用、失败与已核验；检查失败或不可用不制造安装完整或执行许可。默认报告语义兼容，自动化可用--strict获得条件不满足的非零退出。
- **原操作记录的下一步。** 迁址状态以completion_level和next_required_actions解释准备、隔离恢复、效果审查、前向就绪／切换及活动Phase就绪。建议不自动执行，不替换操作ID，也不丢弃失败尝试。
- **一份当前最终核验报告。** workspace-final-verify核runtime、binding／locator、所选epoch、原切换及旧权威、当前Project/Phase实际计划、Task与依赖结构，并生成报告指纹。活动库、治理就绪、暂停业务及未获执行授权保持区别；数据库快照与文件复核不等于外部进程的原子快照。
- **显式的恢复后续办。** recovery-next-task-actions和task-queue给出恢复处置、修订／Phase／依赖阻塞与正式下一步。控制端task.resume-after-recovery经当前epoch审查和依赖／效果检查，仅准备匹配暂停Task为READY，不创建Run、不授权限、不恢复旧验收、不补预算。重计划与普通owned-checkpoint恢复仍是不同路径。
- **清楚的权威及证据标签。** 区分已采用binding、带定位文件原生库及显式原生库；已采用项目不要求native.json。操作成功、工作区核验、治理就绪、业务授权和操作者覆盖分别显示，外部隔离无独立证明时仍为UNKNOWN。
- **公开Windows长路径回归。** 公开CI增加自有原生迁址案例，覆盖260+受管路径备份／恢复、真实交接、旧库失效、原ID重放及续办建议。记录runner的实际注册表配置，不修改它。本机配置为0及原生／已采用中断证据继续保留各自范围。
- **双语集成指引。** 现有产品文档补充可执行的最终核验、严格报告和恢复续办范式。项目缺失Unity脚本明确归为集成工作，提供实际存在的MALTS替代入口，并说明Editor仍须单独核查。

### 升级与限制

通过常规四端共享生命周期更新。Schema69、项目binding与累计预算保持不变；安装不迁址或恢复业务项目。2.0.4加入的缓存完整性及安全诊断继续支持，步骤见[管理与恢复说明](https://github.com/SssoGin/MALTS/blob/v2.0.5/docs/zh-CN/MANAGEMENT_AND_RELOCATION.md)。

验证采用自有夹具和实际安装接口；治理就绪不等于业务验收或Grant。外部写者隔离、原生Agent身份／资格、跨用户跨机器恢复及普遍模型／性能效果仍未认证。反馈作者的Unity工程不在本维护机上，不伪造或宣称修复其缺失本地脚本。

## 2.0.4 — 2026-10-12

Released 2026-10-12 (Asia/Shanghai, UTC+08:00). MALTS retains its project planning, task continuity, controlled execution, verification, recovery, collaboration and experience workflows, with one shared core for Codex, Claude Code, OpenCode and DeepSeek Harness.

## Fixes and improvements

- **Stable deep installation verification.** Exact payload and metadata identity remain required. Reproducible current-interpreter caches are verified separately without executing cache code; corrupt caches, changed source and unlisted files still fail. Nothing deletes caches or rewrites installed manifests to manufacture success.
- **Consistent native authority entry.** Superseded original stores report SUPERSEDED and write_allowed=false at entry negotiation; current located-native entries remain distinguishable. Existing task/operation write and execution fences continue to apply.
- **Actionable safe diagnostics.** Package errors retain cause code, stage, manifest context and counts. Plan-hash mismatch identifies the stage and safe expected/computed hashes with original-ID recovery guidance. MCP adds malts_entry_status for its bound project using the same implementation.
- **Lifecycle capabilities with separate meanings.** Automatic schema upgrade, existing-store relocation and legacy-control adoption have distinct machine-readable objects. The old migration_supported field remains deprecated compatibility metadata.
- **Explicit recovery and execution assurance.** Results distinguish reconciled registered effects from external-writer isolation, which remains UNKNOWN without independent proof. Empty database inventories cannot imply global quiescence; a declarative report cannot promote isolation to independently verified. Strong independently qualified adapter requirements are rejected as UNQUALIFIED_ADAPTER.
- **Isolated backup recovery verification.** An explicit preview/apply mode restores into a new destination, checks definitions, plans, dependency structure and stored references, and reports content_recovery_verified only for its declared current-user scope. It does not replace production state, reactivate a Phase or grant resume/execution. Physical source/backup bytes, manifest and restored semantic identities are reported separately.
- **Windows UTF-8 and post-migration guidance.** JSON stdout/stderr use strict UTF-8; Chinese/emoji authorization references can round-trip through files and reviewed hashes. Complete source-kind examples include old-state-dir for explicit native stores. A read-only workspace-audit and staged preservation manifest avoid treating legitimate management additions as original-content loss, while unreviewed additions remain visible.

## Upgrade and verification scope

Update through the shared lifecycle. Schema69 and project bindings stay unchanged; installation neither relocates projects nor edits their local preparation scripts. Preserve original journals and recovery materials. Follow the [management and recovery guide](https://github.com/SssoGin/MALTS/blob/v2.0.4/docs/MANAGEMENT_AND_RELOCATION.md).

Tests cover owned fixtures and installed interfaces, including current-interpreter cache reproduction/tampering, authority consistency, Unicode round-trip, UNKNOWN writer coverage, native/adopted relocation and isolated recovery. Scope and actual Windows/Python results are recorded separately at delivery. General external-process isolation, native Agent authentication/qualification, cross-machine/user recovery and performance improvements are not certified by this patch. Stored blob integrity does not prove all evidence plaintext is recoverable. The feedback authors' production projects are not modified or declared migrated.

## 中文说明

发布日期为2026-10-12，采用 Asia/Shanghai（UTC+08:00）。MALTS 保留项目规划、任务接续、受控执行、验证、恢复、协作及经验工作流，Codex、Claude Code、OpenCode 与 DeepSeek Harness 共用一套核心。

### 修复与改进

- **稳定的深度安装核验。** 用户载荷及metadata仍须精确匹配；当前解释器缓存单独从已验证源码复现，不执行缓存代码。损坏缓存、源码变化和未列文件继续拒绝。不删除缓存或改写安装manifest制造成功。
- **一致的原生库权威入口。** 被取代旧库在入口阶段返回SUPERSEDED和write_allowed=false；当前带定位文件原生入口明确分类，既有Task、操作写入和执行拒绝仍生效。
- **可用且脱敏的诊断。** 包错误保留原因码、阶段、manifest上下文和计数。计划哈希不符返回阶段、安全的expected/computed哈希及原ID接续提示。MCP增加malts_entry_status，使用同一实现检查其配置项目。
- **区分生命周期能力。** 自动schema升级、已有库迁址和旧控制资料采用分别提供机器可读对象；原migration_supported仅保留为弃用兼容字段。
- **明确的恢复与执行证据边界。** 回执区分已协调登记效果与外部写者隔离；后者无独立证明时保持UNKNOWN。数据库清单为空不表示全局静默，声明式报告不能提升为独立隔离证明。要求独立适配器资格的强执行请求以UNQUALIFIED_ADAPTER拒绝。
- **隔离备份恢复核验。** 明确的预览／应用模式在新目录恢复，回读定义、实际计划、依赖结构及存储引用；content_recovery_verified仅表示声明的当前用户检查范围。不替换生产库、不激活Phase、不授予resume或执行。源文件、备份文件、manifest和恢复语义状态身份分别报告。
- **Windows UTF-8及迁移后指引。** JSON标准输出和错误输出统一严格UTF-8，中文及emoji授权引用可经保存与审阅哈希往返。完整来源示例补齐显式原生库的old-state-dir。只读workspace-audit及分阶段保全清单区分合法新增管理资料与原内容损失，未审阅新增仍保留待核。

### 升级与验证范围

通过共享生命周期更新，Schema69及项目绑定保持不变；安装不搬项目，也不修改项目本地准备脚本。保留原操作记录与恢复材料，步骤见[管理与恢复核验说明](https://github.com/SssoGin/MALTS/blob/v2.0.4/docs/zh-CN/MANAGEMENT_AND_RELOCATION.md)。

验证使用自有夹具和安装接口，覆盖当前解释器缓存复现及篡改拒绝、权威一致性、Unicode往返、UNKNOWN写者覆盖、原生／已采用迁址及隔离恢复。实际Windows/Python环境和证据范围在交付时分别记录。本补丁不认证通用外部进程隔离、原生Agent身份及资格、跨用户跨机器恢复或性能收益。存储引用完整不等于全部证据明文可恢复。反馈作者的生产项目未由本次修改，也未宣称已迁移。

## 2.0.3 — 2026-10-10

Released 2026-10-10 (Asia/Shanghai, UTC+08:00). MALTS continues to provide project planning, task continuity, controlled execution, verification, collaboration and experience workflows through one shared core for Codex, Claude Code, OpenCode and DeepSeek Harness. This patch completes existing-store relocation and fixes Windows managed-file path handling.

## Added and fixed

- **Relocate an existing native project without rebuilding it.** Both explicit native stores created by `init --state-dir` and stores discovered through `.malts/native.json` can move to the default project-local `.malts/state` or an explicitly selected external directory. The original Project, Phase definitions and actual plans, Task revisions, dependencies, history, referenced inputs and business resource root are preserved. An unlocated store requires `--old-state-dir`; `workspace-init` remains initialization, not migration.
- **One authority after cutover.** Native relocation reuses complete backup, quarantined restore, current-epoch resource/effect review, actual SQLite exclusive locks and guarded managed inputs. Native lifecycle facts fence execution and ordinary writes at the old state path before activating the new locator. Interrupted cutover can leave both endpoints closed until continuation; it does not activate two stores or fabricate a legacy adoption.
- **Unified workflow and accurate diagnostics.** `store-relocation-plan` and `store-relocation-apply` select the native or adopted protocol from the original journal. Preflight reports `NATIVE_EXPLICIT`, `NATIVE_LOCATOR` or `ADOPTED`; missing native source selection and damaged adopted bindings receive distinct diagnostics. Existing adopted `legacy-forward-*` commands remain compatible.
- **Windows long managed-file paths.** Copying, hashing, backup verification, restore, blob access and handoff file handles use internal extended-path I/O for valid local files longer than 260 full-path characters. No system registry change is required. Public path identities stay normalized; filesystem component limits, source-reference integrity and link/reparse/hard-link rejection remain in force. Excessively deep database/protocol roots are rejected at new preflight with `RELOCATION_CONTROL_PATH_TOO_LONG`; managed-copy failures provide bounded path-free diagnostics.
- **Continue v2.0.2 preparation under the original identity.** A version-1 plan whose journal remains `PREPARING` can resume after the update using its original operation ID, plan hash and directory. Incomplete backup/restore attempts remain available. Forward recovery also resumes after old-authority retirement, locator replacement or receipt persistence; completed replay returns the original receipt without claiming a new Host qualification.
- **Recovery preserves obligations.** Restore changes epoch, revokes old Grants, invalidates prior acceptance, keeps budgets from being replenished, and pauses active/completed Phases. Actual resource/effect reconciliation and explicit Phase activation are still required. Old state, historical absolute references, operation journals and recovery preimages are not automatically deleted.

## Upgrade, verification and limits

Update selected tools through the shared lifecycle transaction; Schema69 and existing project bindings stay unchanged. Installation does not migrate project state. For relocation, use the verified runtime and follow the [management and relocation guide](https://github.com/SssoGin/MALTS/blob/v2.0.3/docs/MANAGEMENT_AND_RELOCATION.md).

Validation covers owned native long projects, located-native repeated relocation, adopted compatibility, old-path write refusal, interrupted cutover and original-ID replay, drift/UNKNOWN rejection, budget/Grant preservation and real Windows long managed-file backup/restore. Four-tool installation and downloaded package/source correspondence are verified separately before final delivery. These checks do not establish migration of the feedback authors' private projects or every Windows/Python combination. Supported relocation requires readable healthy state, the same Windows user and machine, fixed local volumes, absent targets, nonoverlapping old/target/journal roots and same-volume target/journal. External effects require factual operator review. Network/reparse/cloud-synchronized storage, cross-user/cross-machine recovery, arbitrary Editor/raw-file isolation, general performance gains and native model behavior remain unqualified.

## 中文说明

发布日期为2026-10-10，采用 Asia/Shanghai（UTC+08:00）。MALTS 继续通过 Codex、Claude Code、OpenCode、DeepSeek Harness 四端共享核心提供项目规划、任务接续、受控执行、验证、协作与经验工作流。本补丁补齐已有状态库的正式迁址，并修复 Windows 受管文件路径问题。

### 新增与修复

- **已有原生项目可迁址，无需重建。** 通过 `init --state-dir` 建立的显式原生库，以及通过 `.malts/native.json` 定位的原生库，均可迁入默认项目内 `.malts/state` 或明确选择的外置目录。保留原 Project、Phase 定义及实际计划、Task 修订、依赖、历史、引用输入和业务资源根。无定位文件时提供 `--old-state-dir`；`workspace-init` 仍是初始化，不是迁移。
- **切换后只有一个权威。** 原生迁址复用完整备份、隔离恢复、当前 epoch 的资源与效果审查、真实 SQLite 排他锁及受管输入保护。原生生命周期事实先拒绝旧状态路径的执行和普通写入，再激活新定位文件。中断时两端可能同时拒绝执行，须按原操作接续；不会激活双库，也不伪造旧工作区采用。
- **统一流程与准确诊断。** `store-relocation-plan` 和 `store-relocation-apply` 根据原操作记录选择原生或已采用协议。预检区分 `NATIVE_EXPLICIT`、`NATIVE_LOCATOR`、`ADOPTED`；未明确原生来源与已采用绑定损坏分别报告。原已采用库的 `legacy-forward-*` 命令继续兼容。
- **Windows 长受管文件路径。** 复制、哈希、备份核验、恢复、证据内容访问和交接文件句柄使用内部扩展路径访问合法本地文件，支持完整路径超过260字符的情况，不要求修改系统注册表。对外路径身份保持规范化；文件系统组件长度、来源引用完整性及链接、重解析、硬链接拒绝规则继续生效。数据库或协议根过深时，新预检以 `RELOCATION_CONTROL_PATH_TOO_LONG` 提前拒绝；受管复制失败返回有界且不含私人路径的诊断。
- **2.0.2 准备失败可按原身份续办。** 版本1计划和仍处于 `PREPARING` 的操作记录，可在更新后使用原操作 ID、计划哈希及原目录继续。不完整备份与恢复尝试仍保留。旧权威退役后、定位文件替换后或回执持久化后的中断也可接续；完成后的重复调用返回原回执，不声称重新认证宿主。
- **恢复不免除原有义务。** 恢复改变 epoch，使旧 Grant 和原验收失效，不补足预算，并暂停活动或已完成 Phase。资源与效果须实际协调，Phase 须明确激活。旧状态库、历史绝对引用、操作记录与恢复前像不会自动删除。

### 升级、验证与限制

通过四端共享生命周期事务更新所选工具；Schema69 和已有项目绑定保持不变。安装不搬迁项目状态。迁址须使用已核实运行时，并遵循[工作区管理与状态重定位说明](https://github.com/SssoGin/MALTS/blob/v2.0.3/docs/zh-CN/MANAGEMENT_AND_RELOCATION.md)。

验证覆盖自有原生长项目、带定位文件原生库的重复迁址、已采用兼容、旧路径写入拒绝、中断与原身份重放、漂移及 UNKNOWN 拒绝、预算和授权保护，以及 Windows 长受管路径备份与恢复。四端安装、实际下载包和源码的对应关系在最终交付前另行核验。这些检查不证明反馈作者的私有项目已迁移，也不覆盖全部 Windows/Python 组合。受支持迁址要求健康可读状态、同 Windows 用户和机器、固定本地卷、尚不存在的目标、互不包含的旧库／目标／操作记录根，以及同卷目标与操作记录。外部效果须依据事实审查。网络或重解析路径、云同步存储、跨用户跨机器恢复、任意编辑器或原始文件写入隔离、普遍性能收益及原生模型行为仍未认证。

## 2.0.2 — 2026-10-10

Dates use Asia/Shanghai (UTC+08:00). This maintenance release improves where MALTS project management data is stored and how an already adopted store can move, while retaining the full product workflow and the shared core for Codex, Claude Code, OpenCode and DeepSeek Harness.

### Added and improved

- **Project-local management by default.** `workspace-init` creates an owned `.malts/state` and a verified native locator. Legacy-adoption preflight offers internal capsule/state paths. Explicit external layouts and existing external bindings remain supported; an installation update does not move projects.
- **Ownership and source selection.** Unknown preexisting management directories and conflicting targets are rejected. A hashed source-selection contract excludes management data from legacy inputs without ignoring all hidden files. Real indexed-source conflicts under `.malts` fail explicitly. Staging, definition import, adoption, entry and backup support the internal layout; ordinary business operations cannot access state or authority files.
- **Formal adopted-store relocation.** Read-only preflight binds normalized roots, current state/protocol hashes, file closure and same-user/same-machine identity. Preparation creates a verified backup and quarantined new-epoch restore; status exposes the original journal and a deliberately UNKNOWN recovery-review template. After actual resource/effect reconciliation, `legacy-forward-apply` performs the existing forward protocol using real SQLite exclusive locks and managed-input/namespace guards.
- **One authority and resumable cutover.** Source advancement rejects a stale snapshot. Old authority is superseded before new activation. Original IDs, plans, preimages and incomplete attempts survive interruption; replay verifies binding without pretending to establish a new Host fence. Restore invalidates old Grants/acceptance, keeps budgets from being replenished, and requires explicit Phase activation. Old stores and historical absolute references remain available; relocation does not delete them or rewrite historical evidence.
- **Earlier archive diagnostics.** Staging preview rejects unsupported `archive-only` status/identity before copying. Only verified inactive `DONE`, `CANCELLED` or `FAILED` controls qualify; `SUPERSEDED` and `BLOCKED` are not silently reclassified.
- **Complete bilingual guidance.** README, design, installation, use, update, state, security and handoff guides point to a detailed management/relocation procedure; the local demonstration uses the default internal layout.

### Upgrade and limits

Update selected tools through the normal shared lifecycle transaction. Core Schema69 and current project bindings remain unchanged. Relocation is explicit and supports healthy readable adopted stores on Windows fixed local volumes under the same user/machine, with an absent target and same-volume target/journal. Network/reparse/cloud-synchronized storage, cross-user/cross-machine transfer and arbitrary raw-file/Editor writer isolation are not qualified. External effects require a factual operator review; empty Run records are not proof of quiescence. No reporter project migration, native model qualification, general performance gain or automatic recovery-material cleanup is claimed.

### 中文说明

日期采用 Asia/Shanghai（UTC+08:00）。本维护版本改进 MALTS 项目管理数据的保存位置，以及已采用状态库的正式搬迁方式，沿用产品完整工作过程和 Codex、Claude Code、OpenCode、DeepSeek Harness 四端共享核心。

### 新增与改进

- **默认项目内管理。** `workspace-init` 创建所属 `.malts/state` 和经核验的原生定位文件；旧工作区采用预检给出根内来源封存和状态路径。显式外置布局及已有外置绑定继续受支持，安装更新不搬动项目。
- **所有权与来源选择。** 拒绝未知已有管理目录和目标冲突。参与哈希的来源选择合同排除管理数据，不忽略全部隐藏文件；真正位于 `.malts` 下的索引来源明确报冲突。封存、定义导入、采用、入口与备份支持根内布局；普通业务操作不能访问状态或权威文件。
- **正式已采用库重定位。** 只读预检绑定规范化根目录、当前状态与协议哈希、文件闭包及同机同用户身份。准备生成核验备份和新 epoch 的隔离恢复；状态查询提供原操作记录及有意保留 UNKNOWN 的恢复审查模板。资源与效果经实际协调后，`legacy-forward-apply` 使用真实 SQLite 排他锁、受管输入和目录保护执行既有前向协议。
- **唯一权威与中断接续。** 旧来源产生新工作时拒绝过期快照；旧权威先被取代，再激活新权威。中断保留原 ID、计划、前像和未完成尝试；重复调用核验 binding，不冒充建立新的 Host 隔离。恢复使旧 Grant 和验收失效，不补足预算，Phase 须明确激活。旧库和历史绝对引用继续保留，不随重定位删除或改写历史证据。
- **提前报告封存问题。** 封存预览在复制前拒绝不支持的 `archive-only` 状态或身份。仅已核实、非活动的 `DONE`、`CANCELLED`、`FAILED` 控制符合条件，不静默重分类 `SUPERSEDED` 或 `BLOCKED`。
- **完整中英说明。** README、设计、安装、使用、升级、状态、安全和交接文档衔接详细的管理与重定位流程，本地演示采用默认根内布局。

### 升级与限制

通过常规共享生命周期事务更新所选工具，Core Schema69 和当前项目绑定不变。重定位须显式执行，仅支持同机同用户、Windows 固定本地卷上健康可读的已采用库、尚不存在的目标，以及同卷目标和操作记录目录。网络或重解析路径、云同步存储、跨用户跨机器搬迁、任意原始文件或 Editor 写入隔离均未认证。外部效果须依据事实审查，Run 记录为空不证明静默。不声明反馈方项目已迁移、原生模型已认证、普遍性能收益或恢复资料自动清理。

## 2.0.1 — 2026-10-10

Dates use Asia/Shanghai (UTC+08:00). This maintenance release improves adoption of existing MALTS control workspaces while retaining the product workflow and the shared installation for Codex, Claude Code, OpenCode and DeepSeek Harness.

### Added and improved

- A formal `legacy-adoption-apply` controller with exact-plan preview/apply and active-runtime admission. The Windows governed-control handoff creates both source seals, holds actual write/delete-denying input handles and rechecks reviewed definitions at cutover; it accepts no declarative witness shortcut.
- Read-only `legacy-adoption-preflight` checks support and separate source/capsule/state roots before persistent preparation. External business-resource inclusion is explicitly rejected by the built-in profile instead of being silently treated as covered.
- Precise `workspace` diagnostics distinguish legacy migration, an unbound imported store, a sealed recovery scene and an actual storage failure. Imported state remains ineligible for native entry.
- Both adopted and native entries now report service-verified governance readiness: current Project, actual active-Phase plan/hash, Task definitions/bindings, dependency integrity and blockers. Adoption alone does not activate a Phase or authorize execution.
- Built-in interrupted cutover retains the original ID/plan and owned seals for continuation; an ACTIVE replay is read-only and explicitly does not revalidate the Host. Documentation explains preparation, adoption, readiness, cross-root permissions and recovery separately.

### Upgrade and limits

Update the selected tools through the normal shared lifecycle transaction. Core Schema69 and existing workspace bindings remain unchanged; installation does not adopt projects or upgrade arbitrary databases automatically. Preserve backups and incomplete migration plans. The built-in handoff is Windows/local/control-input scoped: it is not a sandbox for arbitrary Editors, external jobs or separate business roots. Wider handoff needs a separately qualified Host. Cross-user DPAPI plaintext recovery remains unqualified. No general performance or model-quality improvement is claimed.

### 中文说明

日期采用 Asia/Shanghai（UTC+08:00）。本维护版本改进已有 MALTS 控制工作区的采用流程，沿用产品整体工作过程，以及 Codex、Claude Code、OpenCode、DeepSeek Harness 四端共享安装。

### 新增与改进

- 增加正式 `legacy-adoption-apply` 控制器，绑定准确计划进行预览、应用，并核准当前运行时。Windows 受管控制交接创建两份来源封印，实际持有禁止改写、删除输入的文件句柄，在切换时重核审阅定义，不接受声明式 witness 捷径。
- 增加只读 `legacy-adoption-preflight`，在持久准备前检查支持范围及 source、capsule、state 互不包含。内置模式明确拒绝纳入外部业务资源，不静默扩大已覆盖范围。
- `workspace` 区分旧工作区待迁移、未绑定导入库、封印恢复现场和真实存储故障；导入库仍不能走原生入口。
- 已采用与原生入口均提供服务核验的治理就绪状态，包括当前 Project、活动 Phase 实际计划及哈希、Task 定义和绑定、依赖完整性及阻塞原因。采用本身不激活 Phase，也不授权执行。
- 内置切换中断后保留原 ID、计划和所属封印供接续；ACTIVE 重复查询只读，并明确未重新核验 Host。文档分别说明准备、采用、就绪、跨根权限与恢复。

### 升级与限制

通过常规共享生命周期事务更新所选工具。Core Schema69 和现有工作区绑定不变；安装不自动采用项目，也不自动升级任意数据库。保留备份及未完成迁移计划。内置交接仅支持 Windows 本地控制输入，不隔离任意 Editor、外部任务或独立业务根；更大范围需单独合格的 Host。跨用户 DPAPI 明文恢复仍未认证。不声明普遍性能或模型质量收益。

## 2.0.0 — latest revision: 2026-10-09

First release: **2026-10-08**. Latest same-version revision: **2026-10-09**. Dates use Asia/Shanghai (UTC+08:00).

MALTS connects goal clarification, project planning, execution, verification, recovery, handoff and experience management for AI Agent work. Single Agent is the default; approved multi-Agent work uses explicit responsibilities with one owner for integration and delivery.

### What changed

- **Current project progress is more precise.** Project, stage and task services maintain goals, plans, dependencies and acceptance together. Reports and handoffs are reading views instead of competing state records.
- **Interruption and recovery are more explicit.** Preparation, execution intent and observed effects are separate. Unknown outcomes retain their identity for reconciliation; restoration does not replay effects or replenish consumed budgets.
- **Completion and reuse receive current checks.** Acceptance checks requirements, outputs, dependencies and evidence. Artifacts, handoffs and experience retain provenance and current applicability; superseded or withdrawn material cannot silently resume reuse.
- **Collaboration and learning share the same project process.** Roles/resources/budgets support controlled delegation. Experience is proposed, tried in later tasks and retained or withdrawn according to observed outcomes.
- **Tool coverage and guidance have been extended.** DeepSeek Harness joins Codex, Claude Code and OpenCode adapters. English/Chinese documentation now describes the complete MALTS system with these improvements integrated into the relevant workflows.
- **Unused installation generations can be retired explicitly.** Reviewed plans select exact inactive `retiring` generations, verify current-entry references and preserved active bytes, recycle through an independently approved helper, and remove registry records only after verified recovery evidence. Pending retirement is journaled; reconciliation never repeats an unknown effect. This optional capability is qualified for Windows and does not change the 2.0.0 version or automatically delete update history.

- **One shared installation can serve all four Hosts.** Install/Update now accept DeepSeekHarness and AllIncluded selects all four. Four Hosts share one active runtime and registration while keeping accounts, sessions and project data separate. Normal updates still reject silent changes to registered Host selection.

### Upgrading

Use the reviewed repository and installation/update plans. Installation enables the chosen tools and does not automatically adopt existing projects. Existing projects need their explicit adoption/compatibility review; recovery stays in the current system. Technical store format is Schema69. Verify actual tool discovery/loading after updating. The ZIP is optional for offline use.

### Support and limitations

Evidence covers recorded representative versions/profiles and operations. DeepSeek Harness Desktop evidence uses Windows0.2.0-rc.2; GUI model cancellation is not certified. Experience trials include neutral outcomes. No universal success, speedup, actual money/human savings, arbitrary external-writer control or cross-user protected restoration guarantee is made. See the system, design and tool guides for applicable boundaries.

### 中文说明

首次发布日期：**2026-10-08**；最新同版本修订日期：**2026-10-09**。日期按北京时间（Asia/Shanghai，UTC+08:00）表示。首次发布与后续修订使用同一产品版本2.0.0。

MALTS将目标澄清、项目规划、执行、验证、恢复、交接与经验积累连接为完整工作过程，默认单Agent；有价值且已授权的分工由主Agent整合并负责交付。

2.0.0改进当前进度管理、中断后的操作核实、完成判定、成果复用、交接与经验试用，并新增DeepSeek Harness适配。现行中英文文档以MALTS整体功能组织，把新增改进放入对应章节。

同版本维护补充显式旧代际退役：选择不再使用的 `retiring` 代际，核对当前引用和活动安装字节，通过独立核准的回收脚本取得有效恢复证据后移除注册记录。中断后按退役记录对账，不重复结果未知的清理。该功能当前限于 Windows；普通更新仍保留历史，不自动清空回收站或改为永久删除，版本保持 2.0.0。

安装／更新入口现已统一四端，`DeepSeekHarness` 可单独选择，`AllIncluded` 包含四端。四端共用一份活动运行代际及注册，个人内容与项目状态保留；普通更新不静默改变注册工具集合。

升级使用已审阅仓库及准确安装/更新计划；安装不会自动迁移项目，旧项目采用需要明确审阅，恢复不重复未知效果或补充已消费预算。技术状态格式为Schema69；更新后核实工具实际发现和加载。离线ZIP为可选来源。

原生验证限于所用版本和条件，DeepSeek Harness Desktop为Windows0.2.0-rc.2，GUI模型取消未认证。经验试用保留中性结果，不能推导普遍成功率、提速或实际费用/人工节省；外部工具控制和跨用户恢复有明确限制。

## 1.5.0

### Public documentation and release notes

- Reorganize the README around a concise product introduction, documentation guide, problem statement, and a single catalog of the seven MALTS workflows.
- Rewrite the README workflow catalog as a reader-oriented scenario path: each workflow now states what it is for, when to use it, and the result it provides, with explicit multi-Agent wording for the delegation path.
- Add direct links from the README to system overview, getting started, usage, lifecycle, core design, installation, and update guidance in both English and Simplified Chinese.
- Publish expanded bilingual release notes that describe the 1.5.0 workspace, recovery, delegation, compatibility, and verification changes.

- Add a no-write Growth Routing Gate after verification and before final delivery. It keeps trivial no-signal work silent, makes applicable Growth results user-visible, recommends rather than auto-runs deeper retrospectives, and preserves separate L2/L3 authorization.
- Make Growth capability metadata permission-correct: L1 requires only read access, while project maintenance and system promotion remain conditional write routes.
- Add explicit GRT-01 through GRT-16 behavior coverage for silent/no-signal work, final-reply visibility, L2/L3 authorization, declined retrospective handling, plan-gate precedence, uninitialized workspaces, candidate-only evidence, and three-tool routing equivalence.
- Retain previous immutable generations during ordinary updates so explicit rollback remains possible; only an explicit uninstall may delete retained generations.
- Add explicit `finalize` for the reviewed reissue of an unpublished stable version: it can replace only its retiring target and removes only reviewed same-major/minor retiring generations, with exact snapshots, fencing by plan hash, failure-bundle recovery, and no cross-series cleanup.
- Fail release construction when `user_payload.lock.json` no longer binds the current repository identity; the required refresh order is repository identity first, then payload lock.

### CURRENT contracts, workspace concurrency, and fast entry

- Adopt one user-facing CURRENT workspace/Result contract with a zero-coordination `single_phase` default and an explicit `resource_admission` profile for multiple resource-governed `OPEN` Phases while keeping scalar `active_phase_id` as the primary Phase index. Supported legacy layouts remain internal compatibility inputs instead of a user-visible version chain.
- Add typed resource locators, parent/child and alias conflict detection, capability sharing/serialization/queue/isolation policies, leases, fencing, stale-executor rejection, domain quarantine, and explicit `UNKNOWN` reconcile.
- Serialize workspace and coordination authority through one lock with post-lock exact-preimage comparison and recoverable journals.
- Add bounded read-only `workspace-entry`, true no-op maintenance, event-specific Plan Recheck, and on-demand non-authoritative report/handoff rebuilds that discard stale projection prose and become byte-preserving no-ops when current.
- Add one-hop, dry-run-first `reorganize-workspace` and `reorganize-result-contract` paths with exact preimages, recoverable journals, no downgrade chain, no silent reorganization, and no implicit lifecycle entities.
- Add localized user-status rendering and metadata-selected Core-generated lifecycle recovery prose without translating explicit user text, cost-aware Agent model/effort routing, generic concurrency/crash/compatibility/entry-efficiency tests, and one generated lifecycle source for EN/CH plus Codex/Claude Code/OpenCode synchronization.
- Keep compatibility-only lifecycle entrypoints callable for exact recovery evidence while excluding them from help and unknown-command error surfaces.

### Compatibility and safety

- Existing supported workspace and Result layouts remain readable. Reorganization is explicit, one-hop, dry-run-first, exact-hash-bound, journaled, and never creates a Session, Agent, Artifact, or unrelated Workspace.
- The default `single_phase` profile keeps the ordinary single-Agent path coordination-free. Multiple OPEN Phases and Admission state exist only under the explicit `resource_admission` profile.
- Root-control capacity is 1,500 lines as a maintenance warning threshold, while fresh controls remain compact and ordinary entry reads only the bounded current set instead of historical controls.
- Reports and handoffs are on-demand derived views rather than competing mutation authorities. Safety-critical drift still fails closed; stale derived views and unrelated history do not freeze independent work.

### 中文摘要

MALTS 1.5.0 将工作区日常进入、并行资源治理、恢复安全和多 Agent 成本控制整合为同一套 CURRENT 规范，同时避免把每次产品迭代变成用户可见的版本迁移链。

- 默认 `single_phase` 保持零协调负担；显式 `resource_admission` 支持多个资源受治理的 OPEN Phase。
- 新增通用资源定位、父子路径与物理别名冲突、共享能力排队、lease、fencing、陈旧执行者拒绝，以及外部副作用 `UNKNOWN` 的局部隔离与显式 reconcile。
- Workspace 与 coordination authority 统一经过锁后精确 preimage 校验和可恢复 journal，避免多窗口陈旧计划覆盖。
- `workspace-entry` 为普通任务提供有界、只读、零写入 Fast Path；干净维护、重复进入和重复 Plan Recheck 不再产生时间戳或 hash 抖动。
- 旧布局通过一次显式 `reorganize-workspace` / `reorganize-result-contract` 直接整理到 CURRENT；不会静默改写，也不会自动创建 Session、Agent、Artifact 或额外 Workspace。
- 根控制长期软容量为 1,500 行，但新建控制保持紧凑；Phase、Session、Result、Admission 和历史分别归各自唯一权威，report/handoff 仅按需生成。
- 中文用户状态回复采用“中文含义（STABLE_CODE）”，英文用户获得英文状态；多 Agent 路由按任务复杂度、风险和额度推荐模型，关键独立审计可使用旗舰模型，机械执行不再无脑继承主控模型。
- 新增显式 `finalize`，用于重发未公开稳定版本：仅可替换其 retiring target，并清理经审阅的同 major/minor retiring generation；完整 snapshot、plan hash 围栏与 failure bundle recovery 均为必需，禁止跨系列清理。

## 1.3.1

MALTS 1.3.1 fixes the v3-to-v4 workspace migration for workspaces with historical closed Sessions.

### Migration fix

- `migrate-workspace-v3-to-v4` archives closed historical Session registry rows in the migration plan instead of failing v4 schema validation on missing lease fields.
- No lease, owner, or authorization data is fabricated for historical Sessions; their control files remain byte-identical.
- ACTIVE Session rows still block migration (`WS_MIGRATION_NOT_QUIESCENT`).
- Added regression `M17` covering historical v3 Sessions, archive content, byte preservation, and post-migration validate/recover.

## 1.3.1（中文摘要）

MALTS 1.3.1 修复含历史已关闭 Session 的工作区 v3→v4 迁移。

- `migrate-workspace-v3-to-v4` 把已关闭的历史 Session registry 行归档进迁移计划，不再因缺少 lease 字段而 v4 schema 校验失败。
- 不为历史 Session 伪造任何 lease、owner 或授权数据；其 control 文件保持字节不变。
- ACTIVE Session 行仍然阻断迁移（`WS_MIGRATION_NOT_QUIESCENT`）。
- 新增回归 `M17`，覆盖历史 v3 Session、归档内容、字节保留与迁移后 validate/recover。

## 1.3.0

MALTS 1.3.0 upgrades the workspace schema to v4 and the Result Contract to v2, adds outcome-oriented Phase and typed Attempt semantics, enforces the authorized-rounds STOP gate, and lowers S0/S1 daily governance cost while keeping legacy workspaces readable.

### Schema and contract

- Workspace schema v4 and Result Contract v2: each governed Task owns one typed lineage authority; Phases, Sessions, reports, and handoffs keep only bindings and projections.
- Outcome-oriented Phase: invocation count, retry count, provider choice, or conversation turns no longer become automatic Phase boundaries; one failed Attempt terminates only that Attempt.
- `max_authorized_rounds` is now an independent runtime STOP gate and a release blocker.
- Append-only typed event ledger; corrections append events and projections are rebuildable.

### Migration, transactions, and side effects

- Explicit cold migration only: `migrate-workspace-v3-to-v4` and `migrate-result-contract-v1-to-v2` are dry-run first, exact-hash bound, and require a quiescent workspace; v1/v2/v3 workspaces remain readable.
- Recoverable multi-surface transactions with lock, journal, preimages, and explicit recovery; no instantaneous multi-file atomicity claim.
- External side effects use typed observations and idempotency keys; unknown dispatch state fails closed.

### Governance cost and delivery

- Read-only `scoped-readiness` Fast Path for S0/S1/S2 routing; UNKNOWN durable delta, active Session, enrolled Artifact, or drift exits the Fast Path.
- Explicit `refresh-project-instructions` rewrites only MALTS-managed blocks and preserves user-owned bytes, BOM, and line endings.
- EN/CH documentation, templates, checklists, and Codex/Claude Code/OpenCode adapters are synchronized from one machine-checkable invariant source.

## 1.3.0（中文摘要）

MALTS 1.3.0 将 workspace schema 升级到 v4、Result Contract 升级到 v2，建立成果导向 Phase 与 typed Attempt 语义，落实授权轮次 STOP 门，并降低 S0/S1 日常治理成本，同时保持旧工作区可读。

- workspace schema v4 与 Result Contract v2：每个受治理 Task 拥有唯一 typed lineage 权威；Phase、Session、report 与 handoff 只保留绑定与投影。
- 成果导向 Phase：调用次数、重试次数、provider 选择或对话轮次不再自动成为 Phase 边界；一次 Attempt 失败只终止该 Attempt。
- `max_authorized_rounds` 现在是独立的运行时 STOP 门，并作为发布阻断条件。
- 仅支持显式冷迁移：`migrate-workspace-v3-to-v4` 与 `migrate-result-contract-v1-to-v2` 均为 dry-run 先行、精确哈希绑定并要求工作区静止；v1/v2/v3 工作区保持可读。
- 带锁、journal、preimage 与显式 recovery 的可恢复多面事务；不宣称瞬时多文件原子可见。
- 只读 `scoped-readiness` Fast Path 提供 S0/S1/S2 路由；UNKNOWN 持久增量、active Session、已 enrollment Artifact 或漂移都会退出 Fast Path。
- 显式 `refresh-project-instructions` 只重写 MALTS 管理的 block，保留用户自有字节、BOM 与换行。
- EN/CH 文档、模板、checklist 与 Codex/Claude Code/OpenCode 适配器由单一机器可检查的 invariant 源同步。

## 1.2.3

MALTS 1.2.3 fixes the release test fixture copying that exceeded the Windows path limit, without changing any runtime, lifecycle, or public-surface behavior.

### Release test deep-path fix

- `SOURCE_COPY_IGNORE` in the release test suite now excludes the private `.release-control/archive` historical tree, matching the production clean-source classification that never includes it.
- Five release tests that previously failed with `WinError 206` on Windows deep paths now pass; the full nine-suite run is green.
- The repository-only CI test now classifies the isolated clean-source fixture, and the fixture filter assertion covers both `candidates` and `archive`.

### Delivery

- No runtime code, schema, Artifact, dependency, payload, VCS, update-check, or remote-publication behavior changed in this release.

## 1.2.3（中文摘要）

MALTS 1.2.3 修复 release 测试 fixture 复制超出 Windows 路径长度限制的问题，不改变任何运行时、生命周期或公开面行为。

- release 测试套件的 `SOURCE_COPY_IGNORE` 现在排除私有的 `.release-control/archive` 历史树，与生产 clean-source 分类保持一致。
- 原先因 Windows 深路径触发 `WinError 206` 的五个 release 测试现已通过，九个套件全绿。
- repository-only CI 测试改为对隔离的 clean-source fixture 分类，fixture filter 断言同时覆盖 `candidates` 与 `archive`。

## 1.2.2

MALTS 1.2.2 hardens ordinary discovery against authority-path assumptions while preserving the v1.2.1 lifecycle and workspace safety contracts.

### Discovery authority paths

- Adds deterministic `authority_paths` to a successful `discover` result, including the tool-local boot, installation registry, exact `registry/active_generation.json` pointer, active generation root, and active `VERSION` path.
- Makes the pointer locator explicit so callers do not probe or infer a sibling `<lifecycle-root>/active_generation.json` path.
- Adds regression coverage proving a wrong sibling pointer file is ignored and ordinary discovery remains read-only.

### Documentation and adapters

- Synchronizes the canonical long-project workspace Skill, its native bridge, Codex/Claude Code/OpenCode adapter guidance, and EN/zh-CN lifecycle documentation with the explicit pointer contract.

## 1.2.2（中文摘要）

MALTS 1.2.2 在保留 v1.2.1 生命周期与工作区安全合同的前提下，修复普通 discovery 对权威路径的假设风险。

- 成功的 `discover` 结果新增 deterministic `authority_paths`，明确 tool-local boot、installation registry、精确的 `registry/active_generation.json` pointer、active generation root 与 active `VERSION` 路径。
- 明确禁止探测或推导旁路的 `<lifecycle-root>/active_generation.json`，并增加错误候选路径回归测试，证明普通 discovery 仍为只读。
- 同步 canonical long-project workspace Skill、native bridge、Codex/Claude Code/OpenCode 适配器和中英文生命周期文档。

## 1.2.1

MALTS 1.2.1 hardens deterministic cross-control consistency, recovery authority, and interrupted workspace-control writes while preserving the v1.2.0 Phase and opt-in Artifact lifecycle defaults.

### Deterministic workspace consistency

- Fresh long-project workspaces use exact schema v3. Exact schema v1/v2 inputs remain readable compatibility contracts and are never silently rewritten by validation, recovery, maintenance, installation update, or active-generation switching.
- Binds the active Phase's full bytes plus normalized Boundary, recorded Boundary Review, and recovery hashes into the required current report, optional existing handoff, and typed runtime projection.
- Separates structural, binding, deterministic-consistency, and advisory-semantic findings so a successful command or semantic recommendation cannot hide stale or conflicting authority.

### Explicit migration and recovery

- Adds dry-run-first `migrate-consistency-records`, `record-phase-boundary-review`, and `reconcile-consistency-records` commands with exact expected hashes, explicit authority, and unique operation IDs.
- Makes recovery authority deterministic: active Session checkpoint, otherwise active Phase recovery, otherwise an explicitly bound terminal Phase, otherwise Project recovery. It never guesses from the newest historical Session.
- Keeps review execution, persisted review outcome, decision, and later mutation authorization as separate states.

### Transaction and Windows fixes

- Adds a persisted workspace transaction domain with original-byte rollback, exact-hash retry/recovery, retained interrupted evidence, and `WS_TRANSACTION_*` errors isolated from Artifact transactions.
- Fixes deep Windows workspace paths by using short exclusive same-directory staging names and extended-length-safe reads; recovery accepts only contained, cardinality-checked legacy or short staged files.
- Prevents public Python CLI entrypoints from writing `__pycache__` or `.pyc` files into an immutable installed generation, even when invoked with plain `python` instead of `python -B`.
- Fails closed on missing/stale current projections, full-control or normalized-section drift, unresolved review state, typed recovery-source drift, incomplete workspace transactions, ambiguous non-empty duplicate markers, and unknown schema versions.

### Synchronization and compatibility

- Synchronizes EN/zh-CN Skills, templates, checklists, public documentation, and Codex/Claude Code/OpenCode projections, including marker uniqueness and command/field parity checks.
- Keeps Artifact lifecycle `NOT_ENROLLED` by default, preserves separate `ART_TRANSACTION_*` paths and codes, never creates Sessions implicitly, and adds no automatic update check, payload scan/mutation, VCS action, or remote publication.

## 1.2.0

MALTS 1.2.0 hardens workspace initialization, Phase boundaries, command-line behavior, and cross-window recovery, and adds an opt-in Artifact lifecycle with transactional mutation.

### Workspace and Phase lifecycle

- Fixes the long-project initialization/documentation mismatch: initialization is ready only with a registered active initial Phase, while Sessions remain explicit bounded work units and are never created per turn or ordinary write.
- Adds Phase Boundary Contract and read-only boundary review, legacy Phase-control migration, `PAUSED`/resume behavior, hash-bound transition planning/apply, bidirectional carry-over provenance, and terminal `SUPERSEDED` closure.
- Fails closed on active-session conflicts, stale plan/control hashes, incomplete carry-over disposition, split active ownership, invalid transitions, and context-recovery plan drift.

### Artifact lifecycle

- Adds optional Project enrollment/index pointers plus owner-local Phase/Session registries and conditional Shared/Archive indexes. Existing schema-v1 workspaces remain readable and default to `NOT_ENROLLED`.
- Adds read-only audit and enrollment preview plus dry-run/apply register, promote, supersede, and reconcile commands under `long_workspace.py artifact`.
- Adds workspace-scoped locking, persisted hash-bound journals, full-state preconditions, staged atomic replacement, exact rollback, idempotent retry, stale-state reporting, and enrolled close gates.
- Never creates a Session implicitly, moves/deletes Artifact payloads, invokes VCS, silently adopts legacy folders, recursively scans undeclared trees, or recreates a missing declared index.

### Feedback and bug fixes

- Resolves documentation/implementation drift (`DOC-001`), tool-local boot discovery ambiguity (`BOOT-001`), and CLI error/exit consistency gaps (`CLI-001`) with positive and negative regression coverage.
- Preserves tool-local `MALTS_BOOT.md` plus registry/pointer/identity/`VERSION` cross-checks as the complete ordinary-startup authority; machine-global `GLOBAL_BOOT.md` remains retired.

### Synchronization and compatibility

- Synchronizes the canonical Skill/capability, EN/zh-CN templates, checklists, user documentation, and Codex/Claude Code/OpenCode projections.
- Registers the Artifact suite in the standard workspace/full regression gate and classifies all new user versus maintainer files in the default-deny release policy.
- Keeps update checks user-requested, all state-changing workspace commands dry-run by default, and remote publication outside local qualification.

## 1.1.1

MALTS 1.1.1 removes the machine-global discovery boot from the product contract
so fresh installations and upgraded machines behave identically, and includes
focused stability and maintainability fixes.

### Unified discovery contract

- Removes the machine-global `GLOBAL_BOOT.md` surface from ordinary startup,
  doctor, install, update, repair, and uninstall behavior. Tool-adjacent
  `MALTS_BOOT.md` cross-checked against the lifecycle registry,
  `active_generation.json`, and active `VERSION` is the complete discovery
  authority.
- A missing machine-global boot no longer degrades the doctor report; a
  pre-existing local file beside the lifecycle root is left untouched and is
  never a transaction target.
- Keeps an explicit optional `--global-boot` cross-check for maintainers who
  intentionally configure one; it is never created, refreshed, or required by
  MALTS itself.

### Stability fixes

- Detects and blocks control-state drift when runtime metadata still marks a
  Phase active but its canonical Phase document is already terminal.
- Corrects capacity metrics so closed or empty decision placeholders are not
  counted as open decisions and task/decision table statuses are scoped to
  canonical sections.
- Corrects managed-block residue inspection so user-owned content outside the
  managed block does not create a false drift result.
- Adds deterministic offline Markdown link validation for local targets,
  missing files, and root escapes.

## 1.1.0

MALTS 1.1.0 adds safer runtime lifecycle handling, Plan Recheck, governed peer-task routing, stronger startup discovery, and clearer install and update behavior.

### Semantic generations and migration

- Uses stable IDs such as `malts-v1.1.0` and preview IDs such as `malts-v1.1.0-preview.1` from one shared lifecycle identity function.
- Treats an identical installed stable generation as an explicit no-op, rejects same-version content conflicts and unbound same-name directories before writes, and migrates recognized legacy generation IDs transactionally.
- Requires zero authoritative references to the old generation before cleanup and preserves rollback/recovery across process loss.

### Isolated preview verification

- Adds explicit absolute preview-root planning with overlap, reparse-point, and unsafe-root rejection.
- Keeps preview lifecycle, registry, boot, and Codex/Claude Code/OpenCode config, home, cache, and temp roots inside the preview boundary.
- Records preview verification honestly: a preview not verified with real tool integration is marked as such and cannot be treated as fully qualified.

### Doctor, repair trust, and diagnostics

- Adds a closed read-only doctor report with exact mismatch locators, severity, trust classification, and suggested commands.
- Separates diagnosis from repair: derived drift may be scoped from a locally consistent active generation, while an executable repair remains a separately reviewed, hash-bound transaction using an exact trusted source.
- Preserves nested residue and diagnostic failures instead of overwriting them with an unconditional top-level success.

### Bounded audit records

- Keeps one current binding receipt, the newest 20 successful-operation receipts, the newest 10 complete failure/recovery plan-and-journal bundles, and the newest 12 monthly summaries.
- Never prunes incomplete recoverable transactions; unknown names, hash drift, forbidden payload copies, or cleanup failures are preserved and block a stable/zero-residue result.
- Adds idempotent audit write/prune recovery and a final uninstall receipt without retaining a current binding.
- Migrates only the exact closed pre-retention v1 audit contract into a raw-byte-preserving archive; missing/extra fields, drift, reparse points, and unmatched historic content remain blocking.
- Corrects standard legacy-audit receipt compaction to use its already bound release identity, preserves post-`COMMIT` snapshot rollback, and restores a current binding when rollback returns to a stable active registry.

### Wrappers and documentation

- Exposes preview, doctor, repair-review, and preview-qualification options through the PowerShell wrappers.
- Synchronizes English and Simplified Chinese lifecycle guidance plus Codex, Claude Code, and OpenCode isolated-discovery rules.

### Plan, delegation, and discovery coherence

- Adds read-only event-triggered `plan-recheck` gates with Phase-owned plan path, revision, raw-byte SHA-256, Session inheritance, root indexing, canonical triggers/results, and fail-closed launch-review invalidation.
- Adds `peer-task` to runtime route evidence and governs Codex same-directory task windows inside the existing multi-agent Skill, including hard model/effort binding, no silent fallback, rework reuse, acceptance, and archival evidence.
- Makes tool-adjacent `MALTS_BOOT.md` the ordinary startup authority, keeps `GLOBAL_BOOT.md` as a separate machine-global/recovery schema, and adds a read-only discovery command that cross-checks registry, active pointer, active `VERSION`, and split-brain conditions.

## 1.0.0

MALTS 1.0 is the first stable contract, lifecycle, long-workspace, and closed-package release.

### User experience

- Restored a complete English and Simplified Chinese project entry, installation guide, update guide, lifecycle guide, release-artifact guide, security guidance, and version history.
- Added a distinct `malts-long-project-workspace-init` experience: a new long-project workspace now requires an initial Phase ID and goal and creates the root controls plus first active Phase together.
- Kept Sessions explicit so normal conversations do not create permanent Session state automatically.
- Added clear selection guidance for `malts-project-init`, long-project initialization, Grill-Me Preflight, multi-agent scheduling, handoff, retrospective growth, and lightweight single-agent growth.

### Install, update, and recovery

- Established the verified public repository as the primary review-first installation and update source; the lifecycle scripts never pull Git, discover updates in the background, or download a Release archive automatically.
- Added `MALTS_RELEASE.json` as repository-only identity metadata that binds the exact public user tree while remaining outside installed generations.
- Added `Install-MALTS.review.cmd`, `Install-MALTS.ps1`, `Update-MALTS.review.cmd`, and `Update-MALTS.ps1` flows that create a persisted plan before any installation or update.
- Required the exact reviewed `plan_hash` for execution; a missing, stale, changed, or mismatched plan fails before applying changes.
- Added explicit or intentionally selected standard roots for Codex, Claude Code, OpenCode, or any one-to-three-tool selection.
- Added immutable generations, transactional active-pointer switching, rollback/recovery, inspection, and residue scanning.
- Added U0-U4 user-modification and ownership classification so modified, external, plugin-owned, and ambiguous files are not silently deleted.
- Added direct migration handling for known public layouts from `v0.1.0` through `v0.1.9`.
- Added pre-execution Windows path-bound validation for transaction staging, immutable generations, tool projections, and atomic writes; overlong custom roots now fail during planning with `TX_PATH_TOO_LONG` and no lifecycle state.
- Removed obsolete installed `.malts` runtime duplication from the v1 layout.
- Confirmed that ordinary MALTS use performs no automatic update discovery, network polling, scheduled check, or provider call.

### Long tasks and Agent routing

- Added canonical project, Phase, Session, task-contract, work-report, sub-agent-report, and handoff controls.
- Added deterministic Result contracts with bounded retries, budgets, scopes, recovery checkpoints, and terminal outcomes.
- Added dynamic `0` / `1` / `N` sub-agent routing based on real responsibility lanes, conflict-free locators, runtime capacity, and independent-verification value.
- Separated responsibility names from model difficulty; model and effort evidence records requested, recommended, configured, and effective observations independently.
- Kept the main Agent responsible for launch review, authorization, reconciliation, verification, and final delivery.
- Required explicit user confirmation of the complete launch review before real sub-agent dispatch.

### Skills and capabilities

- Added a governed Capability Catalog, advisory resolver, dependency/collision checks, and external capability sidecars without claiming ownership of third-party Skills.
- Added canonical root Skill packages and lightweight `malts-*` discovery bridges for Codex, Claude Code, and OpenCode.
- Added user-facing Skill picker metadata for clearer discovery.
- Added controlled native Skill projection that preserves canonical Skill bodies and validates source bindings.
- Kept third-party Skill installation, update, projection, and removal outside automatic MALTS behavior.

### Growth and memory

- Added deterministic project-local growth candidate recording, retrieval, validation, challenge, suspension, revision, deprecation, and removal states.
- Separated lightweight observation from durable project recording and separately authorized system-level promotion.
- Required future-use evidence before a candidate is treated as validated reusable guidance.
- Added quality, delivery, and memory-write checklists in English and Simplified Chinese.

### Release integrity and payload purity

- Added a closed ReleaseManifest that binds release notes, installed user payload, repository-only metadata, generation identity, artifact identity, and logical package identity.
- Added deterministic single-ZIP archive construction, safe extraction, and exact-source bootstrap verification for explicit offline delivery.
- Defined one optional uploaded Release asset: `MALTS-<version>.zip`; package notes and inventories remain inside that ZIP, while the GitHub Release body carries its public note.
- Separated the installed user payload from repository-only `.gitattributes`, `.github/workflows/ci.yml`, `.gitignore`, and `MALTS_RELEASE.json` while binding both surfaces in the release manifest.
- Added one self-contained public-repository integrity workflow that validates the checked-out source without entering an installed generation or optional archive; local qualification remains required for releases.
- Excluded release construction controls, local project controls, handoffs, evidence, test suites, test data, CI support material, caches, temporary files, Git internals, and private machine state from installed generations.
- Added default-deny path classification, dependency closure, byte provenance, privacy scanning, and machine-specific path rejection for the public user surface.

### Documentation and language

- Established English technical documents and equivalent Simplified Chinese user guides.
- Kept one canonical mutable project file per role by default; narrative content may use the user or project language.
- Made full translated runtime mirrors explicit rather than automatic to avoid drift and duplicate state.
- Added comprehensive system overview, core design, usage, handoff, security, lifecycle, capability, installation, update, and release-artifact documentation.

## 0.1.9

- Added shared response-quality guidance to Codex, Claude Code, and OpenCode adapter instruction examples.
- Documented response-quality guardrails in adapter guides and Simplified Chinese mirrors.
- Refreshed version metadata and semantic examples.

## 0.1.8

- Added active `VERSION` validation for project control metadata.
- Added managed instruction synchronization checks for installed Agent tool instruction files.
- Synchronized adapter rules for active version metadata and bilingual documentation parity.
- Updated initialization guidance to avoid copying stale versions from old project artifacts.

## 0.1.7

- Added lightweight native Skill discovery bridges for Codex, Claude Code, and OpenCode while keeping one shared canonical Skill source.
- Added managed-block merging for Agent instruction files with idempotent recognized migration and explicit skip/replace behavior.
- Moved tool-file conflict detection before instruction writes to prevent partial installation.
- Preserved user-modified tool configuration during safe merge operations.
- Added hash-based ownership records for stale managed-file cleanup.
- Separated target tool roots from the shared runtime root and rejected nested layouts.
- Prevented no-update runs from reinstalling unless explicitly requested.

## 0.1.6

- Enforced one canonical project control, report, and handoff file by default.
- Stopped automatically creating translated control mirrors during long-task startup.
- Added guards against legacy rules that recreated duplicate translated runtime state.
- Updated version metadata and release verification examples.

## 0.1.5

- Established `PROJECT_CONTROL.md`, `WORK_TASK_REPORT.md`, and `PROJECT_HANDOFF.md` as the default canonical runtime artifacts.
- Made translated project-control mirrors optional and explicit.
- Allowed narrative content to use the user's or project's primary language while preserving stable fields.
- Updated initialization, long-task scheduling, handoff, templates, checklists, and adapter guidance for the canonical-file policy.

## 0.1.4

- Introduced one shared MALTS runtime root with thin tool adapters.
- Stopped creating full runtime copies inside each tool directory by default.
- Added explicit shared-root installation and update control.
- Added Windows UTF-8 execution guidance to installed instruction templates.
- Rejected duplicate tool-local runtime and Skill copies.

## 0.1.3

- Added review-first update support with explicit pull/install modes for the then-current repository-based layout.
- Added isolated installation validation and installed-layout checks.
- Strengthened public package scanning for machine-specific paths and high-confidence secret values.
- Expanded Codex adapter scaffolding and Simplified Chinese documentation.

## 0.1.2

- Added UTF-8 BOM to Simplified Chinese documentation.
- Aligned the Codex adapter guide with Claude Code and OpenCode structure.
- Fixed Simplified Chinese documentation drift.
- Standardized sub-agent terminology.
- Replaced hard-coded template versions with placeholders.
- Expanded long-task, model-policy, and safety guidance in Agent templates.

## 0.1.1

- Added release hygiene checks and broader bilingual structure validation.
- Improved Claude Code smoke-workflow wording.
- Expanded hidden adapter scaffold coverage.
- Synchronized version, README, changelog, and verification examples.
- Confirmed that public releases excluded user-specific generated state.

## 0.1.0

- Initial public release.
- Added English runtime Skills, templates, and checklists.
- Added optional Codex, Claude Code, and OpenCode adapter structures.
- Added public-safe Agent instruction templates.
- Added an option to install adapter support without replacing existing Agent instruction files.
- Added project handoff rules, MIT license, installation documentation, and optional bilingual documentation.
