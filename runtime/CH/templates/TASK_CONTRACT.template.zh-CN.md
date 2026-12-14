# TASK_CONTRACT

> 用途：把一个可分派任务定义清楚，让子 Agent 能执行且不会扩展范围。

## 任务身份

- 任务 ID：
- 职责通道：MALTS Planner / MALTS Explorer / MALTS Worker / MALTS Verifier / MALTS Memory Curator / Other
- 优先级：P0 / P1 / P2 / P3
- 状态：READY
- 分派者：Main Controller

## 运行时、模型与 Effort 策略

- 运行时 / 适配器：Codex / Claude Code / OpenCode / DeepSeek Harness / Antigravity / Qoder 国际版 / Other
- 分派机制：例如 Codex `spawn_agent`
- Delegation mode：main / single-agent / sub-agent / nested / peer-task
- Parent task/thread 引用（peer-task 时）：
- 当前项目 same-directory 路由与已验证工作区（peer-task 时）：
- Peer-task lifecycle 状态：PLANNED / CREATED / RUNNING / RETURNED / ACCEPTED / REWORK / BLOCKED / ARCHIVED / N/A
- Rework 复用与归档规则（peer-task 时）：
- 模型策略：成本感知推荐 route / 成本等级匹配时精确继承 / 用户显式模型 / 运行时默认
- 运行时 effort 策略：成本感知推荐 effort / 成本等级匹配时精确继承 / 显式 runtime effort ID / 运行时默认
- 归一化推理等级：none / light / standard / deep / maximum / unknown
- 展示标签（如运行时提供）：
- 查漏补缺五工具同步预期：Codex + Claude Code + OpenCode + DeepSeek Harness，除非用户另行限定 / N/A
- 用户可见模型名称或策略：
- 用户模型指定来源：用户指定 / 用户选择精确继承 / 成本感知推荐 / capability 核查后的运行时默认
- 显式模型，如有：
- 显式指定模型的原因，如有：
- 显式指定 effort 的原因，如有：
- 路由证据引用：
- Requested 选择：
- Recommended 选择：
- Configured 选择：
- Effective 选择：
- 约束强度：model=hard|soft|none; effort=hard|soft|none; delegation=hard|soft|none; concurrency=hard|soft|none
- 运行时 binding 状态：effective_verified / fallback_verified / configured_unverified / static_binding / inherited / unsupported / unknown
- 运行时 test state：behavior_verified / integration_verified / discovery_verified / provider_unconfigured / runtime_unsupported / not_run
- 生效并发数 / 深度：
- fallback 原因与 usage evidence（如有）：
- 启动审阅引用与已批准批次 ID：
- 预期运行时 Agent ID 来源：工具调用返回 / 运行时日志 / N/A
- 是否已包含在启动审阅包中：Yes / No / N/A
- 用户授权是否覆盖本次启动范围：Yes / No / N/A

## 目标

- 任务目标：
- 成功标准：
- 非目标：

## 上下文包

- 用户目标摘要：
- 当前相关状态：
- 已知决策：
- 已知风险：
- 相关文件或资源：

## 范围

- 允许读取：
- 允许修改：
- 禁止修改：
- Governance profile：`single_phase` / `resource_admission` / N/A
- Admission ID / 精确 Phase-control SHA-256 / actor ID：`N/A`
- Typed locator request（`PATH` / `ARTIFACT` / `RECORD` / `SERVICE` / `DEVICE` / `ENVIRONMENT`）：
- Capability request（`SHARED` / `EXCLUSIVE` / `QUEUED` / `ISOLATE_REQUIRED`）：
- Lease expiry 与必需 fencing epoch：`N/A`
- Isolation key（如需要）：`N/A`
- Quarantine/reconcile 前提：`CLEAR` / 证据引用 / N/A

## Definition Of Ready

- [ ] 目标清楚。
- [ ] 所需上下文可用。
- [ ] 允许读取和写入的范围清楚。
- [ ] 禁止修改的范围清楚。
- [ ] 依赖已满足。
- [ ] 没有文件或资源所有权冲突。
- [ ] resource-profile writer 已获得 Admission、绑定当前 Phase hash、lease 未过期、fencing token 精确且 quarantine 已清除；否则为 N/A。
- [ ] 预期输出格式清楚。
- [ ] 验证方法清楚。
- [ ] 运行时、模型、effort、证据四元组、约束强度和 binding 策略清楚。
- [ ] 角色名称只描述职责，不硬编码任务难度或推理 effort。
- [ ] 如果 Agent 数量为 N，已记录 effective / verified-fallback binding 和生效运行时容量。
- [ ] 如果任务属于协议、模板、检查清单、适配器或文档查漏补缺，Codex、Claude Code、OpenCode、DeepSeek Harness、Antigravity、Qoder 国际版 同步范围清楚。
- [ ] 本任务已被用户请求或已批准启动批次覆盖；按语义识别授权，不要求固定确认口令。

## 权限等级

- Level 0：只读。
- Level 1：可修改指定文件。
- Level 2：可新增文件，但不能删除文件。
- Level 3：重构目录或结构前必须经 Main Controller 批准。
- Level 4：高风险操作，必须用户确认。

选定等级：

## 必须输出

使用 `SUB_AGENT_REPORT` 格式返回结构化报告。

必须包含：

- 运行时 Agent ID，如运行时提供。
- 生效模型与 runtime effort（如可知）；否则说明确切的 configured / inherited 策略，并把 effective 标为 unknown。
- requested / recommended / configured / effective 路由证据和 binding 状态。
- 做了什么。
- 修改了哪些文件，如有。
- 执行了什么验证。
- resource governance 适用时的 Admission verification、fencing token、release/reconcile 结果及任何 `UNKNOWN` 外部副作用证据。
- 哪些内容未验证。
- 风险或阻塞。
- 需要 Main Controller 决策的事项。

Planner 任务还必须包含：

- 建议任务拆分。
- 依赖和优先级。
- 哪些任务已 READY。
- 哪些任务过大、过小或应合并。
- 建议批次大小及理由。

## 验证要求

- 必须执行的命令或检查：
- 最低可接受证据等级：A / B / C
- 如果无法验证：

## 升级规则

出现以下情况时必须升级给 Main Controller：

- 任务范围不清楚。
- 需要修改禁止文件。
- 发现严重的范围外问题。
- 验证失败且原因未知。
- 结论与其他 Agent 冲突。
- 需要删除、覆盖或重构文件。

## 安全规则

- 你不是项目里唯一的 Agent。
- 不要回滚或覆盖未知修改。
- 不要自行扩大任务范围。
- 没有验证证据不要声称完成。
- 假设必须标记为假设，不能当作事实。
