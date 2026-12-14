# MALTS 与 DeepSeek Harness

## 安装与发现

新装选 `-Tool DeepSeekHarness`，或用 `-Tool AllIncluded` 安装原五端。自定义根使用 `-ToolRootDeepSeekHarness` 指向实际 `DSH_HOME`，默认 `~/.dsh`。已有安装按[更新说明](../../docs/zh-CN/UPDATE.md#deepseek-harness-更新)提供全部已登记工具根。

| 需要核对的内容 | 检查位置 |
|---|---|
| 入口与九项技能 | 工具根内的 `AGENTS.md`、`MALTS_BOOT.md` 和 `skills/malts-*/SKILL.md`。见[使用指南](../../docs/zh-CN/USAGE.md#workflow-list) |
| 桌面 MCP | `profiles/desktop/cordis.patch.yml` 内 `@deepseek-ai/dsh-mcp-client` 的 `malts-default`，服务名为 `malts` |
| 已有配置 | 保留 `profiles/default` 和其他既有配置。核对用户级 `cordis.patch.yml` 和显式覆盖是否禁用了同名条目 |

正式安装计划会列出桌面端和其他已有配置目录的修改。只有 `default` 入口无法证明桌面端已加载。重载桌面后核实 `malts_installation`、已选工作区与任务。检查专用项目入口所用解释器和权限，同名冲突先评审。参见[安装步骤](../../docs/zh-CN/INSTALL.md#deepseek-harness-安装)。

## 项目接续

在允许执行本地工具时，原始工具根触发[每周检查](../../docs/zh-CN/UPDATE.md#team-update)，按返回的运行版本和本人工作区继续。项目选版不会替换桌面配置。保留已有任务、阶段和证据，不重复初始化，也不在项目中复制同名技能。

## 执行与限制

桌面客户端管理 `desktop` 配置。独立委派使用 `dsh --profile headless` 和任务专属补丁，单独核对模型、授权、工具和回执。桌面、CLI、网页、进程退出与业务验收应分开取证。历史 Windows Desktop 0.2.0-rc.2 记录覆盖会话、重开、终端及关联后端，0.2.2-rc.5 曾验证标准与只读项目 MCP。不能据此承诺任意 GUI 任务取消或外部写入者隔离。详见[调度说明](../../docs/zh-CN/AGENT_SCHEDULING.md)。
