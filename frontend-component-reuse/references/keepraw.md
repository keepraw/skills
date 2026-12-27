# Keepraw 接入与适配

## 先确定适用范围

- 检查页面入口、共用组件、主题提供器、已有样式与版本记录。已有项目沿用当地约定。其他品牌只复用选型与测试流程。新建且没有指定视觉的自用界面采用 Keepraw 控件和排版，页面结构按当前任务设计。用户给出的参考、产品独立规范与项目约束优先。
- [Keepraw Fly](https://github.com/keepraw/brand/tree/main/products/fly) 有自己的航空视觉。先读产品规范和实际界面。其他产品也先查 `products/<产品>`。不要因项目名带 Keepraw 就替换其主题。
- [Web 规范](https://github.com/keepraw/brand/tree/main/design-system) · [组件与状态](https://github.com/keepraw/brand/blob/main/design-system/components.md) · [中文排版](https://github.com/keepraw/brand/blob/main/design-system/typography.md) · [组件画廊](https://github.com/keepraw/brand/blob/main/design-system/gallery.html) · [品牌规则](https://github.com/keepraw/brand)。仅在品牌适用且需要标志时使用对应产品的正式原件。浅底用 light，深底用 dark，组合标志高至少 24px，四周留一个火芯直径。禁止把标志默认附加到别的产品。

## Web 接入

1. 已有版本以项目为准。检查样式入口和 `VERSION` 等来源记录，核对 `kr-ui` 与实际加载顺序。避免双份 CSS、全站重置和在通用源文件里修业务样式。单项修复保持当前版本。
2. 新接入时优先从用户指定版本或已核实的同一份 `keepraw/brand` 提交获取 `design-system/theme.css` 和 `design-system/components.css`。随应用本地打包，记录完整提交号。更新时两个文件一起核对，保留现有定制。若发现内容与声明版本不同，先看差异。
3. 离线或缺少上游时可直接复制 Skill 内 `assets/keepraw/` 下的两个 CSS 到项目静态目录，来自 [固定快照](https://github.com/keepraw/brand/tree/f83dff9a1736e9657e83130eb316a295405ab1a6/design-system) `f83dff9a1736e9657e83130eb316a295405ab1a6`。标明使用此版本，避免称其为最新。不要在运行时引用 Skill 路径或在线 raw 文件。
4. 在基础模板或前端入口依次加载主题、组件、项目适配样式。简中用 `lang="zh-CN"`，繁中用 `zh-TW` 或 `zh-Hant`，其他语言沿用项目语言。对根或局部容器设置 `class="kr-ui"`。把跟随系统解析为 `data-theme="light"` 或 `"dark"`，响应系统变化和用户覆盖。主题表包含 `:root` 规则，在已有外部品牌页面先处理作用域。
5. 为 Portal、Teleport、Shadow DOM 或 iframe 检查真实渲染位置。浮层要拿到相同主题、语言、字体和变量。优先使用组件库提供的挂载点、部件类、主题 API 或 CSS 变量。不要靠随机生成的选择器覆盖样式。保留事件、ref、ARIA、禁用和焦点属性。不要给已有控件重复包一层同类交互。

```html
<link rel="stylesheet" href="./keepraw/theme.css">
<link rel="stylesheet" href="./keepraw/components.css">
<main class="kr-ui" lang="zh-CN">
  <h1 class="kr-page-title">交易明细</h1>
  <div class="kr-table-wrap" role="region" aria-label="账单明细" tabindex="0">
    <table class="kr-table" aria-label="账单明细">
      <thead><tr><th scope="col">状态</th><th scope="col" class="kr-number">原币金额</th></tr></thead>
      <tbody><tr><td><span class="kr-badge" data-tone="pending">待复核</span></td>
        <td class="kr-number">HKD 1,280.00</td></tr></tbody>
    </table>
  </div>
</main>
```

## 组件与样式

| 需求 | 已有约定 |
| --- | --- |
| 按钮和按钮组 | `kr-button` 默认次要，`data-variant` 取 `primary / tertiary / danger`。高度常规 36、`compact` 28、`icon` 32px。图标按钮命名，`kr-actions` 可换行。窄屏留足触摸空间。 |
| 输入、选择、验证 | `kr-field` 关联 `kr-label` 和 `kr-input / kr-select`。校验失败设置 `aria-invalid`、`aria-describedby` 和 `kr-validation`，定位首个错误。 |
| 导航 | `kr-nav`，页链接标 `aria-current="page"`。桌面 `data-layout="rail"` 宽 240px。小屏重排。 |
| 表格、分页 | `kr-table-wrap` 内放 `kr-table`，排序列用 `aria-sort`，数值表头与列用 `kr-number`。`nav.kr-pagination` 提供记录范围、总数与边界禁用。 |
| 状态、提示 | `kr-badge / kr-alert` 用 `data-tone` 对应 `success / warning / error / info / pending`，明确写出状态文字。 |
| 详情和确认 | `aside.kr-detail` 窄屏下移，`dialog.kr-dialog` 配合 `showModal()`。确认框标明对象与后果，危险操作默认聚焦取消。打开 `assets/confirm.html` 可离线试双层弹窗，仅操作演示数据。 |
| 原始记录 | `pre.kr-evidence` 中按文本转义显示原文。编号和代码用 `kr-mono`，避免将日志作为 HTML 渲染。 |
| 空与加载 | `kr-empty` 给出原因和恢复动作。`kr-loading` 提供状态文字，忙碌按钮使用 `disabled` 和 `aria-busy`，失败后允许重试。 |

- 读取 `--kr-color-*` 语义变量。浅色页面底色为中性灰 #f3f4f6，卡片取 `surface-elevated`，控件取 `surface-input`。赭红 #c8553d 只用于正式标志的火芯。危险操作用错误色。阴影只用于浮层和弹窗。
- 使用 `--kr-font-ui`、`--kr-font-mono` 和 `--kr-type-*`。类型变量同时含字号和行高，放入 `font` 简写。正文 14/22、表格 13/20、页面标题 24/34。保留缩放和字体回退。金额带币种，保留精度和负号。无其他约定时日期用 YYYY-MM-DD，时间到秒，明确时区。
- 采用 `--kr-space-*` 的 4、8、12、16、20、24、32、40、48px 间距。标签、控件、面板依次取 4、6、8px 圆角。焦点外框 2px、偏移 2px。普通文字在两种主题下检查 4.5∶1 对比度。状态、进入、退出动效取 100、180、120ms，跟随减少动态效果偏好。

```css
.kr-ui .lookup-popup {
  font: 400 var(--kr-type-body) var(--kr-font-ui);
  color: var(--kr-color-on-surface);
  background: var(--kr-color-surface-elevated);
  border: 1px solid var(--kr-color-border);
  border-radius: var(--kr-radius-md);
  padding: var(--kr-space-2);
  box-shadow: var(--kr-shadow-overlay);
  transition: opacity var(--kr-motion-enter) ease-out;
}
```

## 其他平台

[WinUI 3 规范](https://github.com/keepraw/brand/tree/main/design-system/winui) 使用平台控件。在 `XamlControlsResources` 之后合并锁定版本的 `KeeprawTheme.xaml`，颜色用 `ThemeResource`，字号、边距和样式用 `StaticResource`。`KeeprawFlushInput.xaml` 仅用于局部平铺输入区。按钮与开关沿用 WinUI 专用资源，`ContentDialog` 继承所属页面的 `XamlRoot` 和主题。实际检查键盘、高对比度与显示缩放。其他原生平台按语义映射现有主题资源，沿用各自导航、输入法、焦点与读屏机制。
