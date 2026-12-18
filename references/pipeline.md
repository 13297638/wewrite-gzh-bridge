# 两段式管线详细命令

## A. wewrite 内容管线

### 目录与状态

- 状态根目录：`~/.wewrite/`，含 `style.yaml`、`history.yaml`、`corpus/`、`lessons/`、`output/`、`runs/`。
- 风格配置：首次可将 `~/.workbuddy/skills/wewrite-style/style.example.yaml` 复制为 `~/.wewrite/style.yaml` 跳过交互问答。
- 每个任务一个 run，产物在 `~/.wewrite/runs/<run_id>/`。

### 标准命令序列

```bash
PYBIN="$HOME/.workbuddy/binaries/python/versions/3.13.12"
W="$PYBIN/python.exe -m wewrite"
RUN="<任务返回id>"

# 1. 建任务
$W run start --topic "文章主题" --mode draft --visual-mode none
#    → 返回 run_id

# 2. 记录来源账本（每条事实主张都要有来源）
$W sources add --run-id "$RUN" --url "URL" --title "标题" \
   --publisher "来源" --claim "这条来源支撑的主张" --status verified
$W sources list --run-id "$RUN"

# 3. 写三个文件到 runs/<run_id>/（用 Write 工具）
#    brief.yaml   — 任务书：主题、受众、框架、字数、风格人格
#    claims.yaml  — 主张清单：每条主张及其来源/观点标注
#    draft.md     — 初稿

# 4. 审稿
$W run update --run-id "$RUN" --patch '{"editorial":{...},"seo":{...}}'
$W content-eval --draft <draft.md> --final <article.md> \
   --assessment <assessment.yaml> --output <review-report.json> --json
#    → 确认 decision=pass, publishable=true

# 5. 打分 + 封存
$W score <article.md> --verbose
$W run finish --run-id "$RUN"
#    注：run show 不接受 --run-id；finish 后任务从活动列表归档属正常
```

### 审稿五项标准

准确（事实有来源）、观点（有立场非罗列）、有用（读者可行动）、合声（符合风格人格）、好读（节奏与句式）。各项达 4 分、无阻断问题即可 pass。

### 成品交接

成稿 `~/.wewrite/runs/<run_id>/article.md` 复制到工作区（如 `D:/workbuddy/.../article.md`），作为 gzh-design 的输入。

## B. gzh-design 排版管线

### 关键文件

- 主流程：`~/.workbuddy/skills/gzh-design/SKILL.md`
- 主题索引：`~/.workbuddy/skills/gzh-design/references/theme-index.md`（主题标识 = 组件库文件名去 `theme-` 与 `.md`）
- 主题组件库：`references/theme-<id>.md`
- 通用组件：`references/common-components.md`（图片 / GIF / 代码块 / 小标签）
- 内容库：theme-index 里列出的两张内容装配库
- 校验：`scripts/validate_gzh_html.py <file>`（必须 0 ERROR + 0 WARNING）
- 预览包装：`scripts/wrap_preview.py <file>`（生成带「复制」按钮的 `_预览.html`）

### 装配原则

1. **所有 HTML 必须从组件库取组件装配，不可手写样式**——组件库是唯一权威来源。
2. 全内联样式 + 所有文字 `<span leaf="">` 包裹。
3. 禁：style/script/div/class/id/position/grid；禁渐变（触发 `darkmode-no-gradient` 警告，公众号对渐变支持差）。
4. 半角标点、颜色对比、组件配方可疑处都要按校验脚本提示修正。

### 装饰三类（用户注重美观）

- **图片装饰**：用图片容器组件；无真实图片源时用「待补封面/配图」占位块，**禁止编造图床链接**。
- **背景处理**：浅底卡片 / 灰阶容器 / 主色同色系极浅背景；克制用色（主色全文 ≤5 处、灰阶承重），规避渐变。
- **emoji 装饰**：摸鱼绿主题自带 `📦 👉 🕳 ✦ ⚠️`；也可在标签 / 金句 / 关键词处手动融入。

### 主题库（6 套内置起点 + 可无限生成）

主题库不是固定的 6 套——内置 6 套是开箱即用的**起点**，还有生成器可按一句话风格描述或一张参考图造专属主题并存起来复用，主题库随用随长。

以 gzh-design 的 `theme-index.md` 为单一来源，已注册 6 套：

| 主题标识 | 中文名 | 适用场景 |
|---|---|---|
| `moyu-green` | 摸鱼绿 | 教程、测评、清单、工具盘点（卡片丰富、信息密度高，默认推荐） |
| `red-white` | 红白色系 | 深度分析、观点、力量感话题（经典编辑风） |
| `graphite-minimal` | 石墨极简风 | 设计、科技评论、专业观点、高端品牌（极简克制、留白理性） |
| `zen-whitespace` | 留白禅意风 | 禅意冥想、极简生活、深度随笔、艺术留白 |
| `moyu-ticket` | 摸鱼票据风 | 测评、工具对比、创意评测（票据视觉隐喻、星级评分） |
| `olive-journal` | 橄榄手记 | 内刊手记、深度评测、案例复盘、系统性说明文档 |

**默认策略**：用户未指定主题时，默认出 `graphite-minimal` 与 `moyu-green` 两版对比让用户选（项目偏好）；每版两个文件：`..._排版_<主题>.html`（干净正文兜底）+ `..._预览.html`（带复制按钮）。用户指定其它主题时按指定主题排。

#### 生成专属主题并复用（主题生成器）

用户说「按 XX 风格造一套主题 / 照这张图做排版主题 / 内置都不满意」时，走 `references/theme-generator.md`：

1. **收集偏好**：主题描述（或参考图）必填，其余（名称/ID、配色、字体、圆角、阴影、TAG）留空即自动推导；一次问全。参考图用 Read 读取后提取视觉特征。
2. **生成区块库预览**：用生成器提示词产出完整 Block 库 HTML，存 `assets/theme-previews/{id}.html`，让用户一次性浏览整套风格并确认/调整。
3. **转标准主题库**：补 `<span leaf="">` 包裹、从区块精简 20~35 个核心组件并编组、写全五个章节（变量表 / 组件 HTML / 文章骨架 / 类型配方 / MD→组件映射）、去 id/class、字号 ≤24px。
4. **登记 + 校验**：在 `theme-index.md` 登记一行（名称 / 主色 / 场景 TAG / 组件库文件 / 下划线 CSS），跑 `component_lint.py .` 到 0 ERROR。
5. **交付复用**：告知「主题名 + ID + 预览路径」，之后用户说「用 XX 主题排版」直接选用；可随时改 `theme-{id}.md` 或删除。

要点：骨架由输入偏好推导，不套现成主题换皮；参考图只取风格、不复刻图文；占位文案保持示意性；背景默认白/近白，仅明确要求才用深底。

### 署名占位

源文无署名时，签名区用 `{{作者名}}` 占位，交付时提醒用户替换。
