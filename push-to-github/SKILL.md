---
name: push-to-github
description: 将本地内容（文件或文件夹）推送到指定的 GitHub 仓库。用户只需提供：要推送的内容路径 + 目标仓库地址。自动完成 clone/pull → 同步内容 → 生成 commit message → 用户确认 → commit & push。当用户说"推送到github"、"push到github"、"上传到github仓库"、"同步到github"、"把XX推送到仓库"、"push-to-github"时触发。
---

# Push To Github

将指定内容一键推送到指定 GitHub 仓库。核心逻辑由 `scripts/push_to_github.py` 实现（clone/pull → sync → commit → push），skill 层负责收集参数和确认 commit message。

## 工作流

```
Step 1: 收集参数 → Step 2: 预演（prepare）→ Step 3: 确认 commit message → Step 4: 正式推送
```

---

## Step 1: 收集参数

触发后确认两个必填参数：

1. **content**：要推送的内容路径（文件或文件夹）
2. **repo**：目标 GitHub 仓库地址（HTTPS 或 SSH）

如果用户消息中已提供，直接复述确认；如果缺失，询问补全。

示例确认格式：
```
📦 准备推送：
- 内容：C:\Users\xxx\.claude\skills\my-skill（文件夹）
- 仓库：https://github.com/user/repo
```

---

## Step 2: 预演（prepare）

运行脚本的 prepare 模式，clone 仓库并同步内容，检测变更类型（新增/更新/无变化），但**不提交不推送**：

```bash
PYTHONUTF8=1 python -X utf8 "<skill_dir>/scripts/push_to_github.py" \
  --content "<content_path>" \
  --repo "<repo_url>" \
  --prepare
```

脚本会输出：
- `[INFO] Cloning/Pulling...`
- `[OK] Synced <name> -> <path>`
- `[INFO] Change type: add/update (N file(s))` 或 `[INFO] No changes detected`

**如果输出 "No changes detected"**：内容与仓库现有版本一致，告知用户无需推送，工作流结束。

---

## Step 3: 确认 commit message

根据 Step 2 检测到的变更类型生成建议 message：
- 新增（add）：`Add <内容名称>`（如 `Add my-skill`）
- 更新（update）：`Update <内容名称>`（如 `Update my-skill`）

向用户展示并确认：

```
📝 建议 commit message: "Add my-skill"

确认使用此 message 回复"ok"，或直接发送你想要的 message。
```

用户回复"ok"或"确认"→ 使用建议 message。
用户回复其他文本 → 使用用户提供的文本作为 message。

---

## Step 4: 正式推送

用户确认后，运行完整推送（去掉 `--prepare`，加上 `--message`）：

```bash
PYTHONUTF8=1 python -X utf8 "<skill_dir>/scripts/push_to_github.py" \
  --content "<content_path>" \
  --repo "<repo_url>" \
  --message "<confirmed_message>"
```

成功输出示例：
```
[OK] Committed (add, 3 file(s)): Add my-skill
[OK] Pushed to origin/main
```

**推送成功后**，向用户报告：commit message、目标分支、变更文件数。

**如果脚本报错**：展示完整错误信息，询问用户是否重试或排查（常见问题：网络、权限、仓库地址错误）。

---

## 脚本说明

`scripts/push_to_github.py` 核心行为：

- **工作目录**：默认用持久化 temp 目录（按仓库 URL 哈希），重复推送同一仓库时复用 clone，避免每次重新下载
- **内容同步**：保留源文件/文件夹名，放到仓库根目录。文件夹同步时自动排除 `.git`、`__pycache__`、`node_modules`、`.idea`、`.vscode`、`.DS_Store` 等垃圾目录
- **变更检测**：通过 `git status --porcelain` 判断 add/update/none，避免空 commit
- **分支**：自动检测当前分支并推送到 `origin/<branch>`
- **Windows 编码**：所有 subprocess 调用强制 UTF-8 编码，避免中文/emoji 在 GBK 环境报错
- **参数 `--work-dir`**：可选，指定自定义 clone 位置（如需要推送到已存在的本地仓库时使用）

---

## 关键行为准则

1. **不跳过确认**：Step 3 的 commit message 必须由用户确认，不能自动推送
2. **复用参数**：用户消息中已提供的参数不要重复询问
3. **报告结果**：推送后必须报告 commit、分支、文件数；失败必须展示完整错误
4. **不修改内容**：skill 只负责传输，不修改用户要推送的内容本身
5. **Windows 编码**：运行脚本时必须加 `PYTHONUTF8=1` 和 `-X utf8`，否则中文路径/输出会报 GBK 错误
