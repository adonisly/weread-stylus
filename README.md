# 微信读书纸色 · WeRead for Stylus

在 Zen Browser 里给微信读书网页版换一张「纸」。用一个 [Stylus 用户样式](https://github.com/openstyles/stylus/wiki/UserCSS)切换 14 款配色，统一正文、页边、顶栏和浮动按钮的底色，字体、字重、字号、行距和阅读宽度继续由微信读书控制。无需安装脚本管理器，也无需修改 Zen 配置文件。

## 一次安装，切换 14 款配色

1. 在 Zen 添加 [Stylus 扩展](https://addons.mozilla.org/firefox/addon/styl-us/)，然后点击 **[安装微信读书｜纸色合集](https://raw.githubusercontent.com/adonisly/weread-stylus/main/weread.user.css)**，在 Stylus 中确认安装。
2. 已装单款的用户请先取消勾选旧样式，保留文件即可。合集默认使用 **OKLCH · 奶油黄**。
3. 在[微信读书](https://weread.qq.com/)打开一本书，切到浅色模式。点击 Stylus 扩展图标，在「微信读书｜纸色合集」旁打开配置，在 **阅读配色** 下拉菜单选一款并保存。也可在 Stylus 管理页打开该样式的配置。
4. 纸色和字色一起切换。同一浏览器配置中的微信读书浅色阅读页共享这个选择。下拉菜单在 Stylus 内，书页上不会出现额外按钮。

[合集源码](weread.user.css) · [Stylus 配置说明](https://github.com/openstyles/stylus/wiki/UserCSS)

![左上暖纸色，右上杏仁纸，左下淡豆沙绿，右下雾蓝灰](assets/preview.svg)

*上图为同一段示例文字的配色示意，使用样式文件中的背景和正文色值。实际字形取决于系统字体和微信读书的渲染方式。*

## 预览与单款安装（可选）

装好合集后无需再装单款。如果只想固定使用一种纸色，可单独安装下表中的样式。

| 安装 | 纸色 / 字色 | 视觉特点 | 源码 |
| --- | --- | --- | --- |
| [暖纸色](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/warm-paper.user.css) | `#F6F0E4` / `#252525` | 暖白纸面，深灰字。初次使用建议从这里开始。 | [CSS](styles/warm-paper.user.css) |
| [杏仁纸](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/almond.user.css) | `#F7E8D5` / `#332C26` | 比暖纸色更偏杏黄，配深棕字。 | [CSS](styles/almond.user.css) |
| [淡豆沙绿](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/sage.user.css) | `#E2EFE2` / `#24352C` | 浅绿纸面，墨绿字。 | [CSS](styles/sage.user.css) |
| [雾蓝灰 · Latte](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/latte.user.css) | `#EFF1F5` / `#4C4F69` | 冷灰纸面，蓝灰字。 | [CSS](styles/latte.user.css) |

### OKLCH

![OKLCH 纸色对比](assets/oklch.svg)

前三款为暖色，雾藤紫偏冷。样式先写十六进制备用色，再写 OKLCH。预览按 sRGB 显示。

| 安装 | 纸色 / 字色 | 视觉特点 | 源码 |
| --- | --- | --- | --- |
| [OKLCH · 奶油黄](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/oklch-cream.user.css) | `oklch(96% 0.036 95)` / `#332F23` | 浅奶黄，暖色中最明亮。 | [CSS](styles/oklch-cream.user.css) |
| [OKLCH · 琥珀纸](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/oklch-amber.user.css) | `oklch(91% 0.045 73)` / `#362D23` | 金棕调，亮度稍低。 | [CSS](styles/oklch-amber.user.css) |
| [OKLCH · 蜜桃绢](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/oklch-peach.user.css) | `oklch(94% 0.033 40)` / `#392D2B` | 柔和的浅桃粉。 | [CSS](styles/oklch-peach.user.css) |
| [OKLCH · 雾藤紫](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/oklch-lavender.user.css) | `oklch(94% 0.025 277)` / `#303141` | 冷调淡紫，深蓝灰字。 | [CSS](styles/oklch-lavender.user.css) |

### 莫兰迪

![莫兰迪 纸色对比](assets/morandi.svg)

| 安装 | 纸色 / 字色 | 视觉特点 | 源码 |
| --- | --- | --- | --- |
| [莫兰迪 · 陶粉](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/morandi-clay.user.css) | `#EBD6CB` / `#392D29` | 暖粉中带一点陶土色。 | [CSS](styles/morandi-clay.user.css) |
| [莫兰迪 · 奶茶驼](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/morandi-milk-tea.user.css) | `#E2D6C5` / `#342D27` | 低亮度的浅驼色。 | [CSS](styles/morandi-milk-tea.user.css) |
| [莫兰迪 · 麦秆黄](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/morandi-straw.user.css) | `#EAE3C9` / `#333026` | 灰黄纸面，略带麦色。 | [CSS](styles/morandi-straw.user.css) |
| [莫兰迪 · 灰玫瑰](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/morandi-rose.user.css) | `#EEE1DF` / `#392D31` | 比陶粉更浅，偏灰粉。 | [CSS](styles/morandi-rose.user.css) |
| [莫兰迪 · 燕麦](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/morandi-oat.user.css) | `#E9E4D9` / `#35312C` | 柔和的中性米灰。 | [CSS](styles/morandi-oat.user.css) |
| [莫兰迪 · 雾青](https://raw.githubusercontent.com/adonisly/weread-stylus/main/styles/morandi-mist.user.css) | `#DCE7E7` / `#273437` | 冷调青灰，深青字。 | [CSS](styles/morandi-mist.user.css) |

## 单款安装步骤

1. 打开上面的扩展商店链接，添加 **Stylus**，按 Zen 的提示确认。可在地址栏输入 `about:addons`，在扩展列表中确认 Stylus 已启用。
2. 在表格第一列点击主题名。Stylus 打开安装页后，核对名称「微信读书｜…」和域名 `weread.qq.com`，点击 **Install style / 安装样式**。已有同名版本时按提示更新。
3. 打开[微信读书](https://weread.qq.com/)，从书架进入一本书。地址通常包含 `/web/reader/`。用阅读页右侧的月亮或太阳按钮切到**浅色模式**。判断依据是页面显示深字浅底。
4. 在 Zen 扩展菜单打开 Stylus，确保总开关打开，取消其他微信读书主题，只勾选一款。要复现浅奶黄的试读效果，选「微信读书｜OKLCH · 奶油黄」。
5. 看正文左右留白和顶部书名栏。它们应与纸面同色，左右没有白色竖条。切换样式通常即时生效，必要时按 macOS 的 ⌘R 或 Windows/Linux 的 Ctrl+R 刷新。

**生效范围**　按域名匹配，选择器限定微信读书浅色阅读界面。同一浏览器配置中其他打开的书也会一起换色。书架、Zen 侧栏和微信读书原生深色模式不在配色目标内。

## 安装链接只显示代码时

先确认链接是在装有 Stylus 的 Zen 中打开的。合集需要保留完整 UserCSS 元数据和预处理器，不能只复制正文规则。以下手动方法仅适用于单款。

1. 点击表格的 **CSS** 链接打开源码。复制 `@-moz-document domain("weread.qq.com") {` 之后、最后一个右花括号之前的两组 CSS 规则，保留两组规则各自的花括号。
2. 打开 Stylus → **Manage / 管理** → **＋**，使用普通样式编辑器，填写样式名。
3. 在 **Applies to / 应用于** 选择 **URLs on the domain**，填写 `weread.qq.com`，粘贴刚才复制的规则，点击 **Save**。手动创建的本地副本需自行更新。

## 常见问题

| 现象 | 处理方法 |
| --- | --- |
| 正文两侧有白框，书名栏还是白色 | 先关掉其他主题。旧版只修改了正文和最外层，遗漏了 `.readerContent .app_content` 和 `.readerTopBar`。检查是否复制了完整的第一组规则。 |
| 字很细或发灰 | 检查是否同时开启了强制 `font-weight: 100` 的样式。关闭后，在阅读器的 A 菜单选择系统字体对比。这些样式没有指定字体或字重。 |
| 只有背景变色，正文颜色没有完全一致 | 部分书页的字形由阅读器绘制，CSS 的 color 只能作用于可设置文字色的元素。请以实际书页为准。 |
| 完全没变化 | 确认正在阅读正文、处于浅色模式，并检查 Stylus 在当前站点是否允许运行。暂停其他改色扩展后刷新。 |
| 想恢复原样 | 在当前书页的 Stylus 菜单取消勾选所有微信读书样式。要移除某款，在管理页找到对应名称再删除。 |

## 自定义与维护

维护合集时，修改 `styles/` 内的单款色值，在仓库根目录执行 `uv run build.py` 重新生成合集。发布更新时递增脚本中的合集版本号，保留文件名以保持菜单选项标识稳定。

以 [暖纸色源码](styles/warm-paper.user.css) 为例，`background-color` 控制纸色，`color` 控制正文。要保留自己的改色，建议按上面的手动方法另存，避免后续更新覆盖个人修改。若网站改版，优先检查浅色模式标记 `.wr_whiteTheme`、正文外层和顶栏的类名。

本仓库提供纯 CSS，不加载外部字体、脚本或图片。原先在 macOS 的 Zen 中使用的是 Stylus 普通样式，本仓库增加了 UserCSS 安装元数据。暖纸色、淡豆沙绿和奶油黄在 macOS 的 Zen 阅读页查看过。未逐款验证全新安装或其他系统。

## 配色来源

- [微信读书暖色主题](https://userstyles.world/style/13865) 提供了杏仁纸的底色和页边处理参考。
- [豆沙绿全背景](https://userstyles.org/styles/32403/theme) 提供了绿色背景的灵感，淡豆沙绿使用重新选择的色值。
- 雾蓝灰使用 [Catppuccin Latte](https://catppuccin.com/palette/) 的 Base 和 Text。另见 [Catppuccin Userstyles](https://github.com/catppuccin/userstyles)。

独立社区项目。仓库代码使用 [MIT 许可证](LICENSE)。
