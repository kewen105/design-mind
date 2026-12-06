# kb/ 是什么

这个目录是**知识库源数据的版本化镜像**，不是运行时主目录。

- 主目录（唯一可写）：`E:\桌面\阅读\知识蒸馏工作流\knowledge-distillation-workflow`
- 镜像（只读参照，供 git 记录历史与回溯）：本目录
- 站点产物：`docs/`，由 `build_docs.py` 从主目录的 `05-outputs` 生成，与本目录无关

## 为什么要镜像

主目录不是 git 仓库。断言账本、治理契约、审计脚本、Skill 规则此前都没有版本历史，改错无法回退、也无法看出「某条口径是哪天变的」。镜像让 491 个知识元、192 条断言、异说口径、审计脚本全部进入 `design-mind` 的提交历史。

## 同步

```powershell
pwsh -File kb\sync-kb.ps1
```

脚本用 robocopy `/MIR` 逐目录对齐，方向永远是主目录 → 镜像，**不要反向写**。

包含：`04-knowledge`、`.agents`、`scripts`、`02-sources`（仅 md 笔记）、`03-processing`、`06-runtime`、根目录的 AGENTS/README/REUSE/USAGE/pyproject/manifest。

排除：PDF 原件（已在仓库根，走 LFS）、`.venv`、`__pycache__`、`scripts/archive`。

## 一条纪律

改知识库只在主目录改，改完跑完审计再 `sync-kb.ps1` + 提交。镜像里的文件一律不手改——手改会在下次同步时被覆盖，而且会造成「仓库里是对的、实际跑的是旧的」这种最难查的偏差。
