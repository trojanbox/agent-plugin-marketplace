---
name: repository-export
description: "按指定仓库和分支导出无 Git 历史源码 ZIP，或计算真实 merge-base 导出 origin.zip 与可回放 content.patch。适合“打包分支源码”“导出基线和差异”。使用实际可访问仓库与现有脚本，校验交付物；普通源码审查或代码修改不触发。"
phase: delivery
---

# 仓库导出

用户明确要求导出仓库时使用。核对执行环境实际可访问的仓库 URL/路径、分支、输出文件名及授权，不猜仓库、不读取固定映射，不泄露内嵌凭据。只读导出，不修改源仓库。

- **源码快照**：`scripts/export_snapshot.py` 从 stdin 接收 JSON，skill_action=export、repo、branch，可选 archive_name、overwrite、temp_root。单分支浅克隆，移除 .git，校验 ZIP CRC、单根目录、SHA-256 和无 .git；清理自身过期临时产物。
- **分叉基线 + Patch Bundle**：`scripts/export_branch_patch.py` 从 stdin 接收 JSON，skill_action=export（只分析用 analyze）、repo、target_branch，可选 base_branch、archive_name。需要自动推断基线时读 `references/agentdock-procedure.md`。导出真实 merge-base 的 origin.zip 和 binary-safe content.patch，验证回放后的树与目标 tip 一致，再打包。
- 工具按当前宿主实际能力发现：脚本在能访问仓库的环境执行（AgentDock 或当前可用执行器）。若当前与远端文件系统不同，必须验证远端输入/输出，必要时通过获准文件工具传递脚本、发布文件；不要假设固定旧工具名存在。脚本入口、参数以实际代码为准。

输出真实分支/提交、基线（适用时）、文件大小/哈希、验证结果、已确认文件链接。不能取得真实可用链接时报告路径与限制。子模块不递归、LFS 可能为指针；不把快照当完整历史备份。
