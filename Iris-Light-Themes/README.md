# Iris 浅色方案 · 语义映射交付

统一使用已提供的 Iris-500 #665FAF / Mint-500 #55D6C2 原始色阶，新方案仅添加原始 Iris/Mint 色阶与调整浅色语义及组件映射。原金色色阶保留，四类功能色、业务状态、Logo 固定值不变；不覆盖原 gold-login。

现有 Demo 中选中和普通导航共用图标颜色，故两方案均为深色导航文字/图标配浅紫选中背景，B 使用更清晰的紫色强调边线。保持 HTML 原样。深色分支仍为历史映射，不作为两套新主题的验收范围。

## Iris Mist / 紫雾柔和

| 场景 | 前景 | 背景 | 对比度 |
|---|---|---|---:|
| 主按钮文字 | #FFFFFF | #4E4299 | 8.19:1 |
| 主按钮悬停 | #FFFFFF | #3E3380 | 10.55:1 |
| 一级导航文字 | #21194A | #E8E8FF | 13.37:1 |
| 普通导航图标 | #21194A | #E8E8FF | 13.37:1 |
| 选中导航文字 | #21194A | #D0D0F8 | 10.79:1 |
| 选中子菜单文字/图标 | #2F2565 | #D0D0F8 | 8.94:1 |
| 菜单分组 | #3E3380 | #E8E8FF | 8.75:1 |
| 平台名称 | #21194A | #E8E8FF | 13.37:1 |
| 内容标题 | #21194A | #F4F5FF | 14.86:1 |
| 表格正文 | #2F2565 | #FFFFFF | 13.35:1 |
| 表格行悬停文字 | #2F2565 | #F4F5FF | 12.30:1 |
| 输入占位文字 | #3E3380 | #F4F5FF | 9.72:1 |
| 输入边框 | #665FAF | #F4F5FF | 5.06:1 |
| 表格操作链接 | #3E3380 | #FFFFFF | 10.55:1 |
| 普通按钮/图标 | #3E3380 | #FFFFFF | 10.55:1 |

| 关键语义 | Token | 色值 |
|---|---|---|
| color-bg-navigation | `var(--iris-100)` | #E8E8FF |
| color-bg-page | `var(--iris-50)` | #F4F5FF |
| color-bg-surface | `var(--white)` | #FFFFFF |
| color-brand-default | `var(--iris-600)` | #4E4299 |
| color-brand-hover | `var(--iris-700)` | #3E3380 |
| color-text-primary | `var(--iris-900)` | #21194A |
| color-text-nav | `var(--iris-900)` | #21194A |
| color-nav-selected | `var(--iris-200)` | #D0D0F8 |
| color-table-header | `var(--iris-100)` | #E8E8FF |
| color-table-row-hover | `var(--iris-50)` | #F4F5FF |
| color-border-subtle | `var(--iris-200)` | #D0D0F8 |
| color-accent | `var(--mint-800)` | #027971 |

## Iris Clear / 清透中性

| 场景 | 前景 | 背景 | 对比度 |
|---|---|---|---:|
| 主按钮文字 | #FFFFFF | #665FAF | 5.50:1 |
| 主按钮悬停 | #FFFFFF | #4E4299 | 8.19:1 |
| 一级导航文字 | #2C3B4D | #FFFFFF | 11.41:1 |
| 普通导航图标 | #2C3B4D | #FFFFFF | 11.41:1 |
| 选中导航文字 | #2C3B4D | #E8E8FF | 9.47:1 |
| 选中子菜单文字/图标 | #36465A | #E8E8FF | 7.99:1 |
| 菜单分组 | #4E5F73 | #FFFFFF | 6.55:1 |
| 平台名称 | #1B2632 | #FFFFFF | 15.33:1 |
| 内容标题 | #1B2632 | #F5F7F9 | 14.27:1 |
| 表格正文 | #36465A | #FFFFFF | 9.63:1 |
| 表格行悬停文字 | #36465A | #F4F5FF | 8.87:1 |
| 输入占位文字 | #4E5F73 | #FFFFFF | 6.55:1 |
| 输入边框 | #738293 | #FFFFFF | 3.93:1 |
| 表格操作链接 | #4E4299 | #FFFFFF | 8.19:1 |
| 普通按钮/图标 | #4E4299 | #FFFFFF | 8.19:1 |

| 关键语义 | Token | 色值 |
|---|---|---|
| color-bg-navigation | `var(--white)` | #FFFFFF |
| color-bg-page | `var(--navy-50)` | #F5F7F9 |
| color-bg-surface | `var(--white)` | #FFFFFF |
| color-brand-default | `var(--iris-500)` | #665FAF |
| color-brand-hover | `var(--iris-600)` | #4E4299 |
| color-text-primary | `var(--navy-900)` | #1B2632 |
| color-text-nav | `var(--navy-800)` | #2C3B4D |
| color-nav-selected | `var(--iris-100)` | #E8E8FF |
| color-table-header | `var(--navy-50)` | #F5F7F9 |
| color-table-row-hover | `var(--iris-50)` | #F4F5FF |
| color-border-subtle | `var(--navy-200)` | #DADEE3 |
| color-accent | `var(--mint-800)` | #027971 |

## 使用

每套文件夹中的 tokens.json 为唯一编辑源，tokens.css 为生成结果。将其中一套 CSS 及 JSON 放入 Demo 的测试副本（与 sidebar-demo.html 同目录），无需修改 HTML。正式选定后再整合主题管理；不建议覆盖当前金色主分支。

功能色校验：四个功能色全量基础色阶及明暗功能映射与 V10 原始 JSON 一致。Mint 仅作为可选辅助强调色，当前 Demo 不强制将其用于业务状态。

## 实际 Demo 检查

使用原 Demo HTML 字节完全一致的测试副本分别加载 CSS，在 Chrome 1920×1080 渲染并检查初始展开状态；未修改实际 HTML。原始参考图片无法再次读取像素，因此方案沿用此前讨论的紫雾柔和、白底清透方向，而非逐像素复刻参考图。未进行全交互状态回归。
