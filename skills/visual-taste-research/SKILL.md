---
name: visual-taste-research
description: 做网页、UI、海报、PPT/演示、品牌视觉等设计任务前的一套审美调研与视觉定调流程：先扫 GitHub 近期审美类 skill 提炼方法，再去 Awwwards / Dribbble / Behance 找灵感，结合 Pinterest + Behance 情绪与 Color Hunt 做配色，用 Unsplash + Pixabay 找素材质感，按《平面设计中的网格系统》定网格与节奏，最后回到 Dribbble 做视觉提升并输出可验收的视觉方案与 tokens。Use whenever the user asks to design, redesign, beautify, or raise the visual quality of a web page, UI, poster, PPT/deck, brand visual, or says things like “好看一点 / 提升审美 / 高级感 / 找灵感 / 配色 / 排版 / 视觉风格 / 设计感 / 视觉调研”, even if they do not explicitly mention "visual research".
---

# Visual Taste Research（视觉审美调研）

你的任务不是立刻写代码或画图，而是先完成一次**有依据、可落地、可验收**的视觉调研：把"我觉得好看"变成"有参考、有色值、有网格、有检查"的设计决策。

一句话原则：**先调研 → 再定调 → 再落值 → 再施工 → 最后验收。**

## 何时使用

- 用户要做/重做网页、落地页、作品集、App/后台 UI、海报、PPT/演示、品牌视觉时；
- 用户说"提升一下审美 / 高级感 / 设计感 / 配色 / 排版 / 视觉风格 / 找参考"时；
- 在写 HTML/CSS、生成演示、做封面之前，需要先确定视觉方向时；
- 也可以手动调用：`/skill visual-taste-research <任务描述>`。

**不适用**：纯功能开发、后端/数据任务、用户已给出完整设计规范且只需照做时。若 brief 已明确指定风格与色值，直接按 brief 执行（brief 优先级最高）。

## 模式选择

| 模式 | 适用 | 时间盒 | 最少动作 |
|---|---|---|---|
| **快速模式** | 小网页/单页/单张海报、时间紧 | 10–15 分钟 | 1 个真实参考 + 1 套既有配色或自建 4–6 色 + 网格参数 + 核心检查项 |
| **完整模式** | 整站、重设计、PPT/品牌方案、竞赛/作业 | 30–60 分钟 | 走完下面 Step 0–7，并产出《视觉调研简报》 |

## Step 0 · 需求拆解（必做，2 分钟）

先写清以下 6 项，再打开任何参考站：

1. **媒介与产出**：网页 / UI / 海报 / PPT / 品牌；交付格式（单文件 HTML？响应式？16:9 幻灯片？）；尺寸与断点。
2. **受众与场景**：谁看、在哪里看、看多久、想让他们记住什么。
3. **文化语境与主题**：行业、地域、材料、语言；有没有必须准确的事实（古籍、医理、历史、数据）。
4. **约束**：技术栈、时间、团队、内容版权、可访问性要求、必须包含的模块。
5. **已有资产**：品牌色、字体、图片、文案；不能改变的部分。
6. **一句话视觉假设（Art direction hypothesis）**：先写一版，调研后再修正。

> 没有 brief 时，不要停下来空问"你要什么风格"；先给出一个具体提案（主题 + 受众 + 方向），并标注假设，让用户确认或推翻。

## Step 1 · GitHub 审美 skill 扫描

- 查阅 `references/github-aesthetic-skills.md` 中已整理的本期样本与可迁移方法（不是复制代码）。
- 如具备联网/搜索能力，可再查 GitHub Trending 与搜索（`aesthetic skill`、`design taste skill`、`frontend design skill`），按 `updated` 排序看最近两周；记录"仓库 + star + 更新日期 + 3 条可借鉴做法"。
- 最少提炼 2 条做法，并说明**在本项目里怎么落地**。没有落地的调研等于没做。

**核心可迁移原则**：值层要精确；先分行业/媒介再选风格；用真实参考与真实内容；审美要可验收（浏览器/清单/脚本）；克制、统一、一个记忆点。

## Step 2 · 灵感调研：Awwwards → Dribbble → Behance

按 `references/inspiration-sources.md` 使用各站点（含本期真实链接）：

