# 安装 MALTS

用户可以选择将 MALTS 安装到所需 Agent 工具。共享核心提供项目工作、接续、验证和经验工作流，各工具使用自己的原生入口。当前版本：**2.5.0**。安装遵循先审阅计划再执行，不调用模型、不安装宿主程序，也不自动采用已有项目。

## 前置条件

- Windows、Python 3.11+ 和 PowerShell，推荐 PowerShell 7；当前 v2 受保护内容使用 Windows 当前用户 DPAPI。
- 至少已安装一端：**Codex、Claude Code、OpenCode、DeepSeek Harness、Antigravity 或 Qoder 国际版**。
- 已审阅的公开仓库 checkout，或明确核验的离线包。
- 生命周期根位于所有所选工具配置根之外；新计划文件位于分发树之外。

生命周期根保存安装代际、注册表、计划与事务恢复；工具根保存原生投影和 `MALTS_BOOT.md`，不再复制核心实现。应选择实际宿主配置根；下方使用当前用户的通用默认位置，不含维护者个人机器路径。

宿主应已能独立使用。MALTS 增加工作流和状态/恢复适配，不配置 Provider 账号或购买模型访问。受当前用户 DPAPI 保护的证据需要相应 Windows 用户身份及恢复条件；复制加密状态到另一账号不等于恢复。

使用较短、明确且无含义不明链接/保护重叠的根。生命周期规划在修改前检查支持的路径边界；仓库能打开不代表生成路径足够短。遇限应缩短目标生命周期/工具根，不能绕过检查。

## 仓库安装（主要路径）

