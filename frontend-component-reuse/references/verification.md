# 交互验收

按改动选场景，用项目现有的测试框架和可用的真实浏览器或目标端运行。优先复现旧行为，用同样输入回归。复现与验收优先沿用已有用例，补一条能抓住原故障的测试。只做审查时使用临时测试或隔离副本，保持项目不变。测试请求指向本地模拟接口。删除、扣款、发送、上传、轮换密钥等操作用可计数的模拟请求验证，拦截出站写入，禁止拿真实业务数据试操作。

## 必测路径

1. 验证主路径与取消、失败、重试。检查控制台、页面错误、网络次数、状态恢复和刷新后的一致性。确认旧响应不会覆盖新查询。对按钮连点和回车重复提交检验实际调用次数。
2. 桌面与窄屏运行同一任务。Keepraw Web 用 1440、1024、390px 做主断点，检查浅色与深色、长中文、完整金额、放大、减少动效和触摸。核对内容和焦点可见、横滚局限于宽表、浮层跟随滚动和缩放。真实设备、触摸模拟和仅改窗口宽度分开报告。
3. 从触发点开始用键盘打开、操作、取消和再次打开。核对 Tab、Shift+Tab、Enter、Escape、适用的方向键、焦点返回、按钮名称和状态播报。查看可访问性树，不把自动检查当成真实读屏器验证。按 [WAI-ARIA 模式](https://www.w3.org/WAI/ARIA/apg/patterns/) 核对控件语义。
4. 运行项目约定的关联测试、类型检查和构建。SSR 项目覆盖刷新首屏与客户端接管。原生端检查平台返回操作、输入法遮挡、焦点、字号和主题。用户明确限制测试时遵从限制并说明范围。

## 重点边界

| 控件 | 检查动作与预期 |
| --- | --- |
| [模态框](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | 打开详情再确认。首焦点在弹窗内，危险操作默认取消。Tab 循环不能进入背景控件。一次 Esc 仅关顶层，焦点回上一层触发点。重新打开清除旧确认值。取消与默认回车发出 0 次变更，明确确认发出 1 次。触发器消失时选相邻合理目标。 |
| 组合框、菜单、命令、页签 | 输入法组词时回车不触发命令，异步结果乱序不回退。选中 ID 与文字一致。方向键、禁用项、无结果、焦点移出和弹窗内 Portal 正常。 |
| 表单、文件、OTP | 必填与服务端错误关联，提交失败保留输入，重复选同一文件、混合文件、超限、取消再试、前导零、整段粘贴和退格可用。 |
| 表格、日期、虚拟列表 | 空数据、跨页选择、最后一页删除、改变筛选回第一页、未选完的范围、闰日、跨年和时区。核对导出条件与显示范围。验证虚拟行复用不会串值或弄丢焦点。 |
| 拖拽、轮播、通知、动效 | 键盘与单指替代操作可达。取消或保存失败恢复原顺序。滚动无误触，减少动效可用。确认重复挂载后仍只有一个通知及一组监听。 |

## 可执行的基准场景

使用已有 Playwright 环境，打开 Skill 的 `assets/confirm.html` 或由本地静态服务提供该文件。该示例只验证原生实现。接入业务后必须在目标页面用实际控件和模拟接口重跑。参考 [设备模拟](https://playwright.dev/docs/emulation) 和 [断言](https://playwright.dev/docs/api/class-locatorassertions)。

```ts
// page 已打开示例，expect 取自 @playwright/test
const detail = page.getByRole('button', { name: '查看详情', exact: true })
const exclude = page.getByRole('button', { name: '排除记录', exact: true })
await detail.click()
for (const key of ['Escape', 'Enter']) {
  await exclude.click()
  await expect(page.getByRole('button', { name: '取消', exact: true })).toBeFocused()
  await page.keyboard.press(key)
  await expect(page.locator('dialog[open]')).toHaveCount(1)
  await expect(exclude).toBeFocused()
  await expect(page.locator('#result')).toHaveText('待复核')
}
await exclude.click()
await page.getByRole('button', { name: '确认排除', exact: true }).click()
await expect(detail).toBeFocused()
await expect(page.locator('#result')).toContainText('已排除')
```

保留实测环境、关键断言和结果。某项无法运行时写明原因、已用的替代检查和仍未知的行为。示例跑通只覆盖示例，构建通过只覆盖构建。