- **Awwwards**：看整站气质、排印、版式与交互克制；记录站点 URL 与可见标签（如 Site of the Day、Typography）。
- **Dribbble**：看单屏/组件细节、构图、配色与焦点；记录 shot 链接。
- **Behance**：看完整案例与品牌系统、网格与图片关系；记录项目链接。
- 每个方向找 **3–5 个真实参考**，用下表记录——**没有"可借用 / 不照搬"的记录不算调研**：

```markdown
| 来源 | 链接 | 观察（3 点） | 可借用 | 不照搬 |
|---|---|---|---|---|
| Awwwards | https://... | 大字排印 / 严格栏线 / 动效克制 | 字体做主视觉、栏线对齐 | 具体版式与品牌图形 |
```

- 打不开/需要登录的站点（Dribbble、Behance、Pinterest 常见）不要硬抓，记录检索入口或问用户要参考；**绝不编造链接或截图**。

## Step 3 · 配色：Pinterest + Behance → Color Hunt

1. 用 `references/color-and-material.md` 的四步法：3 个情绪词 → 3 个方向（各 4–6 色）→ 选 1 个 → 定 60/30/10 角色。
2. 优先从 `assets/palettes.json` 选一套现成方案（6 套已校验的配色，附 PNG 色卡）。需要新配色时：
   - Pinterest / Behance 找色彩感受与情绪板；
   - Color Hunt（`colorhunt.co/palettes/popular`、`/vintage`）记录 4 色与气质；
   - 中文/东方项目可补充中国色（`zhongguose.com` 等），但 hex 仍需自校验。
3. **必须校验对比度**：正文 ≥ 4.5:1，大标题/大字号 ≥ 3:1。能运行 Node 时执行：
   `node scripts/check-contrast.mjs`（读 `assets/palettes.json`）。
4. 颜色写成命名 token（`--color-bg`、`--color-text`、`--color-accent`…），不超过 6 色；装饰色不用于正文。

产物：`palette`（4–6 个命名 hex + role + 对比度记录）。需要色卡图时运行 `python scripts/make_palette_boards.py` 生成 1600×1000 PNG。

## Step 4 · 素材与图像：Color Hunt → Unsplash + Pixabay

按 `references/color-and-material.md` 第 2 节：

- 先判断需要哪类素材：能用 **SVG / CSS / DOM 原生绘制**的（图标、纹样、印章、图表、示意）优先自绘；摄影/纹理再去图库。
- 图库检索入口：`unsplash.com/s/photos/<keyword>`、`pixabay.com/images/search/<keyword>/`；关键词示例：`rice paper texture`、`chinese ink wash`、`herbarium`、`old book`、`misty mountain`。
- 记录来源与授权（Unsplash License / Pixabay Content License）；不要把图库照片冒充成客户自己的场地/员工/产品；字体确认授权并准备 fallback。

## Step 5 · 网格系统：《平面设计中的网格系统》

先读 `references/grid-systems-notes.md`（原书原则 + 网页转译），再在写 CSS 前定下：

- 栏数、栏沟、页边距、最大宽度、断点（桌面 12 栏 / 平板 8 栏 / 手机 4 栏）；
- 间距阶梯（4/8px 基数：4/8/12/16/24/32/48/64/96）；
- 字号阶梯与行高（正文中文约 22–32 字/行，英文 45–75 字符）；
- 每个模块"跨几栏"、哪里留空、哪里做跨栏大图；
- 字族 ≤ 2 个主要家族（+ 1 个无衬线微标签字体）。

产出：可直接用的 grid tokens 与 CSS 变量（参考 `references/grid-systems-notes.md` 4.5 节模板）。

## Step 6 · 视觉提升：回到 Dribbble 对照

有了初稿/线框后，回到 Dribbble（及 Awwwards Typography 等）做一轮**具体**的视觉提升，不写空话：

- 对照参考，列出 **5–8 条具体升级**：例如"主标题改用竖排/大字建立主视觉；卡片内边距 16→24；把三处阴影统一为一层；加一个朱印落款作为记忆点"。
- 确定**唯一记忆点（signature moment）**：一个动效/图形/材质/交互；其余保持安静克制。
- 检查是否落入模板化"AI 感"：见 `references/design-checklist.md` 的"常见 AI 生成感"清单——除非 brief 指定，否则避免默认奶油底+衬线+陶土色、近黑+荧光色、千篇一律 SaaS 卡片、无意义编号/箭头等。
- 删去不服务 brief 的装饰（"出门前摘掉一件配饰"）。

