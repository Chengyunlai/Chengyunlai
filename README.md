# Hi, I'm Cheng 👋

> 向明天出发 · Towards tomorrow · 明日へ向かって

我喜欢把陌生的东西一点点摸清楚，再把它做成能用、顺手，也有美感的产品。
最近主要在探索 **Agent 如何可靠地工作**、**开发者工具如何减少操作负担**，以及 **软件如何拥有更好的交互与表达**。

[个人网站与文章](https://www.chengyunlai.top) · [掘金](https://juejin.cn/user/391873608037390) · [开源贡献](#开源贡献)

## 我在做什么

<table>
<tr>
<td width="280" valign="top">
<a href="https://github.com/Chengyunlai/my-ssh"><img src="https://raw.githubusercontent.com/Chengyunlai/my-ssh/master/docs/screenshots/02-terminal.png" alt="MySSH 桌面终端" width="260" /></a>
</td>
<td valign="top">
<h3>MySSH · 服务器工作区</h3>
<p>在一个应用里处理终端、远程文件、监控与数据库。桌面版与终端版共用 SSH / SFTP 核心，通过插件扩展能力。</p>
<p><strong>我在意：</strong>从连接到完成工作的连续体验，以及桌面、TUI 与插件之间清晰的职责边界。</p>
<p><a href="https://github.com/Chengyunlai/my-ssh">源码与功能</a> · <a href="https://github.com/Chengyunlai/my-ssh/releases">下载安装</a> · <a href="https://github.com/Chengyunlai/my-ssh-plug">插件市场</a></p>
</td>
</tr>
</table>

### Ops Agent · 先看见证据，再解释集群问题

本地运行的 Kubernetes 终端工作台，把资源监盘、Pod 日志与 AI 诊断放在一起。当前重点是只读监控与诊断，人工操作保留独立入口。

**我在意的部分：** Agent 的结论能回到真实集群证据，工具能力与权限由宿主约束。

[源码](https://github.com/Chengyunlai/ops-agent) · [使用文档](https://chengyunlai.github.io/ops-agent/) · [下载安装](https://github.com/Chengyunlai/ops-agent/releases)

### Learn Agent Harness · 把 Agent 的运行机制拆开学

用 Python 逐课实现 Agent Loop、工具分发、权限、上下文、记忆、任务与协作机制。每课从可运行的调用入口开始，再沿核心代码理解执行过程，配套文章与验证示例。

**我在意的部分：** 不只看懂概念，还能运行、观察，并解释每一步为什么发生。

[代码与课程](https://github.com/Chengyunlai/learn-agent-harness) · [配套小册](https://www.chengyunlai.top/zh/books/learn-claude-code) · [Agent 学习与项目导航](https://github.com/Chengyunlai/agent-blueprint)

<table>
<tr>
<td width="280" valign="top">
<a href="https://github.com/Chengyunlai/cloud-platter"><img src="https://raw.githubusercontent.com/Chengyunlai/cloud-platter/main/docs/images/cloud-platter-desktop.jpg" alt="CloudPlatter 胡桃木唱机桌面" width="260" /></a>
</td>
<td valign="top">
<h3>CloudPlatter · 桌面唱机</h3>
<p>让随网易云音乐曲目变化的封面、黑胶与唱臂留在 Mac 桌面，保留熟悉的播放器与操作习惯。目前处于原型与兼容性验证阶段。</p>
<p><strong>我在意：</strong>有氛围感的视觉与克制的动效，让日常使用软件也有一点乐趣。</p>
<p><a href="https://github.com/Chengyunlai/cloud-platter">源码与预览</a></p>
</td>
</tr>
</table>

## 持续探索的方向

| 方向 | 我想弄清楚的问题 | 相关实践 |
| --- | --- | --- |
| Agent 工程 | 模型、工具、权限与上下文怎样组成可控的执行过程？ | [Learn Agent Harness](https://github.com/Chengyunlai/learn-agent-harness) · [Agent Blueprint](https://github.com/Chengyunlai/agent-blueprint) |
| 开发者工具 | 怎样让远程开发与运维少一点重复操作，多一点连续体验？ | [MySSH](https://github.com/Chengyunlai/my-ssh) · [Ops Agent](https://github.com/Chengyunlai/ops-agent) |
| 交互与视觉 | 怎样把“能用”继续打磨成好看、顺手、有呼吸感？ | [CloudPlatter](https://github.com/Chengyunlai/cloud-platter) · [Lai Simply Blog](https://github.com/Chengyunlai/lai-simply-blog) |
| 知识与工程表达 | 怎样把一次探索留下来，让人和 AI 都容易理解与接手？ | [Build It Up](https://github.com/Chengyunlai/build-it-up) · [个人文章](https://www.chengyunlai.top) |

## 开源贡献

我也会沿着自己使用工具时遇到的问题，向上游提交修复。这里选取有具体问题与改动记录的 PR，按合并时间排列。

| 时间 | 项目 | 贡献 | 状态 |
| --- | --- | --- | --- |
| 2026-09 | Dashi Taskboard | [限定 taskctl 工作流的适用范围，避免技能误用](https://github.com/chuspeeism/dashi-taskboard/pull/382) | 已合并 |
| 2026-09 | Juejin Usage | [同时扫描 WorkBuddy 国内版与国际版目录，补齐用量统计](https://github.com/juejin-cn/juejin-usage/pull/139) | 已合并 |
| 2026-09 | Juejin Usage | [发现多个 Codex 数据目录，补齐切换配置后遗漏的会话](https://github.com/juejin-cn/juejin-usage/pull/72) | 已合并 |
| 2026-08 | Dashi Taskboard | [安全渲染 Markdown 中的 Mermaid 图表](https://github.com/chuspeeism/dashi-taskboard/pull/120) | 已合并 |
| 2026-08 | Dashi Taskboard | [通过默认浏览器打开 HTTP / HTTPS Markdown 链接](https://github.com/chuspeeism/dashi-taskboard/pull/126) | 已合并 |

另有 [LiteParse 并排表格分离修复](https://github.com/run-llama/liteparse/pull/392) 正在评审：从 PDF 几何识别一路验证到公开 Markdown 输出，避免两张独立表格被合成一张。

[全部对外 PR](https://github.com/pulls?q=is%3Apr+author%3AChengyunlai+-user%3AChengyunlai) · [已合并贡献](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AChengyunlai+-user%3AChengyunlai)

<sub>贡献状态核对于 2026-10-28；最新进展以对应 PR 为准。</sub>

## 找我

如果你也在做 Agent、开发者工具，或对交互设计感兴趣，欢迎交流最近在做什么。

- 文章与项目：[chengyunlai.top](https://www.chengyunlai.top)
- 掘金：[Chengyunlai](https://juejin.cn/user/391873608037390)
- 微信：`cyl365T`
