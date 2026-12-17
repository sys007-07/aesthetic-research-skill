# GitHub 审美类 Skill 调研

> 调研日期：2026-12-17。Star 数与更新时间来自 GitHub API 当日返回值，仅代表当时状态。
> 这里记录的是**可迁移的方法**，不是复制某个仓库的代码或品牌素材。

## 1. 本期样本

| 项目 | 定位 | Stars（2026-12-17） | 最近更新 | 许可 | 最值得借鉴 |
|---|---|---:|---|---|---|
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 跨平台 UI/UX 设计智能 skill：可检索的风格、配色、字体、图表、技术栈与 UX 规则库 | 164,848 | 2026-12-17 | MIT | 把"审美"做成**可查询的结构化知识**（行业规则 + 反模式 + token 导出），并覆盖可访问性、RTL、长文本等生产问题 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 让编码 Agent 做出接近 figma.com / x.ai 水准公司网站的 taste skill（tasteskill 2.5.1） | 130,234 | 2026-12-17 | MIT | **按行业分型**、一屏一节、只使用真实内容与真实照片、限制特效强度、**浏览器多断点实测 + finish gate** |
| [anthropics/skills — frontend-design](https://github.com/anthropics/skills) | Anthropic 官方示例 skill：以"设计总监"视角做有观点的前端设计 | 官方示例库 | — | 见仓库 | 先做设计计划并对照 brief 复审；最多 1–2 个字族；视觉结构编码信息而非装饰；识别并避免"AI 生成感"；完成后自我批评 |
| [esyion/china-color-palette](https://github.com/esyion/china-color-palette) | 中国传统色配色 skill：526 色真实色库 + 确定性脚本生成方案 | 17 | 2026-10-20 | MIT（色库数据授权随原站） | **色值/CMYK/对比度/面积占比由脚本算，不靠模型估色**；按媒介控制底/主/辅/点缀比例；WCAG AA 检查；文献色名落地表 |
| [changemaner/design-taste-frontend](https://github.com/changemaner/design-taste-frontend) | 反 AI-slop 的通用前端设计 + deck 模式 skill，含 30 套真实品牌素材库 | 23 | 2026-09-09 | MIT（品牌素材仅作风格参考，不随 MIT 分发） | **值层 1:1 兑现**（真实设计系统代替模型现场编数值）；渐进披露（大 SKILL.md 拆到 reference/）；42 项 pre-flight 静态检查 |

> 说明：Star 数不代表质量高低，这里同时保留小体量但方法清晰的仓库（china-color-palette、design-taste-frontend）作为互补样本。

## 2. 五个可迁移结论

### 结论 A：值层要精确，不要让模型"凭感觉"编数值
- design-taste-frontend 的做法是把每个风格拆成 `DESIGN.md` / `tokens.json` / `variables.css` / `theme.css`，要求**值层 1:1 兑现**。
- china-color-palette 的做法是颜色由脚本检索、换算、校验，而不是模型心算。
- 对我们的要求：任何视觉方案都必须落到**命名的 hex、字号阶梯、间距阶梯、网格参数**，并写进 tokens；禁止只写"高级感、莫兰迪色、留白多一点"。

### 结论 B：先分型，再选风格
- taste-skill 先判断行业（software / gaming / tech / product / service / place）再规划页面，且明确不同行业能用什么效果。
- ui-ux-pro-max 用 194 条行业规则过滤"不适合这个行业的风格"。
- 对我们的要求：调研前先写清媒介（网页/UI/海报/PPT）、受众、文化语境与约束，再决定参考与风格；同一个视觉方案不能"一套模板通吃"。

### 结论 C：真实参考 + 真实内容 > 模型自创占位
- taste-skill 强调平实文案、真实照片、真实产品 UI，禁止把图库照片冒充成客户自己的场地/员工/产品。
- frontend-design 要求视觉选择来自行业、材料与语言习惯，先确认主题再动手。
- 对我们的要求：每个方向至少 3 个真实参考链接（写明借什么、不照搬什么）；示例内容用真实文案与真实数据，不编造引用、案例、指标。

### 结论 D：审美必须可验收
- taste-skill 在 1440 / 1024 / 820 / 768 / 390 下用浏览器实测，有 finish gate，最多 3 轮修复。
- ui-ux-pro-max 把"无 emoji 图标、可点击处手型光标、键盘可达、文本不裁切"等写成交付前检查项。
- design-taste-frontend 把检查脚本化（42 项 pre-flight）。
- 对我们的要求：设计完成后必须按清单验收；有浏览器就截图自检，没有就逐项走 `design-checklist.md`；对比度用 `scripts/check-contrast.mjs` 这类可复算的方式检查。

### 结论 E：克制、统一、一个记忆点
- taste-skill：每个页面有 hero 入场再加 1–2 个"时刻"，微交互保持安静；效果按行业受限。
- frontend-design：把大胆集中在一个地方，其余安静克制；删去不服务 brief 的装饰；一套体系用到底。
- 对我们的要求：一次只讲一个视觉主张；先确定**唯一记忆点**（signature moment），其余元素服务于它；不堆特效、不混风格。

## 3. 与本 skill 的关系

| 现成 skill 的强项 | `visual-taste-research` 的补充 |
|---|---|
| 内置大量风格/品牌/配色数据库 | 不内置海量素材，而是教 Agent **如何现场调研**（GitHub 热榜 → 灵感站 → 配色 → 素材 → 视觉提升 → 网格系统） |
| 偏"施工规范 + 工程化 QA" | 偏"**开工前的审美调研与方向定调**"，可与 taste-skill / ui-ux-pro-max 叠加使用 |
| 以英文/现代网页为主 | 补充中文语境与东方视觉（宣纸、传统色、竖排、印章、水墨）的配色与案例 |
| 多数直接给规则，不解释来源 | 每个结论附来源链接、调研日期与适用边界 |

## 4. 参考链接

- https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- https://github.com/Leonxlnx/taste-skill
- https://github.com/anthropics/skills
- https://github.com/esyion/china-color-palette
- https://github.com/changemaner/design-taste-frontend
- GitHub API（仓库元数据）：`https://api.github.com/repos/<owner>/<repo>`
