# 评审 / 排版 / 封面 / 质检 / 发草稿箱

## AI 味评审（第二步·附，先于排版）

```bash
"C:/Users/杨鑫/.workbuddy/binaries/python/versions/3.13.12/python.exe" \
  "D:/桌面/Ai副业/公众号-小红书-简历/tools/ai-flavor-check.py" --md-file "<md 绝对路径>"
```
- score ≥85 → 通过；
- 70–84 → 按 hits 降味后复扫，最多 2 轮；
- <70 → 必须重写段落再扫（与质检共享 2 轮上限，仍 <70 停止发布、保留本地文件并汇报）。

## 精品排版（第三步，严格按 R01）

转内联样式 HTML：
- 全部内联样式，不用 `<style>` 标签；
- 严禁 `<ol>/<ul>/<li>` 原生列表（微信渲染错乱且后台无法修复）——分点一律用 `<p>` 段落 + 加粗文字序号；
- 块级标签内容写在同一行；浅色底、正文 `#333`、行高 1.8；小标题下边框；重点词加粗；可用浅灰引用块；
- **可截图件单独成块**：话术模板/清单用浅底引用块（浅灰或浅黄底）承载、前后各留一行空段；对照表可用两列 `<p>` 或浅底块并列，**不得用 `<table>`**（微信编辑器兼容性差）；
- 图片只能用 mmbiz.qpic.cn 域名；HTML 不得含 token、本地路径、脚本名；UTF-8；
- 自查：无 `<ol/<ul/<li`，无 `<style/<script/<iframe`，无 `<table`。

## 封面图（第四步）

2.35:1（1080×460）。复制 `C:\Users\杨鑫\WorkBuddy\2026-09-22-12-36-10\_make_cover_editorial.py`（方案A 编辑杂志感，2026-11-24 用户看过试水样张后正式拍板）为 `_make_cover_YYYYMMDD.py`，**只改顶部 CONFIG**：
- `category`：简历优化 / 面试准备 / 求职干货 等；
- `title`：本篇主标题（最多 2 行，超长自动缩字号）；
- `highlight`：标题里要标红的短语；
- `issue`：期号，不需要设 `""`；
- `account`：已默认「不懂求职的阿鑫」，不要改成占位名。

右侧辅助图形按分类自动切换：面试→对话框，规划/选择/职业→路径，其他→文档轮廓。模板自带长标题自动缩字号、不溢出检查、字体降级。
存 `待发布\配图\cover-日期.png`。封面文案优先套标题公式（焦虑场景 + 数字 + 动作）；**封面每个数字必须与正文原句一致**（历史教训：第 33 期封面写「投了40家」正文却是「投到第四十天」，被迫重做）。
**禁止**：改回 `_make_cover_style_goucheng.py`（新构成主义，用户已否）、`_make_cover_20260926.py` 等旧深绿模板，或自己另写配色。失败不中断，提醒用户替换。

## 发布前合规质检（第五步）

```bash
"C:/Users/杨鑫/.workbuddy/binaries/python/versions/3.13.12/python.exe" \
  "D:/桌面/Ai副业/公众号-小红书-简历/tools/preflight-check.py" --title "<最终标题>" --html-file "<HTML 绝对路径>"
```
- ok=true → 继续；
- ok=false 有 blocking → 修正后重检，最多 2 轮，仍不通过则停止发布并汇报未通过项；
- warnings 不阻断但必须原样列入汇报。

## 发草稿箱（第六步，本机 bash 缺 curl/jq，禁止 bash 版脚本）

```bash
"C:/Users/杨鑫/.workbuddy/binaries/python/versions/3.13.12/python.exe" \
  "D:/桌面/Ai副业/公众号-小红书-简历/tools/publish-draft.py" --title "<最终标题>" \
  --digest "<一句话摘要>" --html-file "<HTML 绝对路径>" --cover "<封面绝对路径>" --author "不懂求职的阿鑫"
```
凭证自动读 `~/.baoyu-skills/.env`，不索取不输出密钥。
- ok=true → 记录 media_id；
- errcode=40164 → 汇报 outbound_ip（**以 errmsg 内的 IPv4 为准**），提示到 mp.weixin.qq.com → 设置与开发 → 基本配置 → IP 白名单添加后重跑（1–2 分钟生效，勿反复排查；同一时段不要连试 6 次）；
- 其他 ok=false → 汇报 errcode/errmsg，保留产物说明可人工发布；
- cover_status=uploaded_default → 提醒用户后台手动替换封面；
- 替换旧草稿：先发新草稿拿到新 media_id，再 `--delete` 删旧，顺序不能反；
- **硬约束：只创建草稿，绝不调用群发或发布接口**。
