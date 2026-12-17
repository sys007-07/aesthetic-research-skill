# aesthetic-research-skill

**visual-taste-research** —— 在做网页、UI、海报、PPT 之前，先走一遍「审美调研 → 定调 → 落值 → 施工 → 验收」的 Agent Skill。

> 把“我觉得这样好看”变成：有参考、有色值、有网格、有检查、有记忆点。

![六套配色总览](skills/visual-taste-research/assets/palette-overview.png)

## 这是什么

一个可复用的 **Agent Skill**（兼容 ZCode / Claude Code / Cursor 等支持 `SKILL.md` 的客户端），它把下面这条视觉调研流程固化下来，并附带本次调研的链接、配色、读书笔记与检查清单：

```
需求拆解
  → ① GitHub 热榜/搜索：看近期审美类 skill 的方法
  → ② 灵感调研：Awwwards → Dribbble → Behance
  → ③ 配色：Pinterest + Behance 情绪 → Color Hunt（+ 中国传统色）
  → ④ 素材：Color Hunt 色卡 → Unsplash + Pixabay 纹理与摄影
  → ⑤ 视觉提升：回到 Dribbble 对照打磨
  → ⑥ 网格系统：《平面设计中的网格系统》→ 12 栏 / 8px 间距 / 基线节奏
  → 输出《视觉调研简报》+ tokens + 施工 + 验收清单
```

**适用场景**：网页 / 落地页 / 作品集 / UI / 海报 / PPT 演示 / 品牌视觉的设计与重设计。
**触发方式**：做视觉设计任务时自动触发；也可以手动 `/skill visual-taste-research <任务>`。

## 仓库内容

```
aesthetic-research-skill/
├── README.md
├── LICENSE
└── skills/
    └── visual-taste-research/
        ├── SKILL.md                     # skill 主文件（触发条件 + Step 0–7 工作流）
        ├── references/
        │   ├── research-playbook.md      # 完整操作手册（时间盒、记录模板）
        │   ├── github-aesthetic-skills.md# GitHub 审美 skill 调研（5 个样本 + 5 条结论）
        │   ├── inspiration-sources.md    # Awwwards/Dribbble/Behance/Pinterest/Color Hunt/Unsplash/Pixabay 用法与链接
        │   ├── color-and-material.md     # 配色四步法、对比度、素材与授权
        │   ├── grid-systems-notes.md     # 《平面设计中的网格系统》原创笔记 + 网页 12 栏规范
        │   ├── design-checklist.md       # 26 项验收清单 + 评分表 + 反 AI-slop 清单
        │   └── case-houguan.md           # 示例：用本流程做《侯官医籍》互动长卷
        ├── assets/
        │   ├── palettes.json             # 6 套配色（role + hex + 对比度记录）
        │   ├── palette-overview.png      # 总览图
        │   └── palette-01..06-*.png      # 6 张 1600×1000 配色板
        └── scripts/
            ├── check-contrast.mjs        # WCAG 对比度检查（零依赖，Node 18+）
            └── make_palette_boards.py    # 由 palettes.json 重新生成配色板 PNG（Pillow）
```

## 安装

### 方式一：手动复制到 skills 目录（推荐，所有客户端通用）

```bash
git clone https://github.com/sys007-07/aesthetic-research-skill.git
mkdir -p ~/.agents/skills
cp -r aesthetic-research-skill/skills/visual-taste-research ~/.agents/skills/visual-taste-research
```

Windows PowerShell：

```powershell
git clone https://github.com/sys007-07/aesthetic-research-skill.git
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse .\aesthetic-research-skill\skills\visual-taste-research "$HOME\.agents\skills\visual-taste-research"
```

也可放到项目级目录 `<project>/.agents/skills/visual-taste-research/`（仅该项目可用），或 `<project>/.zcode/skills/visual-taste-research/`（ZCode 优先级更高）。

### 方式二：用 skills CLI（如你的环境支持）

```bash
npx skills add sys007-07/aesthetic-research-skill --skill visual-taste-research
```

### 方式三：直接运行仓库里的 skill

把 `skills/visual-taste-research/` 整个目录交给支持 Agent Skill 的工具，或直接把 `SKILL.md` 与 `references/` 作为上下文注入。

## 怎么用

自动触发（无需特意点名）：

- “帮我做一个古籍主题的落地页，要求高级一点”
- “把这份 PPT 重新设计一下，现在太像模板了”
- “这个网页不好看，帮我提升审美，给几个方向”
- “给海报做一套配色和版式方案”

手动调用：

```
/skill visual-taste-research 给「侯官医籍」互动长卷做视觉调研与定调
```

Skill 会先输出一份《视觉调研简报》（参考链接、配色、字体、网格、记忆点、素材来源），再进入施工，并用 26 项清单验收。完整模式与快速模式的差别见 `SKILL.md`。

## 本期调研摘要（2026-12-17）

