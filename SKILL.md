---
name: wewrite-gzh-bridge
description: 微信公众号内容生产管线。当用户要写公众号文章、做排版美化、生成可直接粘贴进公众号的精美 HTML，或想按一句话风格描述/一张参考图打造并存储专属排版主题时，应使用本 skill。它把「wewrite 写内容 → gzh-design 做排版」两段式流程固化为单一入口，交付有质量把关的成稿与高颜值、不掉格式的排版成品；内置 6 套主题并可按描述或参考图持续生成新主题复用。
agent_created: true
---

# 公众号生产管线

## 它能产出什么

本 skill 把一个主题变成可直接发布的公众号成品，交付三样东西：

1. **一篇有质量的成稿** — 走选题 → 写作 → 五项审稿 → 打分，事实主张有来源或明确标注为观点，不编造、不糊弄。
2. **可持续生长的主题库** — 内置 6 套主题（摸鱼绿 / 红白 / 石墨极简 / 留白禅意 / 摸鱼票据 / 橄榄手记）开箱即用；更可按一句风格描述或一张参考图生成**专属主题**并存进主题库，之后点名即可复用，6 套只是起点不是上限。排版默认出两版对比供用户挑选。
3. **可一键复制的 HTML** — 样式全内联、文字逐字包裹，粘贴进公众号不掉格式；带「复制」按钮的预览页所见即所得。

## 核心优势

- **内容与颜值分工**：写作交给 wewrite（选题 / 审稿 / 打分成体系），排版交给 gzh-design（组件库 + 平台合规校验），各用所长。
- **质量有闸门**：成稿五项编辑判断 + 量化打分；排版必过校验，0 错误 0 警告才交付。
- **装饰开箱即用**：图片容器 / 待补配图占位、背景卡片、emoji 标签、编号章节、金句高亮等组件齐全；规避公众号常见掉格式与渐变失效问题。
- **主题不设限**：6 套内置主题之外，一句风格描述或一张参考图即可生成整套专属主题（配色 / 版式 / 装饰 / 组件族）并登记复用，风格库越用越贴合用户，不被预设框死。
- **稳定一致**：风格与流程固化成技能，不同文章、不同任务走同一套标准，产出稳定。

## 何时用本 skill

- 用户说"写篇公众号文章 / 做排版 / 美化排版 / 生成封面内文" → 走「完整管线」，交付成稿 + 排版成品（默认两版对比）。
- 用户只说"把这篇文章排个版 / 换个主题 / emoji 再多一点" → 只走「排版管线」。
- 用户说"按 XX 风格造一套专属主题 / 照这张图做一套排版主题 / 我想要全新风格" → 走「主题生成流程」（见下方「排版阶段的按需分支：主题生成」），生成预览 → 确认 → 转标准主题库登记，之后可直接点名复用。
- 用户给出主题但要求轻快产出 → 走内容段简化流程，仍保留审稿与来源红线。

## 完整流程

### 阶段一：内容（wewrite）

遵循 `references/pipeline.md` 的 wewrite 章节。核心顺序：

1. 确认风格配置 `~/.wewrite/style.yaml` 存在（首次可用 `style.example.yaml` 复制）。
2. `python -m wewrite run start --topic "..." --mode draft --visual-mode none` 建立任务。
3. 记录来源账本 `sources add --status verified`（每个事实主张都要有来源或标注为观点）。
4. 写 `brief.yaml`（任务书）→ `claims.yaml`（主张清单）→ `draft.md`（初稿）。
5. 按 review 五项标准（准确 / 观点 / 有用 / 合声 / 好读）审稿，`content-eval` 生成报告，确认 `publishable=true`。
6. `python -m wewrite score <article.md> --verbose` 打分；`run finish` 封存。
7. 产出成稿 `article.md`（纯文本），复制一份到工作区供排版。

**内容红线**：不编造亲历体验，数字 / 评分须来自已核查来源或明确标注为推断。

### 阶段二：排版（gzh-design-skill）

遵循 `references/pipeline.md` 的 gzh-design 章节。核心顺序：

1. 读 gzh-design 的 `references/theme-index.md` 确认主题标识。
2. **从组件库取组件装配 HTML，不可手写样式**：主题专属库 + `common-components.md`。
3. 主题从 theme-index 的 6 套中按题材选择（或走主题生成器自定义）；用户未指定时，默认出 `graphite-minimal`（石墨极简，留白克制）与 `moyu-green`（摸鱼绿，emoji 丰富、信息密度高）两版对比让用户选。
4. 覆盖三类装饰：**图片容器 + 待补配图占位块**（无真实图片时禁止编造图床链接）、**背景处理**（浅底卡片 / 灰阶容器，规避渐变）、**emoji 装饰**（摸鱼绿版自带 📦👉🕳✦）。
5. 必跑 `scripts/validate_gzh_html.py <file>`，做到 **0 ERROR + 0 WARNING**（半角标点、渐变都要修）。
6. 跑 `scripts/wrap_preview.py <file>` 生成带「复制」按钮的预览页，用 `present_files` 呈现供对比。

**平台红线**：样式全内联、所有文字 `<span leaf="">` 包裹、禁 style/script/div/class/id/position/grid、禁渐变（触发 darkmode-no-gradient 警告）。

### 排版阶段的按需分支：主题生成

内置 6 套之外，用户要全新风格时按 gzh-design 的 `references/theme-generator.md` 走：

1. **收集偏好**：一句风格描述或一张参考图即可（必填其一）；名称、配色、字体、圆角等留空则自动推导，一次问全不逐字段追问。
2. **生成预览**：产出整套 Block 区块库预览 HTML（`assets/theme-previews/{id}.html`），让用户一次看清整套风格再确认/调整。
3. **转标准库并登记**：补 `<span leaf="">`、精简为 20~35 个核心组件、写全五个章节、登记进 `theme-index.md`，跑 `component_lint.py` 到 0 ERROR。
4. **交付复用**：告知主题名 + ID，之后用户说「用 XX 主题排版」即可直接调用。主题可随时改、可删。

要点：骨架由描述/参考图推导，不套现成模板换皮；参考图只取风格不复制图文；占位文案保持示意性，不写真实业务内容。

## 依赖

本 skill 是编排层，不打包第三方代码，运行时依赖两个工具：wewrite（MIT，内容管线与 CLI）与 gzh-design-skill（AGPL-3.0，排版与校验）。主流 Agent 通常会自动处理依赖安装；若遇下载或安装障碍，先排查路径与网络通道，不要直接判定工具不可用——通用做法见 `references/environment.md`。

## 资源

- `references/pipeline.md` — 两段式管线的详细命令、目录约定、组件配方。
- `references/environment.md` — 受限网络下的可靠通道参考（按需查阅）。
- `scripts/fetch_github_files.py` — 通用 GitHub 仓库批量下载器。
- `scripts/install.sh` — 一键安装脚本。
- `README.md` / `LICENSE` / `THIRD_PARTY_NOTICES.md` — 项目门面、许可证与第三方声明。

## 许可证

本仓库原创部分（流程手册、管线参考文档、辅助脚本）采用 MIT 许可证，见 `LICENSE`。

本 skill 编排但不打包第三方工具：wewrite 为 MIT，gzh-design-skill 为 AGPL-3.0。因只引用其代码、不复制分发，本仓库保持独立授权；署名与许可详情见 `THIRD_PARTY_NOTICES.md`。若日后把依赖工具代码打包进本仓库，需注意 AGPL-3.0 的开源义务。
