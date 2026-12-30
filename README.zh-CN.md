# Game Ops · 游戏运营看板

[English](README.md) · 中文　｜　看板根据浏览器语言显示中英文，可在右上角手动切换。

把游戏发布数据、玩家评价、优化实验和内容账号放进同一张本地看板。点击游戏卡看各平台数据，翻开优化卡看改动成本、验收条件和 7 天复查进度。

**第一次用，先看成品。** [下载看板 HTML](https://raw.githubusercontent.com/JadeDing395/game-ops-skill/main/assets/index.html) 后用浏览器打开。如果浏览器显示源码，请右键另存为 `index.html`。也可以下载 [Skill 安装包](https://github.com/JadeDing395/game-ops-skill/raw/refs/heads/main/dist/game-ops.zip)，解压后双击 `assets/index.html`。无需登录或安装 Python 即可体验六个栏目。预览中的游戏、数字和反馈均为虚构，演示数据不会写入个人档案。

![示例看板，展示平台汇总和三张可翻面的游戏卡](docs/preview.zh-CN.jpg)

## 连接小红书，不用在两个窗口重复登录

**有两条路径，选一条即可。** 已经用 WorkBuddy 的人可以直接用它的独立浏览器能力。希望脱离助手操作的用户可以用本包的本机同步扩展。

- **用 WorkBuddy**　按照[官方浏览器说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Right-Sidebar)，在「设置 → 智能体 → 浏览器操控」为已经登录的 Chrome 或 Edge 安装 WorkBuddy 扩展，点扩展图标确认连接。让助手在原标签页同步。右侧内置浏览器有自己的登录状态。
- **直接回传看板**　解压后双击 Mac 的 `GameOps.command` 或 Windows 的 `GameOps.cmd`。按[一次性设置](INSTALL.zh-CN.md#小红书本机同步)加载 `xhs-browser` 文件夹。在看板的「发布平台」选择「小红书」或「小红书小工具」，保持连接弹窗打开，点击工具栏的「Game Ops · 小红书同步」。核对返回的账号和数据后点「确认导入」。无需回到聊天框。
- **自动刷新**　GameOps 启动窗口保持运行时，同一台电脑、同一系统用户的助手更新同一档案后，连接页自动刷新。离线预览不会跟着更新。浏览器扩展按次读取，不会因为登录就持续监控账号。

## 连接 TapTap Play

**先在本机解压安装包。** Mac 双击 `TapTap.command`，Windows 双击 `TapTap.cmd`。需要 Python 3.9+ 和 Node.js 18+。也可以让 WorkBuddy 在本机运行下方指令。连接期间请保留启动窗口。

> 使用 game-ops 的 TapTap Play 自动导入，在本机启动 TapTap.command 或 TapTap.cmd，打开连接页。不要只打开官网首页。

1. 在看板点「连接并导入」。首次使用会从 [TapTap Play 官方站点](https://play.taptap.com/create/) 下载并运行创作工具。
2. 点击「前往 TapTap Play 确认授权」，在官方页面核对创作者账号、权限并自行决定是否允许。**官方工具的默认权限包含游戏发布**。该导入流程只调用身份核对、授权、作品清单及统计查询，不执行发布。若不接受该授权，请改用官方数据导出。
3. 在官方页面确认后，回到看板等待自动导入。页面会切换到个人看板，显示本账号已上线的游戏以及今天、近 7 天、近 30 天的可见数据。无须复制同步指令或安装浏览器扩展。账号没有已上线作品时显示空状态。

仅在普通官网登录不会建立创作工具授权。此流程使用[官方设备授权](https://play.taptap.com/create/#signing-in)，可在 Chrome、Edge 等浏览器完成。每个本机档案独立保存授权，不读取浏览器 Cookie。连接页、官方授权链接及个人档案请勿转发。遇到旧页面或断线，见 [恢复导入](INSTALL.zh-CN.md)。

## 安装到你的助手

### WorkBuddy 桌面版

1. 下载 [game-ops.zip](https://github.com/JadeDing395/game-ops-skill/raw/refs/heads/main/dist/game-ops.zip)，保留 ZIP 格式。请使用这里的技能包，仓库源码压缩包还包含文档和额外目录。
2. 在「技能 → 添加技能 → 上传技能」中选择该文件。打开「已安装」，确认游戏运营看板已启用。[WorkBuddy 官方说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)
3. 新建本机任务，发送下面这句话。

> 使用 game-ops 打开游戏运营看板。先让我看到可翻面的示例，再从网页选择要连接的平台。请带我登录，核对账号，读取可用数据后打开我的个人看板。

**其他平台的浏览器登录。** 优先复用已登录的 Chrome 或 Edge。在「设置 → 智能体 → 浏览器操控」为对应浏览器安装并连接 WorkBuddy 扩展，再让它读取你打开的后台标签页。[浏览器操控说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Right-Sidebar)

已经让 WorkBuddy 克隆过仓库？克隆只会下载文件。可以按上面步骤安装，或在仓库目录让它执行下面这段话。

> 检查当前仓库的本地修改，安全更新到最新 main，遇到冲突保留我的修改。读取 SKILL.md，用系统浏览器打开 assets/index.html，沿用原模板，不要重新生成网页。需要真实同步时使用 scripts/board.py connect --profile private。

### Codex

在终端执行以下命令，将整个目录放入[个人技能目录](https://developers.openai.com/codex/skills/)。也可手动将安装包解压到 `~/.agents/skills/game-ops/`，确认该目录直接包含 `SKILL.md`。

```sh
git clone https://github.com/JadeDing395/game-ops-skill.git "$HOME/.agents/skills/game-ops"
```

打开新会话，输入 `$game-ops 打开示例看板，带我连接平台`。若未出现，重启 Codex 后再试。

### Claude Code

在终端执行以下命令，或把安装包解压到 `~/.claude/skills/game-ops/`。[Claude Code 官方说明](https://code.claude.com/docs/en/skills)

```sh
git clone https://github.com/JadeDing395/game-ops-skill.git "$HOME/.claude/skills/game-ops"
```

在 Claude Code 中输入 `/game-ops 打开示例看板，带我连接平台`。这里的安装方式适用于能访问本机文件、运行脚本的 Claude Code。

## 各平台接入方式

| 渠道 | 可以做到什么 |
| --- | --- |
| TapTap Play | 本机工具授权后自动读取作品和统计。已有授权可重复刷新。 |
| 小红书、小红书小工具 | 浏览器扩展可读取首页笔记概览或已发布小工具列表。逐篇笔记和详细窗口由助手核实。 |
| 网易神游、B 站、抖音、X | 助手读取获授权的后台或个人主页。每个平台单独核实账号和可见指标。 |
| Google Playground、Roblox Build | 进入 [Your Games](https://playground.google/yourgames) 或 Creator Hub，核对已发布作品。可能需要本人验证身份。 |
| B 站 Toy、抖音小站、抖音兴趣卡、腾讯游点灵、YouTube Playables、TapTap Maker、Unity Spark、Meta Horizon | 提供官网、创作中心或文档入口。需核实具体统计页与权限，无法读取时使用官方导出。 |
| 网易星匣 | 尚未确认独立后台。先核对网易神游中的作品，避免重复计入。 |

以上渠道均可以在看板中按平台记录数据。只有 TapTap Play 内置独立授权导入。小红书可在用户操作下用浏览器扩展读取。其余渠道由助手核验。

## 从示例切换到自己的数据

1. 在「发布平台」里选择游戏渠道或内容账号。目录包括 14 个游戏渠道和 4 个内容平台。部分入口是官网或文档，未确认的地址会单独标明。目录列出可跟踪的渠道，不代表每个平台都内置了数据接口。
2. TapTap Play 按上面的自动导入步骤操作。小红书按上面的两条路径任选其一。其他平台请助手在已授权的原浏览器里同步。
3. 助手通过本人授权的浏览器或连接器核对账号、作品和统计时间。无法访问登录窗口时，可使用官方导出文件交给助手处理。不要提供密码、验证码、Cookie 或令牌。
4. 首次成功同步后，打开助手返回的「游戏运营看板.html」。那里只展示你的数据。原始预览文件始终保留示例。继续接入其他平台时重复上述步骤即可。

基础看板使用 Python 3.9+ 标准库。TapTap Play 自动导入另需 Node.js 18+。页面按最近一次成功同步生成。TapTap Play 连接窗口仍在运行时，可从导入后的页面再次刷新。小红书可以按次导入。每小时同步还需要宿主提供定时任务。各平台更新和结算时间可能不同。参见 [运行与排错](INSTALL.zh-CN.md) 和 [指标说明](references/sources.zh-CN.md)。

## 隐私

每位使用者连接自己的账号。生成的 HTML 含有本人的运营数据，留在个人设备上。分享时只发仓库链接或安装包。助手读取数据时还需遵循所在产品的隐私设置。

## License

**© 2026 [JadeDing395](https://github.com/JadeDing395) · [Game Ops 自用许可 1.0](LICENSE)**

个人和团队可以免费安装、内部修改，用于运营自己的游戏和内容账号，包括有收入的游戏。请保留作者署名、版权声明、原仓库链接和许可。欢迎直接分享[原仓库](https://github.com/JadeDing395/game-ops-skill)。

未经书面许可，不得换名发布、重新打包分发、转售或对外提供服务。需要其他授权时请[联系作者](https://github.com/JadeDing395/game-ops-skill/issues/new)。这是自定义许可，完整条款以 LICENSE 为准。[GitHub 服务条款](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#5-license-grant-to-other-users)已授予的站内权利不受影响。