### GitHub 审美类 skill（详情见 [github-aesthetic-skills.md](skills/visual-taste-research/references/github-aesthetic-skills.md)）

| 仓库 | Stars（2026-12-17） | 可借鉴 |
|---|---:|---|
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 130,234 | 按行业分型、真实内容/照片、浏览器多断点 QA gate、克制动效 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 164,848 | 可检索风格/配色/字体规则库、行业规则、反模式、token 导出 |
| [anthropics/skills](https://github.com/anthropics/skills)（frontend-design） | 官方示例库 | 设计计划→复审→构建→批评；最多 1–2 字族；视觉结构编码信息；反 AI 感 |
| [esyion/china-color-palette](https://github.com/esyion/china-color-palette) | 17 | 526 中国传统色，脚本算色值/对比度/面积占比；WCAG AA 校验 |
| [changemaner/design-taste-frontend](https://github.com/changemaner/design-taste-frontend) | 23 | 值层 1:1 兑现、渐进披露、42 项 pre-flight 检查 |

提炼出的 5 条共性：**值层精确、先分型再选风格、真实参考与真实内容、审美可验收、克制与一个记忆点**。

### 灵感、配色与素材站

- 灵感：Awwwards（含 Typography 分类）、Dribbble、Behance
- 配色：Pinterest / Behance 情绪 → Color Hunt → 中国色（zhongguose.com 等）
- 素材：Unsplash / Pixabay；图标、纹样、印章优先自绘 SVG
- 本期实际采集的链接与用法见 [inspiration-sources.md](skills/visual-taste-research/references/inspiration-sources.md)

### 网格系统

基于约瑟夫·米勒-布罗克曼《平面设计中的网格系统》提炼的原创笔记（非原文摘录）：
12 栏 / 8 栏 / 4 栏断点、8px 间距阶梯、字号阶梯、基线节奏、跨栏变化与检查清单，见 [grid-systems-notes.md](skills/visual-taste-research/references/grid-systems-notes.md)。

## 配色库（assets/palettes.json）

![palette 1](skills/visual-taste-research/assets/palette-01-xuanzhi-ink.png)

| # | 名称 | 气质 / 适用 | 色卡文件 |
|---|---|---|---|
| 01 | 宣纸·墨绿·朱砂 | 古籍、文博、茶、东方长卷 | [palette-01-xuanzhi-ink.png](skills/visual-taste-research/assets/palette-01-xuanzhi-ink.png) |
| 02 | 宋瓷青黛 | 清雅、茶文化、图书、健康 | [palette-02-songci-qingdai.png](skills/visual-taste-research/assets/palette-02-songci-qingdai.png) |
| 03 | 朱砂夜宴 | 深色封面、展陈、夜场、节庆 | [palette-03-zhusha-yeyan.png](skills/visual-taste-research/assets/palette-03-zhusha-yeyan.png) |
| 04 | 药铺木刻 | 中医药、老字号、非遗、手作 | [palette-04-yaopu-muke.png](skills/visual-taste-research/assets/palette-04-yaopu-muke.png) |
| 05 | 靛青月白 | 学术、数据、辨证推理、知识产品 | [palette-05-dianqing-yuebai.png](skills/visual-taste-research/assets/palette-05-dianqing-yuebai.png) |
| 06 | 瑞士网格·炭黑朱红 | 作品集、PPT、现代极简、报告 | [palette-06-ruishi-grid.png](skills/visual-taste-research/assets/palette-06-ruishi-grid.png) |

每套配色都含 `role` 与对比度记录；运行检查：

```bash
node skills/visual-taste-research/scripts/check-contrast.mjs
```

重新生成色卡（需要 Pillow）：

```bash
python skills/visual-taste-research/scripts/make_palette_boards.py
```

## 示例案例

[case-houguan.md](skills/visual-taste-research/references/case-houguan.md) 记录了如何把这套流程用到《侯官医籍》互动长卷：从调研结论到「宣纸·墨绿·朱砂」配色、楷/宋字体栈、12 栏与 8px 间距、四个小游戏的记忆点（落印验伪 / 书匣三启 / 证候签入屉 / 五行节点点亮），以及自检结果。

## 声明与边界

- **调研数据**：Stars、更新时间来自 GitHub API（2026-12-17）；站点链接为当日访问/检索所得，之后可能变化。外部链接归原作者所有。
- **不照搬**：本 skill 只借方法、比例、气质与结构，不包含任何第三方品牌素材或大段版权文本；《平面设计中的网格系统》笔记为原创提炼，不含原书摘录。
- **配色**：`palettes.json` 的 hex 为原创整理的方案；中国传统色名属公有文化术语。
- **brief 优先**：用户明确指定的颜色/字体/品牌规范优先于本 skill 的任何默认值。
- **医学/历史内容**：做相关项目时请加出处与免责声明（如“文化科普，不构成诊疗建议”）。

## License

MIT © 2026 sys007-07
