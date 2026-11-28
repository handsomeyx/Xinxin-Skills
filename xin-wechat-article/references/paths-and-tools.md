# 路径与工具（公众号长文流程）

项目根：`D:\桌面\Ai副业\公众号-小红书-简历\`（2026-10-31 迁入，旧 `D:\桌面\公众号-小红书-简历` 已不存在，勿再引用）。

## 固定路径

| 用途 | 路径 |
|---|---|
| 长文正文归档 | `D:\桌面\Ai副业\公众号-小红书-简历\待发布\公众号\`，文件名 `日期-选题名.md` |
| 精品排版 HTML | 同目录同名 `.html` |
| 封面图 | `D:\桌面\Ai副业\公众号-小红书-简历\待发布\配图\cover-日期.png` |
| 小号评论 | `D:\桌面\Ai副业\公众号-小红书-简历\待发布\公众号\日期-选题名-小号评论.md`（单独文件） |
| 爆款拆解 | `D:\桌面\Ai副业\公众号-小红书-简历\知识库\爆款拆解-最新一期.md`（覆盖前先备份为 `爆款拆解-第N期-日期.md`） |
| 唯一数据与案例源 | `D:\桌面\Ai副业\公众号-小红书-简历\知识库\01-脱敏案例库.md` |
| 选题池（唯一权威源） | `D:\桌面\Ai副业\公众号-小红书-简历\知识库\选题池.md` |
| 运营数据记录 | `D:\桌面\Ai副业\公众号-小红书-简历\知识库\运营数据记录.md` |
| 项目规则库（权威） | `D:\桌面\Ai副业\公众号-小红书-简历\rules\README.md`（R01–R07） |
| 封面模板 | `C:\Users\杨鑫\WorkBuddy\2026-09-22-12-36-10\_make_cover_editorial.py`（方案A 编辑杂志感） |

## 工具脚本（用绝对路径调用，不要复制）

| 工具 | 路径 |
|---|---|
| AI 味评审 | `D:\桌面\Ai副业\公众号-小红书-简历\tools\ai-flavor-check.py` |
| 发布前质检 | `D:\桌面\Ai副业\公众号-小红书-简历\tools\preflight-check.py` |
| 发草稿箱 | `D:\桌面\Ai副业\公众号-小红书-简历\tools\publish-draft.py` |
| 公众号搜索 | `C:\Users\杨鑫\WorkBuddy\2026-09-22-12-36-10\.workbuddy\skills\wechat-article-search\scripts\search_wechat.js`（NODE_PATH=`C:/Users/杨鑫/.workbuddy/binaries/node/workspace/node_modules`，node=`C:/Users/杨鑫/.workbuddy/binaries/node/versions/22.22.2-6/node.exe`，以实际存在版本为准；PowerShell 直调中文乱码，用 python subprocess 抓字节后 utf-8/gbk 双解码） |
| 小红书素材采集 | agent-browser 技能（最多探测 1 次、限时 2 分钟，失败即降级） |

## 解释器

- 常规脚本 / AI 味评审 / 质检 / publish-draft：`C:/Users/杨鑫/.workbuddy/binaries/python/versions/3.13.12/python.exe`
- Pillow 封面绘制（托管 venv）：`C:/Users/杨鑫/.workbuddy/binaries/python/envs/default/Scripts/python.exe`

## 命令模板

```bash
# AI 味评审
"C:/Users/杨鑫/.workbuddy/binaries/python/versions/3.13.12/python.exe" \
  "D:/桌面/Ai副业/公众号-小红书-简历/tools/ai-flavor-check.py" --md-file "<md 绝对路径>"

# 发布前质检
"C:/Users/杨鑫/.workbuddy/binaries/python/versions/3.13.12/python.exe" \
  "D:/桌面/Ai副业/公众号-小红书-简历/tools/preflight-check.py" --title "<最终标题>" --html-file "<HTML 绝对路径>"

# 发草稿箱（本机 bash 缺 curl/jq，禁止 bash 版发布脚本）
"C:/Users/杨鑫/.workbuddy/binaries/python/versions/3.13.12/python.exe" \
  "D:/桌面/Ai副业/公众号-小红书-简历/tools/publish-draft.py" --title "<最终标题>" \
  --digest "<一句话摘要>" --html-file "<HTML 绝对路径>" --cover "<封面绝对路径>" --author "不懂求职的阿鑫"
```

凭证自动读 `~/.baoyu-skills/.env`，不索取、不输出密钥，输出中不暴露 AppID/AppSecret/token。
