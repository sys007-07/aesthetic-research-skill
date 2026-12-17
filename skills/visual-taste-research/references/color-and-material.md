# 配色与素材研究方法

## 1. 配色：从情绪到可用的色值

### 1.1 四步法

1. **先写 3 个情绪形容词**（不是颜色名）：如"克制 / 手作 / 夜宴 / 清冷 / 温润 / 理性 / 戏剧性"。
2. **找 3 个方向，每个方向 4–6 色**：
   - 从 Pinterest / Behance 情绪板提取色彩感受；
   - 用 Color Hunt 找成组配色（记录 4 个 hex 与气质）；
   - 中文/东方项目可加中国色站（zhongguose.com 等）找有出处的色名，但 **hex 仍需自己校验**。
3. **选 1 个方向并分配角色**：
   - `background`（约 60%）：大面积底色，低饱和、不抢内容；
   - `surface`（约 20–30%）：卡片/分区/层次；
   - `text` / `primary` / `accent`（约 10%）：文字、主色、强调色；
   - `secondary` / `decorative` / `line`：辅助信息、装饰线、边框。
4. **校验对比度**：正文文字与背景 ≥ **4.5:1**（WCAG AA），大标题/大字号 ≥ **3:1**；UI 组件（输入框、按钮边框）≥ **3:1**。用 `scripts/check-contrast.mjs` 复算，不靠肉眼。

### 1.2 原则

- **一套方案不超过 6 个颜色**（不含黑白灰的透明叠层）。色越多越难统一。
- **高饱和色只做小面积**：朱砂、信号红、荧光色适合印章、按钮、焦点，不适合做大面积背景。
- **深色方案要单独算对比度**：深底上把主色提亮（如鎏金 #C9A468 对墨夜 #0E1613 达 7.87:1），不要直接复用浅色方案的深绿/深蓝。
- **装饰色不能当正文色**：例如鎏金 #C6A165 在宣纸底上只有 ~2.06:1，只用于边框、印章、分隔线。
- **命名 token，而不是描述颜色**：`--color-bg`、`--color-surface`、`--color-text`、`--color-primary`、`--color-accent`、`--color-gold`，方便换肤与复用。
- **一个强调色就够**：第二个强调色只用于状态（成功/错误/警示），不参与主视觉竞争。
- **文化色要克制使用**：传统色名（朱砂、黛青、月白、赭石）是语义资产，但不要为了"古风"把十几种传统色堆满页面。

### 1.3 `assets/palettes.json` 中的 6 套方案

| # | 名称 | 气质 / 适用 | 主色与强调色 | 校验结果（对背景） |
|---|---|---|---|---|
| 01 | 宣纸·墨绿·朱砂 | 古籍、文博、茶、东方长卷 | 黛绿 #2F5D50 / 朱砂 #A63A2B / 鎏金 #C6A165（装饰） | 正文 14.28:1，主色 6.38:1，强调 5.48:1 |
| 02 | 宋瓷青黛 | 清雅、茶文化、图书、健康 | 黛青 #3F6B62 / 朱磦 #A64B38 / 蜜合 #D8B47A（装饰） | 正文 10.59:1，主色 5.20:1，强调 4.92:1 |
| 03 | 朱砂夜宴 | 深色封面、展陈、夜场、节庆 | 鎏金 #C9A468 / 朱砂 #D2553D / 灰绿 #93A89C | 正文 15.11:1，主色 7.87:1，强调 4.47:1（大字号） |
| 04 | 药铺木刻 | 中医药、老字号、非遗、手作 | 赭石 #8C5A33 / 朱红 #B3402C / 草绿 #6C7F5A | 正文 13.36:1，主色 5.02:1，强调 4.94:1 |
| 05 | 靛青月白 | 学术、数据、辨证推理、知识产品 | 靛青 #334E68 / 朱砂 #A63A2B / 金棕 #B39257（装饰） | 正文 11.61:1，主色 7.67:1，强调 5.72:1 |
| 06 | 瑞士网格·炭黑朱红 | 作品集、PPT、现代极简、报告 | 炭黑 #1B1B1A / 信号红 #C8412B / 浅灰 #D9D9D6（线） | 正文 16.07:1，强调 4.61:1 |

