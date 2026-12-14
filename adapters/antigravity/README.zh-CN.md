# MALTS 与 Antigravity

## 安装与发现

在全新安装计划中选 `-Tool Antigravity`，或用 `-Tool AllIncluded` 一起安装原五端。已有共享安装按[更新说明](../../docs/zh-CN/UPDATE.md#antigravity)提供全部选中的工具根。默认根为 `~/.gemini/config`，自定义根使用 `-ToolRootAntigravity`。程序包无需放入项目目录。

| 需要核对的内容 | 检查位置 |
|---|---|
| 指令与运行版本 | 工具根内 `AGENTS.md` 的受管区块、`MALTS_BOOT.md` 和活动版本 |
| 九项工作流 | `skills/malts-*/SKILL.md` 指向已核验的正式技能。[按需求选择技能](../../docs/zh-CN/USAGE.md#workflow-list) |
| 标准 MCP | `mcp_config.json` 中 `mcpServers.malts`。刷新服务并调用 `malts_installation` 核对版本与内容身份 |

保留其他 MCP 服务和个人指令。同名未受管配置或本地改动需先核实来源。新对话读取入口后，在本人已启用的工作区按原任务继续。只读项目查询需传入工作区路径。

## 日常更新与任务接续

在允许执行本地工具的客户端中，使用原始工具根进入[每周检查](../../docs/zh-CN/UPDATE.md#team-update)。更新后按本次选中的命令行工具和技能复核任务、阶段和证据。无需再次初始化。已打开的菜单和 MCP 进程可能仍指向旧版，刷新后核对。项目版本选择不会修改个人安装或其他客户端的设置。

## 委派边界

在桌面聊天中使用 MALTS 与授权 MALTS 调用独立的 `agy` 进程是两条路径。当前 CLI 派发仅支持 `mode=review`，在独立目录中使用随包的 `malts-cli-reviewer.md`，只接收审查材料，回传候选答复。禁止将其当成可写执行者。桌面登录、CLI 登录、模型身份与任务资格分别核实。标准 MCP 不授予写权。参见[调度说明](../../docs/zh-CN/AGENT_SCHEDULING.md#antigravity-cli)和[安装步骤](../../docs/zh-CN/INSTALL.md#antigravity)。
