# 路径与工具（小红书笔记流程）

项目根：`D:\桌面\Ai副业\公众号-小红书-简历\`（2026-10-31 迁入，旧 `D:\桌面\公众号-小红书-简历\` 不存在）。
定时任务 cwd 曾为 `C:\Users\杨鑫\WorkBuddy\2026-09-22-12-36-10`，脚本与模板仍托管在那里，属稳定依赖，**不要复制到 skill 内**（避免版本漂移）。

## 固定路径

| 用途 | 路径 |
|---|---|
| 稿件目录 | `D:\桌面\Ai副业\公众号-小红书-简历\待发布\小红书\<YYYYMMDD>-<slug>\` |
| 封面 | 稿件目录内 `封面-1242x1656.png` |
| 内页 | 稿件目录内 `内页1-<宽>x<高>.png`（可多张：`内页*.png` 按文件名排序） |
| 文案 | 稿件目录内 `笔记文案.md` |
| 选题池（唯一权威源） | `D:\桌面\Ai副业\公众号-小红书-简历\知识库\选题池.md` |
| 脱敏案例库 | `D:\桌面\Ai副业\公众号-小红书-简历\知识库\01-脱敏案例库.md` |
| 封面风格定义（第 9 套） | `D:\桌面\Ai副业\公众号-小红书-简历\业务交付\简历模板封面10风格-20261123\保留提示词_06-09-10.md` |
| 封面模板 | `C:\Users\杨鑫\WorkBuddy\2026-09-22-12-36-10\.workbuddy\skills\xhs-auto-publish\scripts\cover_template.py`（软萌知识卡片风 + 小羊形象） |
| 发布脚本 | `C:\Users\杨鑫\WorkBuddy\2026-09-22-12-36-10\.workbuddy\skills\xhs-auto-publish\scripts\publish_and_comment.py` |
| MCP 服务启动 | `D:\桌面\Ai副业\公众号-小红书-简历\tools\xhs-mcp\启动服务.bat` |
| MCP 日志 | `D:\桌面\Ai副业\公众号-小红书-简历\tools\xhs-mcp\mcp.log` / `mcp_boot.log` |
| cookies | `D:\桌面\Ai副业\公众号-小红书-简历\tools\xhs-mcp\cookies.json` |
| 诊断模板 | `D:\桌面\Ai副业\公众号-小红书-简历\知识库\小红书冷启动诊断与封面优化方案-20260926.md` |

## 解释器与字体

- Pillow 出图 / 发布脚本：`C:/Users/杨鑫/.workbuddy/binaries/python/envs/default/Scripts/python.exe`
- 字体：`C:\Windows\Fonts\msyhbd.ttc`（粗）/ `msyh.ttc`（常规）

## 命令模板

```bash
# 干跑校验（不联网、不调 MCP）
"C:/Users/杨鑫/.workbuddy/binaries/python/envs/default/Scripts/python.exe" \
  "C:/Users/杨鑫/WorkBuddy/2026-09-22-12-36-10/.workbuddy/skills/xhs-auto-publish/scripts/publish_and_comment.py" \
  "<稿件目录绝对路径>" --dry-run

# 正式发布 + 自动自评（不传 schedule_at）
"C:/Users/杨鑫/.workbuddy/binaries/python/envs/default/Scripts/python.exe" \
  "C:/Users/杨鑫/WorkBuddy/2026-09-22-12-36-10/.workbuddy/skills/xhs-auto-publish/scripts/publish_and_comment.py" \
  "<稿件目录绝对路径>"

# 可选：只发布不发评论 / 指定封面名
  ... "<稿件目录>" --no-comment
  ... "<稿件目录>" --cover 封面B版-对比式-1242x1656.png
```

`publish_and_comment.py` 把「拉起服务 → 校验登录 → 排重 → 发布 → 自评」收在一个进程内（服务进程依附于启动它的会话，拆成多步调用第二步开始服务就没了）。默认取 `封面-1242x1656.png` + 所有 `内页*.png`。