- 机器可读数据：`assets/palettes.json`（含每个色的 role、hex、中英文色名、对比度记录）。
- 色卡预览：`assets/palette-overview.png` 及 `assets/palette-0X-*.png`（1600×1000）。
- 重新生成色卡：`python scripts/make_palette_boards.py`（需要 Pillow；Windows 下自动使用系统楷体/宋体/雅黑）。
- 复算对比度：`node scripts/check-contrast.mjs`（零依赖，Node 18+）。

### 1.4 CSS tokens 示例

```css
:root {
  /* palette: xuanzhi-ink — 宣纸·墨绿·朱砂 */
  --color-bg: #F4ECDC;
  --color-surface: #FBF6EA;
  --color-text: #241C15;
  --color-text-muted: #6B5E55;
  --color-primary: #2F5D50;
  --color-accent: #A63A2B;
  --color-gold: #C6A165;

  --radius-sm: 4px;
  --radius-md: 10px;
  --shadow-card: 0 18px 40px -26px rgba(60, 40, 20, .55);
}
```

## 2. 素材与图像调研

### 2.1 先判断需要哪类素材

| 需求 | 优先方案 | 备选 |
|---|---|---|
| 图标、纹样、印章、插画 | **自己画 SVG**（可控、单色可改、无授权问题） | 图标库（确认许可后） |
| 背景质感（纸、布、木、石） | CSS/SVG 噪点 + 渐变，或 Unsplash/Pixabay 纹理 | 极轻的摄影图（压缩后） |
| 真实场景/产品氛围照片 | Unsplash / Pixabay 免版税图 | 客户提供素材 |
| 图表、流程图、器物示意 | **SVG/DOM 原生绘制**，保证清晰与可访问性 | 图标库 |
| 古籍/文物图像 | 公开馆藏/公有领域资源，确认授权与出处 | 自绘示意图并注明"示意" |

### 2.2 搜索关键词

- 纸张：`rice paper texture`、`handmade paper`、`xuan paper`、`old book page`、`washi paper`
- 水墨/绘画：`chinese ink wash`、`sumi-e`、`ink texture`、`watercolor stain`
- 中医药：`herbarium`、`dried herbs`、`chinese medicine`、`apothecary drawers`、`mortar and pestle`
- 木/石/金属：`wood grain`、`walnut texture`、`stone texture`、`brass texture`
- 山水/氛围：`misty mountain`、`ink landscape`、`bamboo shadow`
- 现代极简：`minimal paper texture`、`off white paper`、`grid paper texture`

### 2.3 版权与标注

- **Unsplash License**：可免费使用、可商用、无需许可，但不得原样转售图库；建议在页脚/README 记录来源与作者。
- **Pixabay Content License**：可免费使用，但需逐条确认（尤其是人物、商标、品牌）。
- **不要把图库照片冒充成"客户自己的场地、员工或产品"**（taste-skill 明确禁止；对作业与真实项目同样适用）。
- **字体**：网页优先系统字体或已获授权的开源字体（Noto Serif SC / Noto Sans SC / 思源宋体 / 思源黑体）；商用字体（如华文行楷、华文楷体）用于课程作业/个人项目前，请确认本机授权；跨机器演示时准备 fallback 字体栈。
- **古籍原文**：只用公有领域原文；标点、注释、翻译若是今人整理本，需确认授权或自行标点并注明。

## 3. 配色自检清单

- [ ] 是否能用一句话描述这套配色的气质？
- [ ] 是否有 4–6 个命名颜色，且每色有明确 role？
- [ ] 正文/背景对比度 ≥ 4.5:1？大标题 ≥ 3:1？
- [ ] 高饱和色是否只占小面积？
- [ ] 是否只在一种强调色上做"记忆点"？
- [ ] 深色/浅色模式是否分别校验？
- [ ] 装饰色是否被误用于正文？
- [ ] 是否通过 `node scripts/check-contrast.mjs`？
