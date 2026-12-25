# 2 基础视觉规范 Foundations

版本 1.10 · 2026-12-23 · 金色主题 · 基础视觉规范

基准：Figma Section 53（展开、收起、悬浮菜单）；已确认的设计参数同步至 Demo V10 与本规范，深色和未确认业务状态保留原映射。

[设计稿 Section 53](https://www.figma.com/design/RIKRyGyqVSdwrG45iekfzU/teee?node-id=297-2689)

版本 1.10 修订：依据 Figma Section 53 最新展开/收起稿，表头与数据行统一 60px、无行间距、横向分割线 1px；表头 Navy-50，悬停 Navy-100；页面操作按钮统一 40px，表内删除描边保留 32px 视觉高度，交互热区 40px；标题栏 36px。保留 V1.9 的 Logo、标题图标与其他交互。

**复用原则：** 基础色阶 → 语义 Token → 组件。唯一维护源为 `tokens.json`；运行 `python build_gold.py` 生成 CSS 和本规范的色彩映射。Frame 实测记录为 V10 基线快照；不作为新主题的实时色值或对比度。

## 2.1 色彩规范 Color · 色阶

| 色组 | Token 色阶（50 → 950） | 用途 |
| --- | --- | --- |
| brand | 50 #FFF5EC · 100 #FFEBDA · 200 #FFDCBB · 300 #FFCA99 · 400 #FFB162 · 500 #F69300 · 600 #CF7B00 · 700 #A66200 · 800 #7B4700 · 900 #532E00 | 品牌与交互 |
| sand | 50 #FAF6EF · 100 #F4F0E7 · 200 #EEE9DF · 300 #DFD8CC · 400 #C9C1B1 · 500 #AEA38F · 600 #91856B · 700 #766749 · 800 #5B4B28 · 900 #40300D · 950 #2A1D00 | 暖砂中性 |
| navy | 50 #F5F7F9 · 100 #ECEFF2 · 200 #DADEE3 · 300 #BEC5CD · 400 #9BA6B2 · 500 #738293 · 600 #4E5F73 · 700 #36465A · 800 #2C3B4D · 900 #1B2632 · 950 #0D141D | 深蓝中性 |
| clay | 50 #FFF4F1 · 100 #FFE8E1 · 200 #FCD4C8 · 300 #EFB4A3 · 400 #DC937D · 500 #C4745C · 600 #A35139 · 700 #8E3E26 · 800 #702812 · 900 #4F1504 | 辅助强调 |
| success | 50 #EDFBED · 100 #DCF6DB · 200 #C1EBC0 · 300 #97D796 · 400 #6ABF6C · 500 #40A545 · 600 #00871C · 700 #006D15 · 800 #00520D · 900 #003606 | 成功 |
| warning | 50 #FFF5E8 · 100 #FFEACD · 200 #FFD79E · 300 #FAAD14 · 400 #DE9800 · 500 #BA7F00 · 600 #956400 · 700 #785000 · 800 #5A3B00 · 900 #3C2600 | 警告 |
| error | 50 #FFF4F3 · 100 #FFE7E6 · 200 #FFD1D0 · 300 #FFAAA9 · 400 #F67E81 · 500 #E05961 · 600 #B62438 · 700 #A60F2C · 800 #80001D · 900 #580011 | 错误 |
| info | 50 #F2F7FF · 100 #E2EFFF · 200 #C9E0FF · 300 #9CC7FF · 400 #67AAFF · 500 #3F8CEC · 600 #1A73D6 · 700 #0057AD · 800 #004083 · 900 #002A5A | 信息 |

## 语义色与主题

| 语义 Token | 浅色映射 | 深色映射 | 使用场景 |
| --- | --- | --- | --- |
| --color-bg-page | sand-100 · #F4F0E7 | navy-950 · #0D141D | 页面底 |
| --color-bg-surface | white · #FFFFFF | navy-900 · #1B2632 | 卡片、面板 |
| --color-bg-subtle | sand-200 · #EEE9DF | navy-800 · #2C3B4D | 弱强调底（表头使用 color-table-header） |
| --color-bg-elevated | white · #FFFFFF | navy-800 · #2C3B4D | 下拉、弹层 |
| --color-bg-disabled | sand-200 · #EEE9DF | navy-800 · #2C3B4D | 禁用底色 |
| --color-bg-inverse | navy-900 · #1B2632 | sand-50 · #FAF6EF | 反色容器 |
| --color-bg-navigation | navy-900 · #1B2632 | navy-900 · #1B2632 | 顶栏、侧边栏 |
| --color-text-primary | navy-900 · #1B2632 | sand-50 · #FAF6EF | 标题、关键数据 |
| --color-text-secondary | navy-700 · #36465A | sand-300 · #DFD8CC | 正文、表格 |
| --color-text-tertiary | navy-600 · #4E5F73 | sand-500 · #AEA38F | 占位、辅助信息 |
| --color-text-disabled | navy-400 · #9BA6B2 | navy-500 · #738293 | 禁用文字 |
| --color-text-inverse | white · #FFFFFF | navy-900 · #1B2632 | 反色文本 |
| --color-text-brand | brand-800 · #7B4700 | brand-300 · #FFCA99 | 品牌链接 |
| --color-text-nav | navy-100 · #ECEFF2 | navy-100 · #ECEFF2 | 父菜单文字 |
| --color-text-nav-secondary | navy-200 · #DADEE3 | navy-200 · #DADEE3 | 子菜单文字 |
| --color-text-nav-muted | navy-300 · #BEC5CD | navy-300 · #BEC5CD | 菜单分组文字 |
| --color-border-subtle | sand-300 · #DFD8CC | navy-800 · #2C3B4D | 分割线 |
| --color-border-default | sand-400 · #C9C1B1 | navy-700 · #36465A | 常规描边 |
| --color-border-strong | sand-600 · #91856B | navy-500 · #738293 | 控件边界 |
| --color-border-brand | brand-600 · #CF7B00 | brand-400 · #FFB162 | 选中描边 |
| --color-border-focus | brand-600 · #CF7B00 | brand-400 · #FFB162 | 聚焦环 |
| --color-input-bg | navy-50 · #F5F7F9 | navy-800 · #2C3B4D | 输入框背景；深色建议 |
| --color-input-border | rgb(from var(--sand-300) r g b / 0.5019607843137255) | navy-500 · #738293 | 输入框默认描边；深色建议 |
| --color-input-placeholder | navy-600 · #4E5F73 | sand-500 · #AEA38F | 默认占位；浅色已统一，深色建议 |
| --color-input-placeholder-focus | navy-600 · #4E5F73 | sand-300 · #DFD8CC | 聚焦占位；深色建议 |
| --color-focus-ring | rgb(from var(--brand-400) r g b / 0.5019607843137255) | rgb(from var(--brand-400) r g b / 0.5019607843137255)（继承浅色，待验证） | 2px 输入框外光晕；深色建议 |
| --color-brand-default | brand-400 · #FFB162 | brand-400 · #FFB162 | 主按钮 |
| --color-brand-hover | brand-500 · #F69300 | brand-300 · #FFCA99 | 主按钮悬停 |
| --color-brand-active | brand-600 · #CF7B00 | brand-200 · #FFDCBB | 主按钮按下 |
| --color-brand-subtle | brand-50 · #FFF5EC | brand-900 · #532E00 | 选中行 |
| --color-brand-subtle-hover | brand-100 · #FFEBDA | brand-800 · #7B4700 | 选中行悬停 |
| --color-on-brand | navy-900 · #1B2632 | navy-900 · #1B2632 | 金色底文字 |
| --color-accent | clay-600 · #A35139 | clay-300 · #EFB4A3 | 辅助强调 |
| --color-link-action | sand-800 · #5B4B28 | info-300 · #9CC7FF | 表格操作链接（浅色以 Section 53 为准；深色待验证） |
| --color-pagination-active | brand-700 · #A66200 | brand-300 · #FFCA99 | 当前页 |
| --color-on-pagination | white · #FFFFFF | navy-900 · #1B2632 | 当前页文字 |
| --color-success-solid | success-600 · #00871C | success-600 · #00871C | 实心状态 |
| --color-success-solid-hover | success-700 · #006D15 | success-700 · #006D15 | 实心悬停 |
| --color-success-subtle | success-50 · #EDFBED | success-900 · #003606 | 标签浅底 |
| --color-deployed-bg | success-200 · #C1EBC0 | success-900 · #003606 | 已部署标签底色（浅色统一展开/收起） |
| --color-success-border | success-200 · #C1EBC0 | success-800 · #00520D | 状态描边 |
| --color-success-text | success-700 · #006D15 | success-300 · #97D796 | 状态文字 |
| --color-success-icon | success-600 · #00871C | success-400 · #6ABF6C | 状态图标 |
| --color-on-success | white · #FFFFFF | white · #FFFFFF | 实心底文字 |
| --color-warning-solid | warning-300 · #FAAD14 | warning-300 · #FAAD14 | 实心状态 |
| --color-warning-solid-hover | warning-400 · #DE9800 | warning-400 · #DE9800 | 实心悬停 |
| --color-warning-subtle | warning-50 · #FFF5E8 | warning-900 · #3C2600 | 标签浅底 |
| --color-warning-border | warning-200 · #FFD79E | warning-800 · #5A3B00 | 状态描边 |
| --color-warning-text | warning-700 · #785000 | warning-300 · #FAAD14 | 状态文字 |
| --color-warning-icon | warning-500 · #BA7F00 | warning-300 · #FAAD14 | 状态图标 |
| --color-on-warning | warning-900 · #3C2600 | warning-900 · #3C2600 | 实心底文字 |
| --color-error-solid | error-600 · #B62438 | error-600 · #B62438 | 实心状态 |
| --color-error-solid-hover | error-700 · #A60F2C | error-700 · #A60F2C | 实心悬停 |
| --color-error-subtle | error-50 · #FFF4F3 | error-900 · #580011 | 标签浅底 |
| --color-error-border | error-200 · #FFD1D0 | error-800 · #80001D | 状态描边 |
| --color-error-text | error-600 · #B62438 | error-300 · #FFAAA9 | 状态文字 |
| --color-error-icon | error-600 · #B62438 | error-300 · #FFAAA9 | 状态图标 |
| --color-on-error | white · #FFFFFF | white · #FFFFFF | 实心底文字 |
| --color-info-solid | info-600 · #1A73D6 | info-600 · #1A73D6 | 实心状态 |
| --color-info-solid-hover | info-700 · #0057AD | info-700 · #0057AD | 实心悬停 |
| --color-info-subtle | info-50 · #F2F7FF | info-900 · #002A5A | 标签浅底 |
| --color-info-border | info-200 · #C9E0FF | info-800 · #004083 | 状态描边 |
| --color-info-text | info-700 · #0057AD | info-300 · #9CC7FF | 状态文字 |
| --color-info-icon | info-600 · #1A73D6 | info-300 · #9CC7FF | 状态图标 |
| --color-on-info | white · #FFFFFF | white · #FFFFFF | 实心底文字 |
| --color-overlay | rgb(from var(--navy-950) r g b / .55) | rgba(0,0,0,.65) | 模态遮罩 |
| --color-nav-hover | rgb(from var(--white) r g b / .10) | rgb(from var(--white) r g b / .10)（继承浅色，待验证） | 导航悬停白色 10% |
| --color-nav-selected | linear-gradient(270deg, rgba(var(--brand-400-rgb),.20), rgba(var(--brand-400-rgb),.35) 67.308%) | linear-gradient(270deg, rgba(var(--brand-400-rgb),.20), rgba(var(--brand-400-rgb),.35) 67.308%)（继承浅色，待验证） | 导航选中渐变 20%→35%，停点 67.308% |
| --color-table-header | navy-50 · #F5F7F9 | navy-50 · #F5F7F9（继承浅色，待验证） | 表头（V1.10 最新确认） |
| --color-table-row-hover | navy-100 · #ECEFF2 | navy-100 · #ECEFF2（继承浅色，待验证） | 表格行悬停 |
| --color-table-divider | sand-300 · #DFD8CC | sand-300 · #DFD8CC（继承浅色，待验证） | 表格横向分割线 |

## Frame 实测差异与校验（V10 基线快照）

本版以 Section 53 为依据。已部署标签采用用户确认的展开稿颜色，并在 Demo V10 中统一展开/收起状态；其余深色映射、设备状态、响应式规则仍待实际验证。微软雅黑为统一字体，Figma 若无法加载则保留既有替代字体。铁路信号仍待确认。

| 项目 | 当前规范值 / 对比度 | 规范处理 |
| --- | --- | --- |
| 顶栏 / 侧栏 | #1B2632 | 保留深蓝导航 |
| 分组文字 | #BEC5CD | navy-300；Figma 已调整 |
| 表头 | #F5F7F9 | table-header；V1.10 最新修订 |
| 面板描边 | #DFD8CC | border-subtle；沿用 |
| 输入聚焦 | 描边 #CF7B00；1px；外光晕 #FFB16280 / 2px | Section 53；边框与光晕独立 Token |
| 输入默认 | 背景 #F5F7F9；描边 #DFD8CC 50%；占位 #4E5F73 | 展开稿实测及用户确认；默认与聚焦占位统一 #4E5F73，理论对比度 6.09:1；收起稿节点 364:7784 尚保留旧色 |
| 浮层标题 | navy-300 · #BEC5CD | Figma 实测；深蓝底理论对比度 8.80:1 |
| 父菜单组件渐变 | brand-400 渐变 20%→35%；67.308% 停点（由右向左） | 展开及收起选中态实测；规范统一 |
| 操作文字 | #5B4B28（sand-800） | link-action；白底对比度 8.46:1 |
| 已部署 | #006D15 / #C1EBC0（success-700 / success-200） | 展开稿确认值；统一收起稿；理论对比度 4.98:1 |
| 收起侧栏 Flyout | #1B2632；宽 186px（多项），单项最小 80px；外层 8px，项间距 0，标题 32px、选项 36px、上下内边距 8px、图标 18px | 可交互；悬停白色 10%，按下白色 20%，文字字重始终为 400，点击后关闭；无持续选中态 |
| 未部署 | #5A6672 / #EDF1F4 | 保留现有中性状态 |
| 删除 | #B62438 / #F67E81 | 保留 error 语义；不同交互态分开校验 |
| 选中分页 | #A66200 / #FFFFFF | pagination-active；Figma 已调整 |
| 金色按钮深字 | 8.55:1 | 保留深字 |
| 金色按钮白字 | 1.79:1 | 禁止白字 |
| 选中分页白字 | 4.81:1 | brand-700；理论对比度 |
| 导航选中白字（35%端） | 6.84:1 | 渐变 20%→35%；理论对比度（深蓝底） |
| 导航分组文字 | 8.80:1 | navy-300；理论对比度 |

## 交互与业务色

| 状态 / 场景 | 规范 | 状态 |
| --- | --- | --- |
| Default / Hover / Pressed | brand-default / brand-hover / brand-active | 参考 |
| Selected | brand-subtle + border-brand；导航独立渐变 | 参考 |
| Disabled | bg-disabled + text-disabled；禁止点击 | 参考 |
| Focus | 输入框 1px border-focus + 2px focus-ring，键盘焦点可见；其他控件保留 3px 键盘焦点环建议 | 参考 |
| 导航默认 | bg-navigation；父/子文字分层 | 实测 |
| 导航悬停 | 白色 10% 叠加；仅交互项 | 参考 |
| 导航选中 | brand-400 渐变 20%→35% / 67.308% 停点（由右向左）；50%描边；白字 | 已调整 |
| 导航选中改进 | 保留原渐变方向及白字，降低渐变亮度 | 已应用 |
| 功能状态 | 成功/警告/错误/信息保持语义不变 | 参考 |
| 设备状态 | 在线 success；离线 neutral；维护 info；故障 error | 规范已确认·业务页面待验证 |
| 预警等级 | 按业务定义绑定 warning / error；文字+图标 | 规范已确认·业务页面待验证 |
| 铁路信号 | 遵循业务既有信号定义；独立 Token | 待确认 |
| 分类图表 | info-600 / clay-600 / brand-600 / success-600 / navy-500 | 建议 |
| 连续色 | info-50 → info-900；数值越大越深 | 建议 |
| 发散色 | info-700 → navy-100 → clay-700；零点居中 | 建议 |
| 对比度 | 常规文字≥4.5:1；大字、关键非文本≥3:1 | 验收目标 |
| 色觉适配 | 状态文字+图标；图表标记/线型+图例 | 建议 |
| 主题切换 | 仅替换语义映射；基础色阶、布局、字体与组件结构保持不变 | 规范已确认·深色稿待验证 |

## 2.2 字体规范 Typography

| Token | 字号 / 行高 | 字重 | 字距 | 颜色 / 用途 | 状态 |
| --- | --- | --- | --- | --- | --- |
| font-family-base | Microsoft YaHei | 400 / 700 | — | 中文、英文统一微软雅黑；Figma 暂留现有 Noto Sans SC | 规范已确认·字体待同步 |
| font-family-number | Microsoft YaHei / Arial / sans-serif | 400 / 700 | 0 | 数字等宽；tabular-nums（支持时） | 建议 |
| type-heading-lg | 24 / 32 | 700 | 0 | text-nav / 系统名 | 实测 |
| type-heading-md | 20 / 24 | 400 | 0 | text-primary / 页面标签 | 实测 |
| type-heading-sm | 16 / 20 | 700 | 0 | 用户名称、子标题 | 实测 |
| type-body | 14 / 24 | 400 | 0 | text-secondary / 表格、正文、操作 | 实测 |
| type-control | 14 / 20 | 400 | 0 | text-primary / 输入框 | 实测 |
| type-nav | 14 / 20 | 700 / 400 | 0 | 父菜单 700 / 子菜单默认 400、选中 700 | 实测 |
| type-nav-group | 12 / 18 | 700 | 1px | 菜单分组 | 实测 |
| type-flyout | 14 / 20 | 400 | 0 | 收起子菜单选项 | 实测 |
| type-flyout-title | 12 / 16 | 400 | 0 | 浮层标题 | 实测 |
| type-caption | 12 / 18 | 400 | 0 | 次要说明 | 建议 |
| type-stat | 32 / 40 | 700 | 0 | 统计数字 | 建议 |

## 文字排版

| 类型 | 规则 | 状态 |
| --- | --- | --- |
| 对齐 | 标题及文本左对齐；数值右对齐；状态居中 | 建议 |
| 表格 | 14/24；一行优先；超长显示省略号+完整提示 | 建议 |
| 日期时间 | YYYY-MM-DD HH:mm:ss；同列同格式 | 实测 |
| 设备编号 | 保留前导零；不自动加千分位；支持复制 | 建议 |
| 统计与单位 | 1,284；12.5%；数字与单位统一显示 | 建议 |
| 长文本 | 正文自然换行；不得遮挡操作 | 建议 |
| 截断 | 关键标识不截断；必要时可展开 | 建议 |

## 2.3 栅格与布局 Grid & Layout

| Token / 项 | 规范值 | 规则 / 场景 | 状态 |
| --- | --- | --- | --- |
| layout-base | 1920 × 1080 | 基准画布 | 实测 |
| layout-min | 1280 × 720 | 最小支持窗口；需测试 | 规范已采纳·待实现验证 |
| sidebar-expanded | 256px | 展开，菜单宽240px | 实测 |
| sidebar-collapsed | 60px | 完整侧栏 60px；实际页面菜单热区 44 × 40px，水平居中；Figma 收起稿实例实测 | 已核验 |
| header-height | 56px | 展开与收起统一；水平内边距24px；图标24px；内容区从 y=56 开始 | 收起稿实测；展开统一 |
| content-padding | 24px | 内容区四边 | 实测 |
| content-width-expanded | 1616px | 1920−256−48 | 实测 |
| content-width-collapsed | 1812px | 1920−60−48 | 计算 |
| grid-columns | 12 | 等宽弹性列 1fr | 实测 |
| grid-gutter | 16px | 行间距/列间距 | 实测 |
| grid-col-expanded | 120px | (1616−11×16)/12 | 计算 |
| grid-col-collapsed | 约136.33px | (1812−11×16)/12 | 计算 |
| grid-row | auto auto 1fr | 标题、工具栏及内容区；内容区随视口伸缩 | 实测及实现 |
| tab-height / gap | 36 / 16px | 标题占 1 栅格，距工具栏 16px；1920 展开 120px / 收起 136.33px | 实测及实现 |
| workflow-toolbar | 70px | 底部单边描边；按钮高 40px、宽 127 / 120 / 96px，间距 8px | 实测及实现 |
| workflow-panel | 840px 展开 / 854px 收起（1920×1080） | 工具栏下方紧贴；内容自适应视口，分页固定底部 | 实测及实现 |
| filter-control | 256 × 40px | 双输入框间距 16px；查询与重置 120 × 40px，间距 16px；左右组对齐 | 实测及实现 |
| table-column-expanded | 256 / 256 / 256 / 120 / 120 / 256 / 318px | 名称、分类、标识、版本、状态、创建时间、操作；基准值，标题与数据列统一 | 实测及实现 |
| table-column-collapsed | 256 / 256 / 256 / 160 / 160 / 256 / 434px | 同上；四个宽列保持 256px（不足时缩窄），版本/状态随容器宽度 120→160px，操作列填充剩余空间且至少 318px；窄屏表体横向滚动 | 实测及实现 |
| table-row-gap | 0px | 表头及数据行外层 60px、内层单元格 56px；表格外框与横向分割线 1px #DFD8CC；筛选区与表格间距 16px | 实测及实现 |
| content-max | 无固定上限 | 随视口伸缩；不整体缩放 | 规范已采纳·待实现验证 |
| breakpoint-wide | ≥1600px | 默认展开，可手动折叠 | 规范已采纳·待实现验证 |
| breakpoint-compact | 1280–1599px | 默认折叠，内容重排 | 规范已采纳·待实现验证 |
| scroll-global | 禁页面横向滚动 | 内容区纵滚；顶栏固定 | 规范已采纳·待实现验证 |
| scroll-table | 表体独立横/纵滚 | 表头、分页按需固定 | 规范已采纳·待实现验证 |
| density | 紧凑40 / 默认60 / 宽松64px | 表格行高；默认60实测 | 规范已采纳·待实现验证 |
| layout-stack | 页面 > 容器 > 浮层 | 浮层不受内容裁切 | 规范已采纳·待实现验证 |

## 2.4 间距规范 Spacing

| Token | 数值 | 场景 | 状态 |
| --- | --- | --- | --- |
| space-0 | 0px | 无缝并列 | 实测 |
| space-2 | 2px | 局部微调 | 实测 |
| space-4 | 4px | 分页、表内按钮 | 实测 |
| space-8 | 8px | 菜单图文、按钮间距、小浮层内边距；原10px统一为8px | Figma 已调整 |
| space-12 | 12px | 输入框水平内边距 | 实测 |
| space-16 | 16px | 栅格、筛选区、卡片内边距 | 实测 |
| space-24 | 24px | 页面边距、顶栏边距 | 实测 |
| space-32 | 32px | 大型模块间距 | 建议 |
| space-48 | 48px | 区块留白 | 建议 |
| form-gap | 16px | 表单项、筛选控件 | 实测 |
| sidebar-group-gap | 16px | 菜单组间距 | 实测 |
| sidebar-parent-child-gap | 4px | 父菜单与子菜单间距 | 实测 |
| sidebar-child-width | 232px | 展开子菜单宽度；父菜单240px | 实测 |
| sidebar-child-padding-x | 34px | 子菜单内部图标左侧缩进 | 实测 |
| flyout-row-height | 36px | Figma 流程、演示功能及单项浮层选项实测 36px；Demo 统一 | 已采纳 |
| flyout-title-height | 32px | 多项悬浮菜单标题行 | 实测 |
| table-cell-padding | 16px | 表格单元格水平边距 | 实测 |
| control-padding | 4px 16px | 按钮内边距 | 实测 |
| module-gap | 16px | 常规模块；流程模型工具栏70px，与内容面板紧贴（0px） | 实测 |

## 2.5 其他基础视觉规范

| 模块 / Token | 规范值 / 规则 | 用途 | 状态 |
| --- | --- | --- | --- |
| radius-0 | 0px | 顶栏、侧栏、表格单元格 | 实测 |
| radius-2 | 2px | 内容面板、表格外框 | 实测 |
| radius-4 | 4px | 按钮、输入框、分页 | 实测 |
| radius-8 | 8px | 菜单、下拉容器 | 实测 |
| radius-dialog | 8px | 弹窗 | 建议 |
| radius-tag | 4px | 状态标签 | 建议 |
| border-width | 1px | 控件、分割线；实线 | 实测 |
| border-dashed | 1px dashed | 上传区、占位区 | 建议 |
| shadow-card | none | 常规面板使用描边 | 建议 |
| shadow-popover | 0 4px 12px rgba(13,20,29,.12) | 下拉、浮层 | 建议 |
| shadow-dialog | 0 12px 32px rgba(13,20,29,.20) | 弹窗 | 建议 |
| opacity-overlay | 浅0.55 / 深0.65 | 模态遮罩 | 参考 |
| opacity-disabled | 1；使用禁用语义色 | 避免重复降对比度 | 建议 |
| icon-size | 12 / 16 / 18 / 20 / 24px | 小型控件 12/16；浮层、分页 18；侧栏 20；顶栏 24 | 实测+建议 |
| page-title-icon | 24px / Navy-800 #2C3B4D | 所有页面标题，统一流程模型标题图标颜色；不影响导航图标 | 已实现 |
| topbar-large-screen-icon | 24px 图标槽；图形放大 1.25 倍 | 仅补偿大屏显示 SVG 内部留白；按钮尺寸与间距不变 | 已实现 |
| icon-stroke | 1.5–2px | 统一线性图标；居中 | 建议 |
| icon-color | 继承语义文字色 | 选中/警告可使用语义色 | 建议 |
| illustration | 半实景扁平；统一品牌色 | 登录、空状态、错误页 | 建议 |
| image | 原比例；cover 或 contain；加载占位 | 图片不得拉伸；清晰度适配 | 建议 |
| logo | 56px高容器；折叠仅标志 | 保留原标志与比例；折叠标志水平、垂直光学居中（向左 3px、向上 1px）；展开状态不变 | 实测+建议 |
| motion-fast | 120ms / ease-out | 悬停、按下 | 建议 |
| motion-normal | 200ms / ease-in-out | 侧栏展开、下拉 | 建议 |
| motion-slow | 280ms / ease-out | 弹窗、面板 | 建议 |
| motion-reduced | 0ms 或最短过渡 | 减少动态效果偏好 | 建议 |
| elevation | 0 内容 / 100 固定栏 / 200 下拉 / 300 遮罩 / 400 弹窗 / 500 提示 | z-index 层级 | 建议 |
| cursor | default / pointer / not-allowed / grab / grabbing / col-resize / row-resize | 普通/点击/禁用/拖拽/调整尺寸 | 建议 |
| control-height | 40px | 工具栏、筛选、表内操作及分页控件的交互高度；表内删除描边视觉高度 32px，分页图标 18px | 实测 |
| table-row | 60px；行间距0px | 流程模型表头 #F5F7F9（Navy-50）、默认数据行白色、悬停 #ECEFF2（Navy-100）；横向分割线 #DFD8CC（Sand-300）；悬停仅在指针或键盘焦点进入行时出现 | 实测 |
| pagination | 18px图标；40px热区高度；底栏50px；间距16px | 流程模型底部分页：每页条数（默认20）、实际记录范围（3条为1–3/3）、首/前/后/末页 | 实测 |

## 复用 Token · CSS

```css
/* GENERATED from tokens.json — do not edit colors here. */
:root {
  --white: #FFFFFF;
  --brand-50: #FFF5EC;
  --brand-100: #FFEBDA;
  --brand-200: #FFDCBB;
  --brand-300: #FFCA99;
  --brand-400: #FFB162;
  --brand-500: #F69300;
  --brand-600: #CF7B00;
  --brand-700: #A66200;
  --brand-800: #7B4700;
  --brand-900: #532E00;
  --sand-50: #FAF6EF;
  --sand-100: #F4F0E7;
  --sand-200: #EEE9DF;
  --sand-300: #DFD8CC;
  --sand-400: #C9C1B1;
  --sand-500: #AEA38F;
  --sand-600: #91856B;
  --sand-700: #766749;
  --sand-800: #5B4B28;
  --sand-900: #40300D;
  --sand-950: #2A1D00;
  --navy-50: #F5F7F9;
  --navy-100: #ECEFF2;
  --navy-200: #DADEE3;
  --navy-300: #BEC5CD;
  --navy-400: #9BA6B2;
  --navy-500: #738293;
  --navy-600: #4E5F73;
  --navy-700: #36465A;
  --navy-800: #2C3B4D;
  --navy-900: #1B2632;
  --navy-950: #0D141D;
  --clay-50: #FFF4F1;
  --clay-100: #FFE8E1;
  --clay-200: #FCD4C8;
  --clay-300: #EFB4A3;
  --clay-400: #DC937D;
  --clay-500: #C4745C;
  --clay-600: #A35139;
  --clay-700: #8E3E26;
  --clay-800: #702812;
  --clay-900: #4F1504;
  --success-50: #EDFBED;
  --success-100: #DCF6DB;
  --success-200: #C1EBC0;
  --success-300: #97D796;
  --success-400: #6ABF6C;
  --success-500: #40A545;
  --success-600: #00871C;
  --success-700: #006D15;
  --success-800: #00520D;
  --success-900: #003606;
  --warning-50: #FFF5E8;
  --warning-100: #FFEACD;
  --warning-200: #FFD79E;
  --warning-300: #FAAD14;
  --warning-400: #DE9800;
  --warning-500: #BA7F00;
  --warning-600: #956400;
  --warning-700: #785000;
  --warning-800: #5A3B00;
  --warning-900: #3C2600;
  --error-50: #FFF4F3;
  --error-100: #FFE7E6;
  --error-200: #FFD1D0;
  --error-300: #FFAAA9;
  --error-400: #F67E81;
  --error-500: #E05961;
  --error-600: #B62438;
  --error-700: #A60F2C;
  --error-800: #80001D;
  --error-900: #580011;
  --info-50: #F2F7FF;
  --info-100: #E2EFFF;
  --info-200: #C9E0FF;
  --info-300: #9CC7FF;
  --info-400: #67AAFF;
  --info-500: #3F8CEC;
  --info-600: #1A73D6;
  --info-700: #0057AD;
  --info-800: #004083;
  --info-900: #002A5A;
  --status-undeployed-bg: #EDF1F4;
  --status-undeployed-fg: #5A6672;
  --logo-gradient-start: #FFB162;
  --logo-gradient-mid: #EA8039;
  --logo-gradient-end: #A94E30;
  --logo-mark-fg: #FFFFFF;
  --brand-400-rgb: 255,177,98;
  --color-bg-page: var(--sand-100);
  --color-bg-surface: var(--white);
  --color-bg-subtle: var(--sand-200);
  --color-bg-elevated: var(--white);
  --color-bg-disabled: var(--sand-200);
  --color-bg-inverse: var(--navy-900);
  --color-bg-navigation: var(--navy-900);
  --color-text-primary: var(--navy-900);
  --color-text-secondary: var(--navy-700);
  --color-text-tertiary: var(--navy-600);
  --color-text-disabled: var(--navy-400);
  --color-text-inverse: var(--white);
  --color-text-brand: var(--brand-800);
  --color-text-nav: var(--navy-100);
  --color-text-nav-secondary: var(--navy-200);
  --color-text-nav-muted: var(--navy-300);
  --color-border-subtle: var(--sand-300);
  --color-border-default: var(--sand-400);
  --color-border-strong: var(--sand-600);
  --color-border-brand: var(--brand-600);
  --color-border-focus: var(--brand-600);
  --color-input-bg: var(--navy-50);
  --color-input-border: rgb(from var(--sand-300) r g b / 0.5019607843137255);
  --color-input-placeholder: var(--navy-600);
  --color-input-placeholder-focus: var(--navy-600);
  --color-focus-ring: rgb(from var(--brand-400) r g b / 0.5019607843137255);
  --color-brand-default: var(--brand-400);
  --color-brand-hover: var(--brand-500);
  --color-brand-active: var(--brand-600);
  --color-brand-subtle: var(--brand-50);
  --color-brand-subtle-hover: var(--brand-100);
  --color-on-brand: var(--navy-900);
  --color-accent: var(--clay-600);
  --color-link-action: var(--sand-800);
  --color-pagination-active: var(--brand-700);
  --color-on-pagination: var(--white);
  --color-success-solid: var(--success-600);
  --color-success-solid-hover: var(--success-700);
  --color-success-subtle: var(--success-50);
  --color-deployed-bg: var(--success-200);
  --color-success-border: var(--success-200);
  --color-success-text: var(--success-700);
  --color-success-icon: var(--success-600);
  --color-on-success: var(--white);
  --color-warning-solid: var(--warning-300);
  --color-warning-solid-hover: var(--warning-400);
  --color-warning-subtle: var(--warning-50);
  --color-warning-border: var(--warning-200);
  --color-warning-text: var(--warning-700);
  --color-warning-icon: var(--warning-500);
  --color-on-warning: var(--warning-900);
  --color-error-solid: var(--error-600);
  --color-error-solid-hover: var(--error-700);
  --color-error-subtle: var(--error-50);
  --color-error-border: var(--error-200);
  --color-error-text: var(--error-600);
  --color-error-icon: var(--error-600);
  --color-on-error: var(--white);
  --color-info-solid: var(--info-600);
  --color-info-solid-hover: var(--info-700);
  --color-info-subtle: var(--info-50);
  --color-info-border: var(--info-200);
  --color-info-text: var(--info-700);
  --color-info-icon: var(--info-600);
  --color-on-info: var(--white);
  --color-overlay: rgb(from var(--navy-950) r g b / .55);
  --color-nav-hover: rgb(from var(--white) r g b / .10);
  --color-nav-selected: linear-gradient(270deg, rgba(var(--brand-400-rgb),.20), rgba(var(--brand-400-rgb),.35) 67.308%);
  --color-table-header: var(--navy-50);
  --color-table-row-hover: var(--navy-100);
  --color-table-divider: var(--sand-300);
}

[data-theme="dark"] {
  --color-bg-page: var(--navy-950);
  --color-bg-surface: var(--navy-900);
  --color-bg-subtle: var(--navy-800);
  --color-bg-elevated: var(--navy-800);
  --color-bg-disabled: var(--navy-800);
  --color-bg-inverse: var(--sand-50);
  --color-bg-navigation: var(--navy-900);
  --color-text-primary: var(--sand-50);
  --color-text-secondary: var(--sand-300);
  --color-text-tertiary: var(--sand-500);
  --color-text-disabled: var(--navy-500);
  --color-text-inverse: var(--navy-900);
  --color-text-brand: var(--brand-300);
  --color-text-nav: var(--navy-100);
  --color-text-nav-secondary: var(--navy-200);
  --color-text-nav-muted: var(--navy-300);
  --color-border-subtle: var(--navy-800);
  --color-border-default: var(--navy-700);
  --color-border-strong: var(--navy-500);
  --color-border-brand: var(--brand-400);
  --color-border-focus: var(--brand-400);
  --color-input-bg: var(--navy-800);
  --color-input-border: var(--navy-500);
  --color-input-placeholder: var(--sand-500);
  --color-input-placeholder-focus: var(--sand-300);
  --color-brand-default: var(--brand-400);
  --color-brand-hover: var(--brand-300);
  --color-brand-active: var(--brand-200);
  --color-brand-subtle: var(--brand-900);
  --color-brand-subtle-hover: var(--brand-800);
  --color-on-brand: var(--navy-900);
  --color-accent: var(--clay-300);
  --color-link-action: var(--info-300);
  --color-pagination-active: var(--brand-300);
  --color-on-pagination: var(--navy-900);
  --color-success-solid: var(--success-600);
  --color-success-solid-hover: var(--success-700);
  --color-success-subtle: var(--success-900);
  --color-deployed-bg: var(--success-900);
  --color-success-border: var(--success-800);
  --color-success-text: var(--success-300);
  --color-success-icon: var(--success-400);
  --color-on-success: var(--white);
  --color-warning-solid: var(--warning-300);
  --color-warning-solid-hover: var(--warning-400);
  --color-warning-subtle: var(--warning-900);
  --color-warning-border: var(--warning-800);
  --color-warning-text: var(--warning-300);
  --color-warning-icon: var(--warning-300);
  --color-on-warning: var(--warning-900);
  --color-error-solid: var(--error-600);
  --color-error-solid-hover: var(--error-700);
  --color-error-subtle: var(--error-900);
  --color-error-border: var(--error-800);
  --color-error-text: var(--error-300);
  --color-error-icon: var(--error-300);
  --color-on-error: var(--white);
  --color-info-solid: var(--info-600);
  --color-info-solid-hover: var(--info-700);
  --color-info-subtle: var(--info-900);
  --color-info-border: var(--info-800);
  --color-info-text: var(--info-300);
  --color-info-icon: var(--info-300);
  --color-on-info: var(--white);
  --color-overlay: rgba(0,0,0,.65);
}

:root {
  --button-primary-bg: var(--color-brand-default);
  --button-primary-bg-hover: var(--color-brand-hover);
  --button-primary-fg: var(--color-on-brand);
  --button-danger-bg: var(--color-error-solid);
  --button-danger-fg: var(--color-on-error);
  --input-bg: var(--color-input-bg);
  --input-fg: var(--color-text-primary);
  --input-placeholder: var(--color-input-placeholder);
  --input-border: var(--color-input-border);
  --input-border-focus: var(--color-border-focus);
  --input-border-error: var(--color-error-solid);
  --nav-pressed: rgb(from var(--white) r g b / .20);
  --nav-selected-border: color-mix(in srgb, var(--brand-400) 50%, transparent);
  --nav-selected-fg: var(--white);
  --undeployed-bg: var(--status-undeployed-bg);
  --undeployed-fg: var(--status-undeployed-fg);
  --delete-outline: var(--error-400);
  --navigation-icon: var(--white);
  --navigation-icon-soft: var(--navy-50);
  --navigation-arrow: var(--color-text-nav-secondary);
  --navigation-hover-8bit: rgb(from var(--white) r g b / 0.10196078431372549);
  --navigation-selected-stroke: var(--brand-400);
  --navigation-selected-ring: rgba(var(--brand-400-rgb),.5);
  --popup-shadow: rgb(from var(--navy-950) r g b / .12);
  --page-title-icon: var(--navy-800);
  --page-title-underline: var(--color-brand-hover);
  --secondary-button-fg: var(--brand-700);
  --primary-button-icon: var(--navy-700);
  --secondary-button-icon: var(--color-brand-hover);
  --input-border-v10: var(--color-input-border);
  --input-focus-ring-v10: var(--color-focus-ring);
  --pagination-disabled: var(--navy-300);
  --pagination-arrow: var(--color-text-tertiary);
  --placeholder-content-fg: var(--navy-500);
  --navigation-legacy-selected: var(--color-nav-selected);
  --platform-title-fg: #FCFBFB;
  --legacy-fly-divider: #506174;
  --logo-bg: linear-gradient(180deg, #FFB162 0%, #BC572F 100%);
}

/* Foundations layout (not color tokens) */
:root {
  --iris-50: #F4F5FF;
  --iris-100: #E8E8FF;
  --iris-200: #D0D0F8;
  --iris-300: #B0AFE9;
  --iris-400: #8E8AD0;
  --iris-500: #665FAF;
  --iris-600: #4E4299;
  --iris-700: #3E3380;
  --iris-800: #2F2565;
  --iris-900: #21194A;
  --iris-950: #120C30;
  --mint-50: #EFFCF9;
  --mint-100: #DBF7F1;
  --mint-200: #BFF1E6;
  --mint-300: #9FE9DB;
  --mint-400: #7EE1CF;
  --mint-500: #55D6C2;
  --mint-600: #2EC3B0;
  --mint-700: #0EA092;
  --mint-800: #027971;
  --mint-900: #03504C;
  --mint-950: #012C2A;
  --focus-ring-width: 2px;
  --font-family-base: "Microsoft YaHei", sans-serif;
  --sidebar-expanded: 256px;
  --sidebar-collapsed: 60px;
  --sidebar-parent-child-gap: 4px;
  --sidebar-child-width: 232px;
  --sidebar-child-padding-x: 34px;
  --flyout-width: 186px;
  --flyout-title-height: 32px;
  --flyout-row-height: 36px;
  --flyout-icon-size: 18px;
  --table-row-height: 60px;
  --table-row-gap: 0px;
  --control-height: 40px;
  --page-tab-height: 36px;
  --header-height: 56px;
  --content-padding: 24px;
  --grid-columns: 12;
  --grid-gutter: 16px;
  --radius-2: 2px;
  --radius-4: 4px;
  --radius-8: 8px;
  --space-4: 4px;
  --space-8: 8px;
  --space-12: 12px;
  --space-16: 16px;
  --space-24: 24px;
}
```
