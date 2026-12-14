# Qoder 国际版接入 MALTS

## 选择本机安装

首次只安装这一端时选 `-Tool Qoder`，默认用户目录为 `~/.qoder`。如果客户端使用 `QODER_CONFIG_DIR`，请将该目录的绝对路径传给 `-ToolRootQoder`。需要同时安装原有五端和 Qoder 时，用 `-Tool AllIncluded -ToolRootQoder (Join-Path $HOME '.qoder')`。已有安装在[升级新版本](../../docs/zh-CN/UPDATE.md#team-update)时保留原有各端根目录，再追加 Qoder。应用前核对计划。

| 核对项 | 位置 |
|---|---|
| 用户指令 | `AGENTS.md` 内的受管区块指向 `MALTS_BOOT.md`。如自定义了上下文文件名，请先核对[记忆设置](https://docs.qoder.com/cli/memory)。 |
| 九项工作流 | `skills/malts-*/SKILL.md` 指向选中的运行版本。参阅[技能说明](https://docs.qoder.com/cli/Skills)和[工作流清单](../../docs/zh-CN/USAGE.md#workflow-list)。 |
| 标准 MCP | `settings.json` 中的 `mcpServers.malts`。重新加载[连接器](https://docs.qoder.com/qoder/connectors)后调用 `malts_installation` 核实身份。 |

## 继续已有任务

在已启用工作区用原客户端配置根进入每周检查。本次任务沿用返回的运行版本，再核对原阶段、任务和证据。排查时依次查看用户设置、项目 `.qoder/settings.json`、项目 `.mcp.json`、本机项目 `.qoder/settings.local.json`。同名服务由后一层整项覆盖。[项目可信状态、服务批准、插件和命令行参数](https://docs.qoder.com/cli/mcp-reference)会影响实际加载结果。保留个人设置和其他服务。

## 审阅能力

可选的[命令行](https://docs.qoder.com/cli/cli-reference)配置只支持在独立目录内单轮审阅，要求本次调用禁用内置工具、外部 MCP 和会话持久化。真实执行资格待验证。本地检查覆盖配置、协议样例和 MALTS 只读服务。桌面加载、登录、额度、真实模型输出和原生会话续接都需要单独证据。此端未提供可写执行者通道。
