# 按需求选组件

把下表作为检索入口。只查相关行。沿用项目已有体系，同一能力选择一套实现。没有合适行时，按行为、平台和版本查官方文档及发布记录，再应用同一组判断。表中 API 是定位文档的关键词，落地时用目标版本核实。

## 交互、导航与反馈

| 需求 | 优先复用 | 增加库的具体理由与入口 |
| --- | --- | --- |
| 模态、危险确认 | [原生 dialog](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog) 的 `showModal()`、`cancel`、`close` | 复杂嵌套、跨容器或项目已封装时，React 看 [Base UI Dialog](https://base-ui.com/react/components/dialog) 或 [AlertDialog](https://base-ui.com/react/components/alert-dialog) 的 `Root / Portal / Popup`。Svelte 看 [Bits UI](https://www.bits-ui.com/docs/components/dialog) 的 `Dialog.Root`。Angular 看 [CDK Dialog](https://github.com/angular/components/blob/main/src/cdk/dialog/dialog.md) 的 `open`。 |
| 页签、分段切换 | 可分享的页面用路由链接，互斥筛选用单选组 | 真页签需要方向键、激活策略和面板关联。React [Radix Tabs](https://www.radix-ui.com/primitives/docs/components/tabs) 组合 `Root / List / Trigger / Content`。 |
| 下拉、气泡、提示 | 简单非模态内容可看 [Popover](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API)，菜单另查对应键盘模式 | 碰撞、翻转和滚动跟随看 [Floating UI DOM](https://floating-ui.com/docs/computeposition) 的 `computePosition / flip / shift / autoUpdate`。关闭时清理监听。[React 定位包](https://floating-ui.com/docs/react) 选择 `@floating-ui/react-dom`，核对维护公告。定位之外另处理焦点和交互。 |
| 远程搜索、组合框 | 少量固定选项用 select | 多列、异步或可搜索时用 React [React Aria Components](https://react-aria.adobe.com/ComboBox) 的 `ComboBox / ListBox`，Vue [Reka UI](https://reka-ui.com/docs/components/combobox) 的 `ComboboxRoot / Input / Content / Item`。分别维护显示文本、选择 ID 和请求状态。 |
| 全局命令面板 | 少量页面用导航和站内搜索 | 有大量跨页动作、快捷跳转时看 React [cmdk](https://github.com/dip/cmdk) 的 `Command.Dialog / Input / List / Item`。自行绑定快捷键，尊重输入法、可编辑区和权限。 |
| 通知、异步反馈 | 字段错误留在字段旁，重要失败保留可恢复操作，单条状态用可读状态区 | 多条瞬时反馈、撤销、异步更新时看 React [Sonner](https://sonner.emilkowal.ski/getting-started) 的 `Toaster / toast`。沿用项目通知入口，避免重复播报。 |

## 数据与输入

| 需求 | 优先复用 | 增加库的具体理由与入口 |
| --- | --- | --- |
| 排序、筛选、分页 | 语义表格、已有查询和分页。服务端处理全量数据时只渲染当前页 | 复杂列控制、分组、跨页选择时看 [TanStack Table](https://tanstack.com/table/v8/docs/guide/pagination)。v8 React 用 `useReactTable`。服务端分页接 `manualPagination` 和总数，排序与筛选也按各自归属配置，避免二次处理当前页。 |
| 超长列表 | 先分页并测量渲染瓶颈 | 必须连续滚动大量行时看 [TanStack Virtual](https://tanstack.com/virtual/latest/docs/introduction) 的 `useVirtualizer` 等框架适配器，验证动态行高、滚动定位、选择及读屏。 |
| 日期区间、账单周期 | 单日期用日期输入，简单起止可用两个输入 | 多月、范围、禁选和本地化看 [DayPicker](https://daypicker.dev/start) 的 [range 模式](https://daypicker.dev/selections/range-mode)。v10 新项目入口 `@daypicker/react`，旧项目先确认 `react-day-picker` 主版本。定义首尾日、自然日与时区。 |
| 表单、动态字段 | 简单表单用原生约束和既有校验逻辑 | 动态数组、条件字段、复杂错误映射用 [React Hook Form](https://react-hook-form.com/get-started) 或 Vue [vee-validate](https://vee-validate.logaretm.com/v4/guide/composition-api/getting-started/)，分别核对 `useForm`。保留服务端校验。 |
| 验证码 | 单个文本输入加 `autocomplete="one-time-code"`，纯数字才加 `inputmode="numeric"` | 需要分格视觉时看 React [input-otp](https://github.com/guilhermerodz/input-otp) 的 `OTPInput / maxLength / render / slots`。保留前导零、整体粘贴和原生自动填充。 |
| 拖入文件、上传 | 原生 `input type=file` 配合浏览按钮与已有上传接口 | React [Dropzone](https://github.com/react-dropzone/react-dropzone) 用 `useDropzone / getRootProps / getInputProps` 做文件选择。队列、进度和重试看 [Uppy](https://uppy.io/docs/uppy/) 的 `@uppy/core` 加匹配协议的[传输插件](https://uppy.io/docs/xhr-upload/)。服务端仍核对文件。 |
| 富文本编辑 | 纯文本编辑用 textarea，只读原文保持转义 | 需要结构化文档、扩展和选区命令时看 [Tiptap](https://tiptap.dev/docs/editor/getting-started/install/vanilla-javascript) 的 `Editor / StarterKit`。先确定保存格式、粘贴策略、内容净化和迁移。 |

## 操作和展示

| 需求 | 优先复用 | 增加库的具体理由与入口 |
| --- | --- | --- |
| 排序拖拽、看板 | 少量记录可上移下移，保留非拖拽入口 | 触控、键盘和跨容器看 [dnd kit](https://github.com/clauderic/dnd-kit) 目标平台包。[新版 React](https://dndkit.com/react/quickstart) 用 `@dnd-kit/react` 和 `DragDropProvider`，原项目有 `@dnd-kit/core` 时按其对应文档处理。 |
| 画廊、卡片滑动 | 简单横滑用滚动吸附和可见按钮 | 连续循环、惯性和外部控制看 [Embla](https://www.embla-carousel.com/docs/get-started/react) 的 `useEmblaCarousel` 或所用平台入口。提供前后控制，验证首尾和减少动效。 |
| 数字变化 | 静态值用本地化格式和等宽数字 | 高频指标确有过渡需求时看 [NumberFlow](https://number-flow.barvian.me/) 的 `value / format`。保留真实数值、精度和无动效路径。 |
| 报表、图形 | 先判断比较是否用表格更清楚 | 多系列、缩放或联动图表看 [Apache ECharts](https://echarts.apache.org/handbook/en/get-started/) 的 `init / setOption`。提供文本或表格摘要，处理容器尺寸与销毁。 |

## 集成方法

- 辨认工作区和包管理器，用锁文件、已安装包的 `package.json`、导出和类型定义核对解析版本。查该版本文档、维护状态、许可、框架兼容、SSR、样式体积和依赖开销。若只查到最新示例，回查对应标签的 README 或类型。未确认时标明具体缺口。
- 先遵守项目新增依赖和审批约定。下表仅演示已经选定 Sonner 的 React 项目。在拥有该功能的应用内按实际工具选一条，版本按项目策略锁定。其他库将包名换成已核实的安装包名。不要把导入子路径当安装包。保留原锁文件体系，检查变更范围。

| 工具 | 单应用示例 |
| --- | --- |
| npm | `npm install sonner` |
| pnpm | `pnpm add sonner` |
| Yarn | `yarn add sonner` |
| Bun | `bun add sonner` |

```tsx
import { Toaster, toast } from 'sonner'

// 在客户端布局挂载一次，复用项目的通知接口调用。
export function Notifications() {
  return <Toaster />
}
export function saved() {
  toast('已保存筛选条件')
}
```

给包装层传入实际主题，并按目标版本的样式接口映射语义变量。仅在保存成功后调用 `saved`。已有通知函数时替换其内部实现，避免业务代码散落库特有调用。

```tsx
// DayPicker v10 区间选择。按项目语言传入相应 locale，并按设计系统映射部件。
import { useState } from 'react'
import { DayPicker, type DateRange } from '@daypicker/react'
import '@daypicker/react/style.css'

export function StatementPeriod() {
  const [period, setPeriod] = useState<DateRange | undefined>()
  return <DayPicker mode="range" selected={period} onSelect={setPeriod} />
}
```

若使用默认 CSS，在项目适配样式之前加载一次，实际核对选择态、禁用态和深色模式。仅起始日已选时保留中间状态。按业务时区构造日期参数，避免自然日因 UTC 转换偏移。
