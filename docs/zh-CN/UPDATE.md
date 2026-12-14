# 更新 MALTS

更新选择核验来源，通过审阅事务改变所选安装，按计划保全项目工作和用户配置，不自动选择新目标或迁移项目。当前版本：**2.5.0**。

## 更新前

分别核已安装身份、所选来源、工作区绑定、用户修改、相关写者和未决效果，保留恢复材料。常规手动更新器不会执行 Git 拉取、不自动下载 ZIP、不调用 Provider，也不隐式迁移项目。当前版本保持 **2.5.0**。

比较活动来源类型/哈希、拟用仓库/包身份及实际工具根，判断是常规版本更新还是同版本内容归并。事务快照和项目备份具有不同恢复用途，均保留所需材料。

改变共享安装前核相关写者和未结效果，不能以 PAUSED 或缺回应证明进程停止。仅文档更新可复用未变代码行为结果，但新载荷身份、说明与安装对应关系须当前核验。

<a id="team-update"></a>
## 个人和团队共用自动更新

**旧用户先把原始正式安装升级到 2.5.0 或更高版本一次。** 旧引导或检出目录中的兼容脚本只能沿用原来的项目更新方式，不能开启新版全局更新。个人项目不需要团队配置，也不用重新初始化。共享范围是当前用户同一套安装及其已选客户端，多套独立安装分别管理。

在已有 v2 工作区开始一项新任务时，Agent 第一次获准执行工作后，从核验过的活动版本调用一次下面的本机入口。仅在允许更新共享安装且已确认相关写入停止时加 `--idle`。不加该参数可以记录选择并查看状态，不会开始下载或切换。

~~~powershell
python -I -B tools/malts_team.py project --workspace "<local-workspace>" --tool-root "<original-host-root>" --idle
~~~

普通只读问答、打开目录和同一任务中的追问不会触发更新。客户端须加载受管指令并允许执行本机工具。检查不需要定时器、常驻服务或额外模型调用。到期且有新版时，这次任务的启动可能需要多等一会儿。

