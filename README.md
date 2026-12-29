# Game Ops · 游戏运营看板

把游戏发布数据、玩家评价、优化实验和内容账号放进同一张本地看板。点击游戏卡看各平台数据，翻开优化卡看改动成本、验收条件和 7 天复查进度。

**第一次用，先看成品。** [下载看板 HTML](https://raw.githubusercontent.com/JadeDing395/game-ops-skill/main/assets/index.html) 后用浏览器打开。如果浏览器显示源码，请右键另存为 `index.html`。也可以下载 [Skill 安装包](https://github.com/JadeDing395/game-ops-skill/raw/refs/heads/main/dist/game-ops.zip)，解压后双击 `assets/index.html`。无需登录或安装 Python 即可体验六个栏目。预览中的游戏、数字和反馈均为虚构，演示数据不会写入个人档案。

![示例看板，展示平台汇总和三张可翻面的游戏卡](docs/preview.jpg)

## 安装到你的助手

### WorkBuddy 桌面版

1. 下载 [game-ops.zip](https://github.com/JadeDing395/game-ops-skill/raw/refs/heads/main/dist/game-ops.zip)，保留 ZIP 格式。请使用这里的技能包，仓库源码压缩包还包含文档和额外目录。
2. 在「技能 → 添加技能 → 上传技能」中选择该文件。打开「已安装」，确认游戏运营看板已启用。[WorkBuddy 官方说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)
3. 新建本机任务，发送下面这句话。

> 使用 game-ops 打开游戏运营看板。先让我看到可翻面的示例，再从网页选择要连接的平台。请带我登录，核对账号，读取可用数据后打开我的个人看板。

**让 WorkBuddy 带你登录。** 先让它用内置浏览器打开所选平台的创作者后台，扫码由你完成。若想复用已登录的 Chrome 或 Edge，在「设置 → 智能体 → 浏览器操控」为对应浏览器安装并连接 WorkBuddy 扩展，再让它读取你打开的后台标签页。[浏览器操控说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Right-Sidebar)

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

## 从示例切换到自己的数据

1. 在「发布平台」里选择游戏渠道或内容账号。目录包括 14 个游戏渠道和 4 个内容平台。部分入口是官网或文档，未确认的地址会单独标明。目录列出可跟踪的渠道，不代表每个平台都内置了数据接口。
2. 由助手启动「连接」模式后，点击「打开官方页面登录」，自行完成扫码或授权，返回看板点「已登录，通知助手同步」。页面只向本机助手传回平台选择。直接打开的离线预览提供「复制同步指令」，粘贴给助手即可。
3. 助手通过本人授权的浏览器或连接器核对账号、作品和统计时间。无法访问登录窗口时，可使用官方导出文件交给助手处理。不要提供密码、验证码、Cookie 或令牌。
4. 首次成功同步后，打开助手返回的「游戏运营看板.html」。那里只展示你的数据。原始预览文件始终保留示例。继续接入其他平台时重复上述步骤即可。

个人看板需要本机 Python 3.9+，使用标准库。页面按最近一次成功同步生成。手动刷新由助手执行，每小时同步还需要宿主提供定时任务。各平台更新和结算时间可能不同。参见 [运行与排错](INSTALL.md) 和 [指标说明](references/sources.md)。

## 隐私

每位使用者连接自己的账号。生成的 HTML 含有本人的运营数据，留在个人设备上。分享时只发仓库链接或安装包。助手读取数据时还需遵循所在产品的隐私设置。

## License

**© 2026 [JadeDing395](https://github.com/JadeDing395) · [Game Ops 自用许可 1.0](LICENSE)**

个人和团队可以免费安装、内部修改，用于运营自己的游戏和内容账号，包括有收入的游戏。请保留作者署名、版权声明、原仓库链接和许可。欢迎直接分享[原仓库](https://github.com/JadeDing395/game-ops-skill)。

未经书面许可，不得换名发布、重新打包分发、转售或对外提供服务。需要其他授权时请[联系作者](https://github.com/JadeDing395/game-ops-skill/issues/new)。这是自定义许可，完整条款以 LICENSE 为准。[GitHub 服务条款](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#5-license-grant-to-other-users)已授予的站内权利不受影响。