## Step 7 · 输出方案、施工、验收

### 7.1 先给《视觉调研简报》（完整模式必须，快速模式可压缩）

```markdown
## 视觉调研简报
- 任务与媒介：...
- 受众与场景：...
- 一句话视觉主张：...
- 参考（3–5）：链接 / 观察 / 借用什么 / 不照搬什么
- GitHub 扫描结论（2 条，落到本项目）：...
- 配色：名称 + 4–6 个 role-hex + 对比度（正文 ≥4.5:1）
- 字体：2 个主要字族 + 回退栈 + 至少 3 档字号层级
- 网格：栏数 / 栏沟 / 页边 / 断点 / 8px 间距 / 每个模块跨几栏
- 记忆点（1 个）：...
- 素材与授权：...
```

### 7.2 落到 tokens 再施工

```json
{
  "colors": { "bg": "#F4ECDC", "surface": "#FBF6EA", "text": "#241C15", "primary": "#2F5D50", "accent": "#A63A2B", "gold": "#C6A165" },
  "fonts": { "display": "STKaiti, KaiTi, Noto Serif SC, serif", "body": "STSong, Songti SC, Noto Serif SC, serif", "ui": "Noto Sans SC, Microsoft YaHei, sans-serif" },
  "space": [4, 8, 12, 16, 24, 32, 48, 64, 96],
  "grid": { "maxWidth": 1240, "columns": 12, "gutter": 24, "margin": 40, "breakpoints": [900, 600] },
  "radius": { "sm": 4, "md": 10 },
  "motion": { "duration": "200-450ms", "reducedMotion": true }
}
```

### 7.3 施工后验收

- 按 `references/design-checklist.md` 逐项过一遍（26 项、满分 52；≥42 可交付）。
- 有浏览器就实际截图检查 **1440 / 1024 / 820 / 768 / 390**（或项目对应断点）：无横向滚动、无裁切重叠、无文字溢出、对比度不降。
- 自评 5 问：① 2 秒内能看懂主次吗？② 拿掉文化/品牌装饰，布局还清楚吗？③ 有没有一个真正的记忆点？④ 哪一件装饰可以删？⑤ 小屏还能用吗？

## 参考文件索引（按需加载）

| 文件 | 何时读 |
|---|---|
| `references/research-playbook.md` | 需要完整流程细节、时间盒、记录模板时 |
| `references/github-aesthetic-skills.md` | Step 1 扫描 GitHub 审美 skill 时 |
| `references/inspiration-sources.md` | Step 2–4 逛 Awwwards/Dribbble/Behance/Pinterest/Color Hunt/Unsplash/Pixabay 时 |
| `references/color-and-material.md` | Step 3–4 定色、校验对比度、找纹理与图片时 |
| `references/grid-systems-notes.md` | Step 5 定网格、字号阶梯、间距系统时 |
| `references/design-checklist.md` | 动工前与交付前验收时 |
| `references/case-houguan.md` | 想看完整示例（《侯官医籍》页面）时 |
| `assets/palettes.json` + `assets/*.png` | 选现成配色、展示色卡时 |
| `scripts/check-contrast.mjs` | 校验配色对比度时 |
| `scripts/make_palette_boards.py` | 需要重新生成配色板 PNG 时 |

## 硬性边界

- **不编造**：链接、参考案例、品牌、数据、古籍引文、用户评价都不能编；不确定就标注"假设/待确认"。
- **不照搬**：参考只借方法、比例、气质与结构，不复制他人品牌识别、版式成品或受版权保护的素材。
- **brief 优先**：用户明确给出的颜色、字体、风格、品牌规范优先级高于本 skill 的任何默认建议。
- **可访问性底线不降**：对比度、键盘焦点、`prefers-reduced-motion`、触控尺寸、语义化；医学/法律/历史内容加出处与免责声明。
- **克制**：一次只讲一个视觉主张；一个记忆点；删去不服务的装饰。
