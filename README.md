# Xinxin-Skills

个人 WorkBuddy Skill 合集。以「求职内容 IP」为核心，覆盖小红书笔记、公众号长文的选题 → 写作 → 排版 → 配图 → 发布 → 复盘全链路，外加通用写作、格式转换、GitHub 推送等工具型 skill。

> 每个 skill 目录都遵循 WorkBuddy 规范：根目录 `SKILL.md`（触发条件 + 执行流程），可选 `references/`（按需加载的详细规则）、`scripts/`（可执行脚本）、`assets/`（模板与素材）。

## Skill 一览

### 一、内容生产主流程

| Skill | 用途 |
|---|---|
| [`xin-wechat-article`](./xin-wechat-article/) | **公众号长文全流程**（「不懂求职的阿鑫」专用）。采集爆款素材 → 选题 → 写作 → AI 味评审 → 内联样式排版 → 封面图 → 合规质检 → 发草稿箱 → 小号评论 → 归档 → 汇报。内置场景优先级、可截图件、标题公式等硬指标；只发草稿箱，绝不群发。 |
| [`xin-xhs-note`](./xin-xhs-note/) | **小红书图文笔记出稿并发布**（同一账号）。选题 → 文案 → 软萌知识卡片风封面 + 内页图 → 干跑校验 → 立即发布 + 自动自评 → 回写选题池 → 汇报。内置场景优先级、系列化攒粉、违规红线与 MCP 排障；出稿即发，不刷量刷评。 |
| [`wechat-article-workflow`](./wechat-article-workflow/) | **公众号文章一站式工作流**（通用版）。从主题输入到存草稿，协调 5 个子 skill：初稿 → 公众号风格化 → 衍生选题（可选）→ 格式化 → 存草稿。每篇文章独立目录管理；配图只生成提示词，由用户自行生图。 |

### 二、写作与选题

| Skill | 用途 |
|---|---|
| [`ai-writing-assistant`](./ai-writing-assistant/) | **AI 写作助手**。提供 6 种结构化写法：对话式、大纲式、补句式、灵感生成、修订优化、素材整合。用于写社交平台文案/文章、卡壳表达、梳理思路与提升文字质量。 |
| [`blog-post-writer`](./blog-post-writer/) | **公众号风格化写作**。把零散想法或原始文章改写成公众号口吻的文章，附即梦图片生成提示词脚本。 |
| [`content-topic-generator`](./content-topic-generator/) | **选题生成器**。从文章、推文、社交内容衍生多角度选题，支持延伸、反驳、扩充、热点结合四种策略；产出 140 字完整推文选题或带大纲的公众号选题。 |

### 三、排版与发布工具

| Skill | 用途 |
|---|---|
| [`baoyu-format-markdown`](./baoyu-format-markdown/) | **Markdown 格式化**。给纯文本/ md 文件补 frontmatter、标题、摘要、小标题、加粗、列表、代码块，输出 `*-formatted.md`。 |
| [`baoyu-markdown-to-html`](./baoyu-markdown-to-html/) | **Markdown 转 HTML**。输出内联 CSS 的微信兼容主题，支持代码高亮、数学公式、PlantUML、脚注、提示框与信息图。 |
| [`baoyu-post-to-wechat`](./baoyu-post-to-wechat/) | **发布到公众号**。通过 API 或 Chrome CDP 发文（文章 / 贴图图文），支持 HTML、Markdown、纯文本输入。 |

### 四、工程工具

| Skill | 用途 |
|---|---|
| [`push-to-github`](./push-to-github/) | **一键推送到 GitHub**。给定本地内容路径 + 目标仓库地址，自动完成 clone/pull → 同步 → 生成 commit message → 确认 → commit & push。 |

## 目录约定

```
<skill-name>/
├── SKILL.md          # 必需：YAML frontmatter（name / description）+ 执行流程
├── references/       # 可选：按需加载的详细规则、口径、排障手册
├── scripts/          # 可选：可执行脚本（Python / TypeScript）
└── assets/           # 可选：模板、图片、字体等输出素材
```

## 使用方式

在 WorkBuddy 中直接说出需求即可自动触发对应 skill，例如：

- 「用 `xin-wechat-article` 写一篇公众号长文」
- 「用 `xin-xhs-note` 出一篇小红书笔记」
- 「把这篇文章转成公众号 HTML」
- 「把这些文件推送到我的 GitHub 仓库」

> 用户级 skill 安装在 `~/.workbuddy/skills/`，本仓库是其版本备份与分享副本。
