# Keepraw Skills

在 Codex 中复用前端组件、接入设计系统、检查交互细节。每个 Skill 独立安装，按项目需要选用。

| Skill | 适合的任务 |
| --- | --- |
| [frontend-component-reuse](./frontend-component-reuse/SKILL.md) | 开发页面、给现有项目添加功能、审查手写组件、修复键盘和移动端交互 |

## 安装

在 **Codex 对话框**中粘贴下面这段话。使用自己的账号即可，公开目录可以直接读取。

```text
$skill-installer 请从 https://github.com/keepraw/skills/tree/main/frontend-component-reuse 安装 frontend-component-reuse。
```

安装后，在 Codex CLI 或 IDE 扩展里输入 `/skills`，或输入 `$` 搜索 `frontend-component-reuse`。如果当前会话尚未显示，打开新会话再试。

## 使用

在需求前写上 `$frontend-component-reuse` 就能明确调用。以下示例可以单独复制。

**审查现有项目，只给建议**

```text
$frontend-component-reuse 检查当前项目前端，找出重复实现的组件。按影响列出代码位置、复现步骤和复用建议，先不要改文件。
```

**给现有页面增加功能**

```text
$frontend-component-reuse 给账单页增加日期范围筛选。沿用现有主题和服务端分页，切换日期后回到第一页。测试跨月、清空筛选和手机窄屏。
```

**新建 Keepraw 风格的页面**

```text
$frontend-component-reuse 用 Keepraw 设计系统做一个服务器管理页，支持列表、详情和删除确认。用模拟接口验证 Esc 只关闭顶层弹窗，默认回车不会删除记录。
```

## 它如何选组件

先查项目已有组件和依赖，再看浏览器或目标平台的原生控件。确有交互缺口时，核对候选库的版本、API 和维护情况。最后只为未覆盖的业务行为写定制代码。安装 Skill 本身不会给项目批量添加前端依赖。

已有项目沿用现有设计和技术栈。新建且未指定风格的自用界面默认采用 [Keepraw Design System](https://github.com/keepraw/brand/tree/main/design-system)。要用其他风格，可直接在需求中指定。

- [组件选型与 API 索引](./frontend-component-reuse/references/components.md) 包含表格、日历、组合框、上传、拖拽、通知、富文本和图表等场景。
- [Keepraw 接入指南](./frontend-component-reuse/references/keepraw.md) 说明主题、中文排版、控件样式和内置 CSS 的来源版本。
- [交互验收清单](./frontend-component-reuse/references/verification.md) 覆盖键盘、焦点、触摸、深色模式和异常状态。下载后可在浏览器打开 [双层弹窗示例](./frontend-component-reuse/assets/confirm.html)，用本地演示数据体验。
- [组件扫描脚本](./frontend-component-reuse/scripts/inventory.py) 使用 Python 3 标准库，只读扫描项目。有需要时可运行，未安装 Python 也可以让 Codex 直接检查源码。

## 手动安装

如果环境中没有 `$skill-installer`，可[下载 ZIP](https://github.com/keepraw/skills/archive/refs/heads/main.zip)。解压后只复制里面的 `frontend-component-reuse` **整个文件夹**。从下表选一个目标位置，保留 `assets`、`references`、`scripts` 和 `agents`。

| 使用范围 | 复制后入口文件的位置 |
| --- | --- |
| Windows 当前用户的所有项目 | `%USERPROFILE%\.agents\skills\frontend-component-reuse\SKILL.md` |
| macOS / Linux 当前用户的所有项目 | `~/.agents/skills/frontend-component-reuse/SKILL.md` |
| 仅当前项目 | `<项目根目录>/.agents/skills/frontend-component-reuse/SKILL.md` |

避免多套一层 `skills-main`，也不要在用户目录和项目目录重复安装同名 Skill。更新时先确认原安装位置，保留自己的改动，再用新版本完整替换该目录。

[Codex 官方使用说明](https://developers.openai.com/codex/skills/) · [官方安装工具](https://github.com/openai/skills/tree/main/skills/.system/skill-installer)