- 原始 Boot、注册表和活动版本身份必须一致。首次使用只记录经过核验的本机工作区绑定，不搜索其他成员目录。同一套安装共用一次检查结果，按完整摘要复用发行包和兼容版本。距成功检查满 7 天后，由首次符合条件的空闲任务访问 GitHub。联网失败退避 1 小时，忙碌时顺延。
- 只接受 SssoGin/MALTS 的稳定 v2 发行版，核对指定 ZIP 及 SHA-256。周检查信任发布账号和 HTTPS。[独立签名校验](RELEASE_ARTIFACT.md#detached)供离线交付单独使用。更新程序不发送项目内容。
- 自动切换前核对已登记的工作区、执行中的任务、未决操作、任务快照、运行协议、客户端配置和安装计划。只允许受管内容替换或支持的合并，不自动清理。工作区失联、版本不兼容或本地改动可能推迟升级。未曾进入的工作区和外部程序仍须由调用方确认空闲。任务主动暂停后再取消，保留的检查点不再单独阻止更新。仅有取消记录仍不足以证明执行已停止。未决操作、仍在执行的派发和待恢复记录仍会推迟切换。
- 收到 `UPDATED` 或 `RECOVERED_UPDATE` 后，重新发现安装并核对工作区与任务。使用所选版本的命令行和技能正文。把 `malts_installation` 返回的版本和发行摘要与活动版本比较，也可通过 `--mcp-version` 和 `--mcp-artifact` 传入实测值核对。会话仍旧时重连客户端或使用匹配的命令行。更新器不会关闭客户端，也不会强制刷新当前会话。
- `DEFER_UNTIL_IDLE` 或 `DEFERRED_*` 时保留已核验版本。`BLOCKED` 时先解决提示的身份或原事务问题。普通任务遇到共享选择锁会自动等待最多 2 秒。较长操作返回 `BUSY_RETRY_ENTRY` 时，等锁释放后重试入口。登记超过 128 个工作区时暂缓自动切换。不能重放结果未知的写入。更新中断后，只有激活审计、计划、版本身份、健康检查和工作区状态一致才自动确认完成。其他情况保留 `state/shared-updates/pending.json` 和[生命周期日志](LIFECYCLE.md)供恢复。

### 暂停检查和选择版本

可以直接让 Agent 执行下表中的操作。沿用原客户端根和工作区参数，把 `project` 换成对应命令。设置留在本机。项目文件不能授予升级权限或指定下载地址。

| 需求 | 命令 | 结果 |
|---|---|---|
| 查看当前选择 | `inspect` | 只读显示状态、登记数量、前一版和未决状态 |
| 让当前项目暂停检查 | `pause` | 其他项目仍能推动共享版本升级 |
| 让当前项目固定版本 | `hold` 或 `hold --pin 2.5.0` | 引用当前版本或本机已安装且兼容的 2.5.0 及以上代际 |
| 当前项目回到上一版 | `rollback` | 锁定上次共享升级保留的兼容代际 |
| 当前项目恢复跟随 | `resume` | 解除当前项目锁定或暂停 |
| 关闭或恢复整套安装的自动检查 | `pause-all` 或 `resume-all` | 手动升级仍单独管理 |
| 移除失效的本机登记 | `forget --idle` | 只移除精确路径对应的登记，仍存在的工作区要先解锁。保留数据库 |

返回 `runtime_root` 时，读取该版本的技能正文并使用它的命令行。对锁定旧版的工作区执行 `malts_v2.py request` 时，传入 `--retained-workspace <returned-path>`、对应状态目录和原始 `--tool-root`。不能混用全局新版 MCP。项目回退只改变版本选择，不恢复数据库，也不降级全局安装。

以前手动启用过 `team-v1` 的用户，先核对其记录，对已登记工作区使用 `disable` 退出旧通道。原项目缓存继续保留。原先暂停或锁定的项目首次进入时沿用暂停检查，核对选择后再恢复。旧副本更新或身份不同会要求复核。共享模式不再使用旧的 `enable`、`enter` 和 `now`。

<a id="team-setup"></a>
### 项目配置

维护者可以对 Agent 说“使用 [`malts-team-project-init`](../../skills/malts-team-project-init/SKILL.md)，在当前团队检出根为 Studio 建立团队入口，成员目录为 Workspaces”。助手先预览再按授权写入。项目名默认取自检出目录，Studio 对应 MALTS_Studio。中文名保留在说明中，标识带稳定的短摘要以兼容旧版。成员父目录须已存在。根指令保留已有文字，冲突停止。成员工作区和全局安装保持原样。

在受信任的团队检出根放置 MALTS/project.json。个人安装无需此文件。项目名称只用于显示。每个成员的目录位于 members 指定的相对目录下一级。以下示例中的 context_manifest 可省略。

~~~json
{"schema":"malts.project/v1","id":"MALTS_Studio","members":"Workspaces","context_manifest":"Tools/workspace.json"}
~~~

可选的工具清单只读取 project_file 字段，路径相对于检出根，例如 Game/Example.proj。清单或工程缺失会显示提示。输入路径必须属于已选成员，不能是团队根或共享工程。禁止绝对路径、父路径、链接、重复键和在项目配置中添加其他字段。

运行 python -I -B tools/malts_team.py locate --workspace "<checkout>/Workspaces/Alex/Design" 只看定位结果，不联网、不改文件、不授予权限。project、pause、hold、resume 和 board 共用定位。传入同一个成员的不同子目录会命中同一缓存。无配置时沿用明确的工作区路径。早期独立库请传已核实的状态目录。若看到 MEMBER_WORKSPACE_REQUIRED，按当前任务明确选择工作区，不扫描他人、不重建项目。使用工作区前仍须核对 Boot 和正式绑定。

只向团队分发项目配置、简短任务指引和可信的 tools/malts_team.py 兼容入口。入口与新版正式安装支持相同接口时优先使用正式安装。不要复制运行时代际、个人凭据、配置或活跃数据库。

#### 维护者操作示例

从已核验的 MALTS 运行根执行。将 `<checkout>` 换成受信任的共享检出根，其中应已有 `Workspaces` 目录。不要选择成员工作区。第二行仅在已获准写入时执行，最后一行应返回 `CURRENT`。

```powershell
python -I -B tools/malts_team_init.py --root "<checkout>" --name Studio --members Workspaces
python -I -B tools/malts_team_init.py --root "<checkout>" --name Studio --members Workspaces --apply
python -I -B tools/malts_team_init.py --root "<checkout>" --name Studio --members Workspaces
```

| 输出 | 分发前核对 |
|---|---|
| `MALTS/project.json` | 相对布局与显示标识。如果工具清单和其中的工程已经存在，可在三次调用中都追加 `--context-manifest Tools/workspace.json`。 |
| `MALTS/README.md`、`MALTS/malts_team.py` | 成员说明和旧版 v2 安装可用的兼容入口。 |
| `AGENTS.md`、`CLAUDE.md` | 在条件允许时追加受管区块，保留已有手写内容。 |

`PREVIEW` 列出拟变更，`APPLIED` 表示已写入。遇到 `BLOCKED` 先对照原有入口，处理冲突。中断后先检查文件并重新预览。技能不会自动提交、安装客户端或初始化成员。仅分发已审阅的文件。个人项目无需配置。

对已存在的成员运行 `python -I -B tools/malts_team.py locate --workspace "<checkout>/Workspaces/Alex"`，核对返回的工作区和可选工程引用。团队入口就绪不能证明成员绑定有效。新成员在本人目录用长期工作区技能初始化。项目更新不会刷新已加载的客户端技能菜单。

<a id="project-cache"></a>
## 项目恢复与缓存管理

### 共享安装与旧项目副本

在原始活动版本下运行 `python -I -B tools/malts_cache.py shared-list --workspace "<local-workspace>" --tool-root "<original-host-root>"`。列表显示全局代际、锁定及回退保护、发行包和逻辑大小。退役全局旧版本需要单独检查[退役计划](LIFECYCLE.md)。保留活动代际、项目锁定版本、可用的回退版本和恢复记录。

旧工作区直接跟随兼容的共享安装，不复制数据库。对核验过的旧项目副本，`migrate` 预览把原活动版本和上一版本的引用转入历史记录。所需副本均已归位时，`unmigrate` 可还原旧引用。这两项都不改变当前共享选择。项目应已恢复跟随，有旧停用设置时先明确处理。预览后核对路径和哈希，确认已获准且无相关写入，再对同一条命令追加 `--apply --idle --expected-hash <hash>`。状态有变化就重新预览。

`retire-package --slot <16-hex>` 和 `restore-package --slot <16-hex>` 用同样方式处理已核验且不再使用的旧共享下载。目录在 `state/shared-updates/pkg` 与 `retired` 间移动，可以还原，释放空间为零。重用下载会复核完整摘要和解压内容。中断残留或未知资料留待复核。

### 较早安装的兼容入口

以下状态适用于早期 v2 客户端产生的项目独立副本。旧缓存查询与移回操作使用 12 位目录标识。预览和执行都传入原始 `--tool-root`，已迁移项目尤其要注意。

入口按保存的发行清单核对本机引导文件、活动指针、登记信息和程序。每次尝试使用新目录，复核原工作区及任务后才一次性切换版本记录。中断或记录写入失败会保留原选择。若切换已完成但回执丢失，下次进入时读取实际选择。

- `RECOVERED_PREVIOUS` 或 `RECOVERED_BASE` 表示已选择可核验的上一个版本或原安装。重新定位该版本，复核原任务。保留损坏现场，工作区数据库不回滚。
- `DEFERRED_…` 表示暂用可用版本。若仍有写者、已登记意图、未知结果或未确认退出的宿主，先核原操作。不要重建任务或重复写入。
- `BLOCKED` 需要核对原身份与原事务，保留目录和日志。

在已核验的安装代际中执行。第一条命令查看逻辑大小、引用和保留原因。第二条只预览一个标为 `action=retire` 的历史版本。


~~~powershell
$workspace = '<verified-local-workspace>'
$tool = '<original-tool-root>'
python -I -B .\tools\malts_cache.py list --workspace $workspace --tool-root $tool
$slot = '<eligible-slot>'
python -I -B .\tools\malts_cache.py retire --workspace $workspace --tool-root $tool --slot $slot
~~~

核对来源、去向、字节数和哈希。确认没有相关写者或使用中的进程后，仅应用该次预览。


~~~powershell
python -I -B .\tools\malts_cache.py retire --workspace $workspace --tool-root $tool --slot $slot --apply --idle --expected-hash '<reviewed-preview-hash>'
~~~

还原时两步都换成 `restore`，使用新的预览哈希。目录返回原位，不会切换活动版本。当前版本、回退版本、未知目录、未决事务、链接和存有用户数据的目录受保护。若当前或回退版本未通过核验，先修复选版记录，再移出其他历史版本。旧客户端没有留下归属证据的版本需要人工复核。移出和还原均在同卷进行，实际释放空间为 **0 字节**。全局安装、发行归档与工作区数据不受影响。

## 仓库更新审阅

选择经审阅仓库版本后创建计划：

```powershell
.\scripts\Update-MALTS.ps1 -RepositoryRoot (Get-Location).Path -UseDefaultRoots -Tool AllIncluded
```

示例使用原五端。每次都要提供全部已注册的工具根。升级到新代际时，可在原选择上追加 `-ToolRootQoder (Join-Path $HOME '.qoder')` 来接入 Qoder 国际版，新根必须尚未绑定其他 MALTS 安装。此后升级时也要保留该根。应用前核对目标、归属和恢复方式。

```powershell
.\scripts\Update-MALTS.ps1 -Apply -PlanPath '<reviewed-plan-path>' -ExpectedPlanHash '<reviewed-plan-sha256>'
```

### DeepSeek Harness 更新

原有 `profiles/default` 仍可保留。正式安装或更新时核对计划中的 `profiles/desktop/cordis.patch.yml`。若变更配置目录后旧计划不再匹配，请重新预览。历史审计按原有配置清单核对，执行与恢复仍要核本机当前目录。仅切换项目版本不会改写宿主 MCP。 [DeepSeek Harness](../../adapters/deepseek-harness/README.zh-CN.md) · [Antigravity](../../adapters/antigravity/README.zh-CN.md) · [Qoder 国际版](../../adapters/qoder/README.zh-CN.md)

Harness 自定义路径用 `-ToolRootDeepSeekHarness`，Qoder 用存放 `settings.json` 的目录。规划前通过各端 Boot 核实共同运行版本和内容身份。

保存计划与激活分开。核对来源、已注册工具映射、个人内容合并和恢复前像，再用实际路径与哈希执行。版本号相同而内容发生变化时，按下方规则使用审阅的 `finalize` 事务，不修改活动代际或通过改版本绕过核验。安装更新不改变项目状态、账号、模型配置或会话。

## 版本迁移与冲突处理

来源与已安装内容完全相同时可返回 NO_OP；相同版本但不同字节须走当前 v2 finalize 审阅事务，保留目标快照与准确来源绑定。不能手改代际、先删安装、改 VERSION 绕过冲突或重写旧发布。留存原包/标签快照属于历史。现行 main、版本标签与 Release 包须标识经审阅当前来源；旧回执保留，不改写为新修订。

## 可选离线归档更新

核验并安全解压所选固定归档，使用 ReleaseRoot 及相同计划/哈希流程。Harness 与其同一安装中的其他工具使用同一入口。按声明来源提交和校验值选择现行归档，留存旧包属于历史输入，不能当作最新指南。见[发布归档](RELEASE_ARTIFACT.md)。

## 用户修改与清理

| 分类 | 含义 | 处理 |
|---|---|---|
| U0 | 缺失或准确 MALTS 所属 | 仅执行计划内替换/移除 |
| U1 | 可合并的标记指令块 | 保留区块外个人内容 |
| U2 | 确定且有依据的合并 | 验证记录的合并 |
| U3 | 用户所属或不明确 | 保留并等待具体决定 |
| U4 | 敏感或不安全冲突 | 拒绝执行 |

适配变化不授权整文件替换。清理与更新分开，须核所属、引用和恢复价值；未知对象和必要快照保留。

U1 适用于可识别混合所属指令块，更新 MALTS 内容并保留标记外个人正文。U3 是已修改或不明确、不能自动判安全替换的文件，应解决具体所属/处理，不能重贴 U0。U4 保持不安全或敏感冲突的拒绝边界。

有快照是恢复能力，不是丢弃未审阅用户修改的权限。审阅合并结果并重载真实宿主；不能仅因一个生成桥需修复就恢复整份旧配置，否则可能删除后续个人变化。

更新后保留代际、快照和证据可能仍服务恢复/历史。独立清理决定前盘点；版本年代和激活成功都不能证明原件已无用途。

## 修复前先诊断

对共享生命周期注册的全部实际工具根运行只读 Doctor。先核核心信任，再选修复来源。DoctorRepairPlan 仅准备审阅，Execute 使用审阅哈希。不能改 journal/锁或权限绕过前置失败。

宿主仅重新格式化已登记的 MCP 条目、条目值未变时，使用明确审阅的[格式修复](MCP_CONFIGURATION.md#修复格式或管理标记)；普通更新不会静默接受该漂移。先按准确的已安装版本修复，再准备新版本更新计划。

## 更新工作区控制

安装不采用项目。v2 采用前审阅当前事实、映射、写者、未知效果和备份。已采用工作区使用当前任务服务，保留 binding/source-seal，不运行旧 Markdown 初始化或重组写入。当前 Core 仅读写 Schema69；改版本字段不构成开发库迁移。

采用须保全原始目标、当前阶段/任务责任、产物和未决效果。映射将导入历史声明与当前验证验收分开；旧 DONE 行不能仅因解析成功提升为当前业务证明。

服务操作前核采用 binding、所选状态根和 epoch，保留历史来源 seal 与采用后工作。状态库不可用时，以明确缺口走经审阅当前前向恢复，不能移除采用标记重启旧写入。

安装恢复与项目恢复不必同目标或 journal，各沿自己身份恢复后核对应关系。安装事务不静默赋予新项目预算或验收。

## 恢复

升级时若新增 Qoder 国际版，请先核实原事务最后保留的注册集合。回退时沿用原有客户端，提交成功后在诊断中包含新增根目录。新增客户端的失败记录保留方式见[生命周期说明](LIFECYCLE.md)。

沿原事务和当前恢复判断处理。项目恢复产生新 epoch，对账备份之后的工作、未知效果和预算消耗，不复活旧 Grant/Host/验收或旧运行权威。跨用户 DPAPI 恢复、任意写者排除和 GUI 模型取消仍未认证。

## 更新后发现检查

受管指令声明准确 MALTS_BOOT_PATH；即使 Boot 与指令文件不同目录，也使用该指针。重载各所选宿主，解析准确 Boot，执行 discovery/Doctor 并核真实原生 Skill/MCP。保留 AGENTS.override.md 与区块外内容；安装不创建或删除该 override。工作区 binding 单独核。交付说明版本、准确内容身份、实际检查、恢复位置和未解决项。见[生命周期](LIFECYCLE.md)。

## 工作区管理数据与迁移

普通新工作区通过 `workspace-init` 默认将任务库、受管证据和恢复资料置于所属 `.malts` 目录，显式外置布局继续受支持。安装更新不搬动已有项目。健康已采用库可经只读计划、备份恢复、当前效果审查和正式前向切换重定位；新 epoch 不恢复旧授权或验收，也不自动激活 Phase。旧库、外部历史引用和来源封存按实际依赖保留。操作与限制见[工作区管理与状态库重定位](MANAGEMENT_AND_RELOCATION.md)。

## 原生状态库迁址与路径恢复

健康原生库与已采用库均通过正式重定位流程搬迁；原生无定位文件时明确提供原状态目录，并保留 Project 的业务资源根。统一入口为 `store-relocation-preflight`、`store-relocation-prepare`、`store-relocation-status`、`store-relocation-plan` 和 `store-relocation-apply`；正式写入使用当前安装和审阅计划哈希。恢复审查不等于执行授权，切换后 Phase 仍须明确激活。原生旧库的普通服务写入也会被拒绝。

受管长文件路径经内部扩展路径访问；不修改系统注册表，不放宽来源及链接校验。旧2.0.2未完成准备按原计划、原哈希与原操作目录接续，保留备份、失败尝试、定位前像和回执。完整前提、命令、诊断与限制见[工作区管理与状态重定位](MANAGEMENT_AND_RELOCATION.md)。

## 安装完整性与恢复核验

深度入口核验将安装用户载荷与可复现解释器缓存分开：源码、metadata和哈希链仍须精确匹配，当前解释器缓存只在能由已核实源码复现时接受。其他缓存版本、损坏缓存、额外文件和源码变化均停止检查，不自动删缓存或修改manifest。`entry-status --verify-package` 与MCP `malts_entry_status` 返回相同安全原因码。恢复结果分别说明登记效果与外部写者覆盖；格式相容、业务验收、隔离恢复与外部写者静默是不同结论。分阶段保全、UTF8计划和隔离恢复命令见[管理与恢复核验](MANAGEMENT_AND_RELOCATION.md)。

## 恢复后的状态与接续

入口、包检查、工作区权威、治理就绪、Task可继续及业务授权分别核验。迁址状态提供原journal的下一步，workspace-final-verify生成只读当前闭包，recovery-next-task-actions解释暂停Task。经审阅的task.resume-after-recovery只准备匹配Task为READY，继续保留预算、旧Grant及验收失效；新执行仍按当前权限和效果合同处理。职责、严格退出和可执行请求见[恢复核验说明](MANAGEMENT_AND_RELOCATION.md#7-入口报告迁址下一步与最终核验)。

## 运行发现与外部 MCP 引用

从所选工具的受管理指令读取安装时生成的精确 `MALTS_BOOT_PATH`，再通过 discovery 核对身份，之后才选择运行根及更新来源。不得代入历史运行根或全局 Boot 文件。

更新计划包含必需的 MCP 环境和每个所选宿主的受管理 `malts` 条目。保留其他设置，并在激活前核对受管理条目是否被用户修改。依赖按固定版本核验；固定入口在下次启动时解析新的活动代际。准确的同代际更新只检查连接，不重写安装。

依赖或受管理配置失败意味着安装未完成，不能当作提示后仍报告成功。激活前保留原安装；v2 激活开始后，保留原操作身份，通过生命周期恢复向前完成。已写入且完全匹配的配置后像可以识别，不另起身份重放。本机配置前像保留在 `runtime/mcp/history/<operation-id>`，不进入公开包；恢复遇到不同的用户内容会停止。受管理安装缺失时可能需要明确的修复计划。

已有人工配置的项目专用端点保留其范围和权限；针对这些条目的外部引用诊断仍只读。客户端仍运行旧进程时须重连或重启，再在实际宿主中核验 `malts_installation`。详见 [MCP 配置说明](MCP_CONFIGURATION.md)。

### 项目 MCP 入口与升级检查

普通只读项目继承全局标准入口；需要固定绑定、解释器、环境或权限的项目保留专用入口。使用 `--workspace`／`--host-config` 将所选项目纳入更新、Doctor 和退役检查，配置覆盖与当前聊天加载分别验证。专用入口可通过 `mcp-config --stable` 跟随活动代际，固定状态和权限仍受原合同约束。MALTS 的六端配置整理提供预览、层指纹、加密前像与原操作恢复，不重建项目状态；按各宿主原生作用域处理，实际加载另行核实。具体命令、策略差异及边界见 [MCP 配置说明](MCP_CONFIGURATION.md#所选项目的配置)。

### 更新后的真实 Agent 路线证据

更新控制端或宿主后，核对所选执行路线及准确输入绑定。相关程序或配置变化会使旧资格失效，发布版本号不会刷新证明。恢复期间更新仍保留原日志与结果。路线选择、资格核对及原派发恢复见[真实 Agent 调度](AGENT_SCHEDULING.md)。

安装器也区分未受管理的 MCP 条目、受管条目的内容变化与仅格式变化。格式修复仍需以准确匹配的已安装来源生成明确计划；用户对配置内容的改动继续受到保护。

离线引导校验脚本的内部版本与标签现统一为 v2.5.0，能够正确校验当前分发包。发布静态检查同时核对两项值，避免后续只更新标签而遗漏内部版本。

### Antigravity

Antigravity 可以与 Codex、Claude Code、OpenCode 和 DeepSeek Harness 共用 MALTS。首次安装时用 `-Tool Antigravity` 选择该宿主，或用 `AllIncluded` 选择原有五端。增选 Qoder 国际版时另传 `-ToolRootQoder` 和该端的实际配置目录。已有四端共享安装的用户可使用 2.1.6 引入的更新流程，选中原四端和 Antigravity，在同一事务中完成升级和登记。安装器在 `~/.gemini/config` 下部署全局指令和技能，并维护 `mcp_config.json` 中的 `malts` 条目。在 Antigravity 中刷新 MCP 服务后，调用 `malts_installation` 可查看实际加载的版本。此适配提供标准只读 MCP 和任务工作流。受管 Agent 调度仍按各宿主已有的验证范围使用。