核对[公开仓库](https://github.com/SssoGin/MALTS)和所选修订，确认 `MALTS_RELEASE.json` 与 `VERSION` 都为 2.5.0。`main` 上的文档修订可能沿用版本号，但源码树的校验值会变化。业务文件和缓存请放在待校验目录之外。

| 宿主 | 入口 | 范围 |
|---|---|---|
| Codex | `Install-MALTS.ps1 -Tool Codex` | 所选 Codex 根 |
| Claude Code | `Install-MALTS.ps1 -Tool ClaudeCode` | 所选 Claude Code 根 |
| OpenCode | `Install-MALTS.ps1 -Tool OpenCode` | 所选 OpenCode 根 |
| DeepSeek Harness | `Install-MALTS.ps1 -Tool DeepSeekHarness` | 所选 Harness 工具根，默认共享生命周期 |
| Antigravity | `Install-MALTS.ps1 -Tool Antigravity` | `~/.gemini/config` |
| Qoder 国际版 | `Install-MALTS.ps1 -Tool Qoder` | `~/.qoder` |

多端共享正式安装的计划示例：

```powershell
.\scripts\Install-MALTS.ps1 -RepositoryRoot (Get-Location).Path -UseDefaultRoots -Tool AllIncluded
```

`AllIncluded` 保留原五端。如需六端，在此基础上加 `-ToolRootQoder (Join-Path $HOME '.qoder')`。目录有变动时传入实际路径。

[Qoder 国际版](../../adapters/qoder/README.zh-CN.md) 的指令在 `AGENTS.md`，技能在 `skills/malts-*/SKILL.md`，标准服务在 `settings.json`。单装这一端时，将上方命令中的 `AllIncluded` 改成 `Qoder`。命令行审阅需要匹配的资格证据，真实模型行为尚未验证。

### DeepSeek Harness 安装

Harness 与 Codex、Claude Code、OpenCode、Antigravity 共用一套正式安装，使用相同的安装入口。原五端安装计划：

```powershell
.\scripts\Install-MALTS.ps1 -RepositoryRoot (Get-Location).Path -UseDefaultRoots -Tool AllIncluded
```

默认共享生命周期根为 `~/.agent-system/lifecycle`，Harness 工具根为 `~/.dsh`。需要明确工具路径时使用 `-ToolRootDeepSeekHarness`。各端的账号、会话和模型配置仍各自保留，不复制或合并到 MALTS 安装根。

安装命令仅保存计划并返回路径和哈希。核对来源、所选工具根、个人指令合并和恢复前像，再执行下方步骤。已存在的正式安装使用更新流程；安装不能通过手改 Boot、注册或活动代际完成。此过程安装 MALTS 适配，Harness 应用和模型由其自身安装流程管理。

## 审阅并执行

Install 命令创建共享安装计划并输出准确路径和哈希。审阅所选目标、来源身份、所属、个人内容合并、可恢复前像与后置检查，再用实际输出值执行：

```powershell
.\scripts\Install-MALTS.ps1 -Apply -PlanPath '<reviewed-plan-path>' -ExpectedPlanHash '<reviewed-plan-sha256>'
```

来源、目标或计划变化会拒绝执行。相同版本和内容可返回 `NO_OP`；相同版本但字节不同，走保留快照的生命周期 `finalize` 审阅事务，不能覆盖当前代际或自行加版本。见[生命周期](LIFECYCLE.md)。

| 实际结果 | 含义 | 下一步 |
|---|---|---|
| 输出计划/哈希 | 已有可审阅准备 | 核准确来源、根、合并及恢复决定 |
| NO_OP | 准确目标安装已存在 | 核发现/加载，不强制重写 |
| 执行成功 | 计划事务达到已检查结果 | 回读 registry/Boot/投影与原生加载 |
| 漂移/冲突拒绝 | 审阅前置已不相符 | 保留现场，重新审阅计划或来源决定 |
| 中断事务 | 效果/激活可能未结 | 检查/恢复原操作 |

不能用手工复制或成功标签替换实际失败。安装与项目采用分开，新运行时安装后，旧项目仍可能需要明确迁移。

## 可选离线归档

请在 [2.5.0 发布页](https://github.com/SssoGin/MALTS/releases) 核对源码提交和 SHA-256。解压前核对 `MALTS-2.5.0.zip` 的摘要。GitHub 自动生成的源码归档具有不同的目录结构和摘要，请使用与所选归档匹配的校验工具。

```powershell
.\scripts\Verify-MALTSBootstrap.ps1 -ArchivePath .\MALTS-2.5.0.zip
.\scripts\Verify-MALTSBootstrap.ps1 -ArchivePath .\MALTS-2.5.0.zip -ExtractOutput '<new-extraction-root>' -Apply
```

校验器取自相应审阅来源。使用解压载荷的生命周期入口和 `-ReleaseRoot '<extracted-package-root>'`，再执行同样的计划/哈希流程。Harness 使用相同生命周期入口和 ReleaseRoot，并提供该安装注册的全部工具根。不能将载荷直接复制进活动代际。见[发布归档](RELEASE_ARTIFACT.md)。

<a id="offline-wheels"></a>
## 从本机依赖包安装

发布 ZIP 包含 MALTS 程序。首次离线安装还需要匹配的二进制依赖、自带 pip 的 Python 和已安装的客户端。准备与使用时应保持 Python 实现、次版本和平台一致。本次验证的环境为 Windows 64 位 CPython 3.11。

**联网准备时**，在源码、工具和安装根以外选择空目录。先核对软件包来源。准备命令会用本机 pip 模拟依赖解析并比对整个目录。缺少依赖或混入无关的安装包时停止。请只保留适用于当前 Python 和平台的依赖包，再为每个文件生成 SHA-256。


~~~powershell
$wheels = '<absolute-path-to-dedicated-wheelhouse>'
python -I -B -m pip download --only-binary=:all: --dest $wheels -r .\tools\v2_mcp_requirements.txt
python -I -B .\tools\malts_offline.py prepare --wheelhouse $wheels
python -I -B .\tools\malts_offline.py prepare --wheelhouse $wheels --apply
~~~

单独保存命令返回的摘要。复制整个目录，包括 `MALTS-OFFLINE.json`。若清单与依赖包来自同一个未经核实的来源，不能据此认定可信。使用[独立验签](RELEASE_ARTIFACT.md#detached)时，采用通过验证的 `offline_sha256`。

**断网安装时**，先验证依赖，任何一步报错都要停止。以下用已核验仓库创建计划。若使用解压包，从 `lifecycle_artifact/payload` 运行，将 `-RepositoryRoot (Get-Location).Path` 换成 `-ReleaseRoot '<absolute-release-root>'`。


~~~powershell
$wheels = '<absolute-path-to-dedicated-wheelhouse>'
$pin = '<independently-reviewed-sha256>'
python -I -B .\tools\malts_offline.py verify --wheelhouse $wheels --expected-sha256 $pin
.\scripts\Install-MALTS.ps1 -RepositoryRoot (Get-Location).Path -Tool Codex -UseDefaultRoots -OfflineBundle $wheels -OfflineSha256 $pin
~~~

计划、应用与恢复应使用同一份支持离线依赖的已核验安装器。旧版安装器可能忽略离线约束。应用时只传已审阅的计划路径和哈希，无需再次提供离线参数。更新计划也接受这两个参数。首次创建环境时仅使用锁定哈希的本地依赖，核对版本、导入和客户端连接。已有兼容的受管环境会先核验后复用。缺包或文件变化时停止，不转为联网安装。恢复时先还原已审阅的依赖目录。路径或摘要变化需要重新生成计划。依赖包不包含 Python、客户端或模型服务。

## 核验已安装运行时

读取所选工具的准确 Boot，并使用其 MALTS_ROOT：

```powershell
$runtime = '<MALTS_ROOT-from-tool-boot>'
$toolRoot = '<selected-tool-config-root>'
python -B "$runtime/tools/malts_lifecycle.py" discover --tool-root $toolRoot
python -B "$runtime/tools/malts_v2.py" capabilities
```

要求 discovery PASS，注册、活动指针、代际身份和 VERSION 一致。Doctor 核安装信任与漂移，不自动修复。提供全部已注册的工具根，下面以原五端为例：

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

共享安装的 Doctor 需提供全部已登记工具根。重载后，按客户端分别核对原生技能、MCP 连接和当前任务。Harness 桌面配置、无界面进程和网页端的结果分别记录。

## 核验工作区生命周期

安装只改变所选安装/工具根，不迁移或初始化项目。已有工作区用已验证运行时检查：

```powershell
python -B "$runtime/tools/malts_v2.py" workspace --workspace '<project-workspace>'
```

已采用结果须 binding 有效后才能使用当前任务服务。采用前工作区保持原经验证合同，直至明确采用；不能向已采用工作区运行旧初始化。见[状态合同](V2_STATE_CONTRACT.md)。

## 首次使用

按目标选择已安装工作流：项目设置、长期工作区、当前任务、交接、复盘或已授权协作。普通进入不创建无关实体。先读[快速开始](GETTING_STARTED.md)，再读[使用指南](USAGE.md)。Harness 加载及配置限制见[适配说明](../../adapters/deepseek-harness/README.zh-CN.md)。

## 可选的旧代际清理

安装和普通更新保留旧代际。清理不再使用的 `retiring` 代际须单独明确请求，通过[生命周期退役流程](LIFECYCLE.md#清理不再使用的安装代际)核对精确目标、当前引用和回收脚本，取得恢复证据后才移除注册记录。活动版本和项目状态保持；不能直接删除已注册目录来代替退役，也不自动清空回收站或改用永久删除。

## 工作区管理数据与迁移

普通新工作区通过 `workspace-init` 默认将任务库、受管证据和恢复资料置于所属 `.malts` 目录，显式外置布局继续受支持。安装更新不搬动已有项目。健康已采用库可经只读计划、备份恢复、当前效果审查和正式前向切换重定位；新 epoch 不恢复旧授权或验收，也不自动激活 Phase。旧库、外部历史引用和来源封存按实际依赖保留。操作与限制见[工作区管理与状态库重定位](MANAGEMENT_AND_RELOCATION.md)。

## 安装完整性与恢复核验

深度入口核验将安装用户载荷与可复现解释器缓存分开：源码、metadata和哈希链仍须精确匹配，当前解释器缓存只在能由已核实源码复现时接受。其他缓存版本、损坏缓存、额外文件和源码变化均停止检查，不自动删缓存或修改manifest。`entry-status --verify-package` 与MCP `malts_entry_status` 返回相同安全原因码。恢复结果分别说明登记效果与外部写者覆盖；格式相容、业务验收、隔离恢复与外部写者静默是不同结论。分阶段保全、UTF8计划和隔离恢复命令见[管理与恢复核验](MANAGEMENT_AND_RELOCATION.md)。

CPython的marshal序列化会因模块加载后的不可变对象共享和引用编号产生字节差异。缓存验证以有界结构摘要对照已核实源码的重新编译结果，绑定每个代码字段、常量、字节码、文件名和行号／异常表，同时检查头部、来源metadata和实际缓存文件哈希。未知格式、循环引用、可变容器及尾随数据均拒绝，不加载或执行缓存代码。返回的派生缓存清单与保持原值的用户载荷身份分开，它是当前本地核验结果，不增加新的包信任来源。结构格式覆盖CPython3.11–3.13；其他解释器缓存格式拒绝。

## 检查宿主 MCP 配置

规划解释器缺少 YAML 解析器时，计划用 `yaml_preparation_deferred=true` 标记，并封存准确的配置字节和预期受管理条目。依赖准备后、激活前，安装器解析结构、检查归属及冲突，把准确后像绑定到原计划；该步骤失败会在修改宿主配置或激活安装前停止。

MCP 是每个所选宿主的必需安装项。同一份审阅计划包含独立依赖环境、固定启动入口、受管理的 `malts` 条目、准确的配置前像和实际 stdio 连接检查。成功结果必须包含 `mcp_installation.status=READY`；仅部署文件不能算安装完成。不需要另行开启 MCP。

受管 Python 位于不可变代际之外的 `runtime/mcp/env-<requirements-digest>`。启动器用本端 Boot、注册表和活动指针核对运行版本。Codex 读取 `config.toml`，Claude Code 读取工具根旁的 `.claude.json`，OpenCode 使用现有 `opencode.json` 与 `opencode.jsonc`，两层并存时受管条目相同。[DeepSeek Harness](../../adapters/deepseek-harness/README.zh-CN.md) 的安装与更新计划覆盖 `profiles/desktop/cordis.patch.yml` 和已有配置目录。[Antigravity](../../adapters/antigravity/README.zh-CN.md) 使用 `mcp_config.json` 中的 `mcpServers.malts`。个人设置和其他 MCP 服务应保留。未受管同名条目或受管内容被改动会阻止覆盖。Qoder 使用用户 `settings.json` 的 `mcpServers.malts`。

首次离线安装时，提供与目标 Python 和平台匹配的[本机依赖包](#offline-wheels)。MALTS ZIP 单独分发，不含依赖的 wheel 文件。如果已有兼容的受管环境，安装器会先校验再复用。离线依赖检查失败时停止，不会转为联网下载。安装器记录实际依赖版本，忽略外部 pip 配置，保留 PATH 和其他应用的 Python 环境。

宿主未自动重新加载配置时，重连或重启后调用 `malts_installation`，应返回 `MCP_READY` 和版本 `2.5.0`。冷连接检查证明新启动服务可用，不能替换宿主已经运行的旧进程。既有项目专用端点和详细诊断见 [MCP 配置说明](MCP_CONFIGURATION.md)。

### 项目 MCP 入口与升级检查

普通只读项目继承全局标准入口；需要固定绑定、解释器、环境或权限的项目保留专用入口。使用 `--workspace`／`--host-config` 将所选项目纳入更新、Doctor 和退役检查，配置覆盖与当前聊天加载分别验证。专用入口可通过 `mcp-config --stable` 跟随活动代际，固定状态和权限仍受原合同约束。MALTS 的六端配置整理提供预览、层指纹、加密前像与原操作恢复，不重建项目状态；按各宿主原生作用域处理，实际加载另行核实。具体命令、策略差异及边界见 [MCP 配置说明](MCP_CONFIGURATION.md#所选项目的配置)。

### Agent 执行前提

真实 Agent 控制端使用已安装且认证可用的宿主可执行文件及现有 MALTS MCP Python，不安装账号、模型或 Agent 应用。用户宿主配置保持原状；Harness 启动配置归任务所有，需要时引用既有凭据。安装不生成执行资格，也不启用委派。详见[真实 Agent 调度](AGENT_SCHEDULING.md)。


### Windows 路径下的依赖准备

依赖子进程忽略继承的 `PIP_*` 设置并禁用外部 pip 配置文件，防止外部目标目录、安装前缀及用户级安装设置重定向受管理安装；普通代理及 TLS 环境设置继续保留。

安装器先在生命周期所属位置创建空 Python 环境，再把固定版本的 pip 安装到该准确环境中，随后准备其余固定依赖。这避免先安装基础解释器附带的旧 setuptools 测试文件，后者的嵌套路径可能触发 Windows 路径长度限制。此过程不修改全局 Python 或注册表。准备失败仍按失败及回滚报告，不作为已激活安装。依赖安装由目标解释器的独立子进程运行，调用约定见 [pip 官方说明](https://pip.pypa.io/en/stable/user_guide/#using-pip-from-your-program)。

内部事务快照、恢复和受管理目录清理使用 Windows 扩展文件 I/O，计划与记录仍保留普通路径，覆盖事务期间变长的代际和宿主文件快照。计划中的暂存及宿主投影路径继续在执行前检查既有长度边界，应选择能通过该预检的根目录。这不认证任意路径长度、不支持的文件系统布局或外部应用的长路径行为。

### Antigravity

Antigravity 可以与 Codex、Claude Code、OpenCode 和 DeepSeek Harness 共用 MALTS。首次安装时用 `-Tool Antigravity` 选择该宿主，或用 `AllIncluded` 选择原有五端。增选 Qoder 国际版时另传 `-ToolRootQoder` 和该端的实际配置目录。已有四端共享安装的用户可使用 2.1.6 引入的更新流程，选中原四端和 Antigravity，在同一事务中完成升级和登记。安装器在 `~/.gemini/config` 下部署全局指令和技能，并维护 `mcp_config.json` 中的 `malts` 条目。在 Antigravity 中刷新 MCP 服务后，调用 `malts_installation` 可查看实际加载的版本。此适配提供标准只读 MCP 和任务工作流。受管 Agent 调度仍按各宿主已有的验证范围使用。

## 项目版本与任务入口

从 2.5.0 起，原始安装入口默认启用每周共享检查。旧安装先通过核验过的安装器升级一次。允许更新且空闲时，更新范围包含所选客户端的受管技能入口和 MCP 配置。可用 `pause-all` 关闭这套安装的自动检查。见[更新控制](UPDATE.md#team-update)。

## 安装后的工作流核对

客户端重载后，按[工作流清单](USAGE.md#workflow-list)核对 9 项原生技能，并比对 `malts_installation` 报告的版本、摘要与活动版本。项目锁定时使用对应命令行和技能正文。不要假定旧菜单或现有 MCP 连接已自动刷新。见[团队入口](UPDATE.md#team-setup)。
