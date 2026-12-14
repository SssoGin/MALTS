---
name: malts-team-project-init
description: "Set up or check the shared MALTS team entry in a trusted checkout. 用于建立或检查团队级入口、项目配置和每周更新指引。普通任务、单个成员初始化和全局安装不触发。"
---

# MALTS 团队项目入口 / Team project setup

Use this when a maintainer requests a shared checkout entry. Follow the user's language. Keep one fixed path, `MALTS/project.json`, and derive its display ID from the supplied team name, project name, or checkout directory. Never infer member identity from a team name. This workflow creates no database, membership, installation, deployment or authorization.

1. 从宿主 Boot 核验运行根和版本。确定受信任的共享检出根、已有的成员父目录与可选的工程清单。成员父目录和清单使用相对路径。缺少关键路径时先核实，不要扫描成员的任务数据。
2. Run the helper from the verified runtime, substituting the actual paths. Preview first. A name already prefixed with MALTS_ keeps one prefix. Spaces become underscores. Non-ASCII or long names get a stable short suffix to satisfy the v1 format. The guide keeps the original name. Do not rename the entry directory.

   ```powershell
   python -I -B "<MALTS_ROOT>/tools/malts_team_init.py" --root "<checkout>" --name Studio --members Workspaces
   ```

   可加 `--context-manifest Tools/workspace.json` 引用已有的相对 `project_file`。预览只处理团队说明、兼容脚本、配置和两个根指令。遇到已有冲突先比较内容，保留手写指令和用户配置。尊重既有审批范围。
3. For an authorized setup, use the same arguments with `--apply`. Rerun the preview and expect CURRENT with no changes. If interrupted, inspect existing outputs before resuming. Never force-replace a divergent entry. Existing older profiles may require deliberate reconciliation with their maintainer.
4. 有明确指定的本机 v2 成员时，用 `python -I -B "<MALTS_ROOT>/tools/malts_team.py" locate --workspace "<member>"` 复核成员根、标识和可选工程路径。没有成员时只报告配置已就绪，勿声称完成实机检查。新成员另用长项目初始化技能，已有项目不得重新初始化。
5. Report the files and remaining checks. Host instructions must load and tools must be permitted. Existing v2 workspaces share the installed weekly channel from 2.5 onwards. The installed entry alone can update registered Hosts. A hold selects a verified local version. Older installations retain their isolated compatibility path. Never change global installations or commit to version control as a side effect of setup.
