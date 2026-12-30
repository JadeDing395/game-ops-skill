# Game Ops

[简体中文](README.zh-CN.md) · [Download the Skill](https://github.com/JadeDing395/game-ops-skill/raw/refs/heads/main/dist/game-ops.zip) · [Setup and troubleshooting](INSTALL.md)

**You shipped a game on three platforms. What should you change next?**

Game Ops gives each game a card. Flip it to compare platform stats, read verified feedback and pick one small change. An experiment card keeps the effort estimate, launch date and success criteria together for a seven-day review.

![Game Ops demo with three fictional games and separate platform totals](docs/preview.jpg)

## Try it in under a minute

1. [Download game-ops.zip](https://github.com/JadeDing395/game-ops-skill/raw/refs/heads/main/dist/game-ops.zip), extract it and open **Start.html**. To jump straight to the demo, open **assets/index.html** in your browser. No account, agent or Python required.
2. Flip **Lighthouse Mail**. Compare TapTap Play and RedNote Mini Tools. Open **Feedback** to see why the first delivery is confusing.
3. Open **Experiments** and flip the matching card. Would lighting up the right roof help players get started? Check the proposed test and the guardrail for playtime.

The demo uses fictional games, feedback and numbers. It never writes to your profile. For a standalone copy, [save the dashboard HTML](https://raw.githubusercontent.com/JadeDing395/game-ops-skill/main/assets/index.html) and open the saved file. GitHub’s source viewer cannot run the demo.

The dashboard starts in Chinese for Chinese browser locales and English otherwise. Use **中文** or **English** in the header to switch. Your choice is stored in the browser when available. Original titles, account names and creator content stay in their original language. Ask your assistant for recommendations in your preferred language.

## Install in an assistant

Choose one local assistant with file and command access. You can also use the [local launchers](INSTALL.md) without an assistant. For personal data, install Python 3.9 or newer. Only the built-in TapTap Play import also needs Node.js 18 or newer.

### Codex

Clone into your [personal skills directory](https://developers.openai.com/codex/skills/) or extract the Skill ZIP there. The final path should be `~/.agents/skills/game-ops/SKILL.md`.

```sh
git clone https://github.com/JadeDing395/game-ops-skill.git "$HOME/.agents/skills/game-ops"
```

Start a new session and send `$game-ops Open the demo and show me how to connect a platform.` Restart Codex if the skill does not appear.

### Claude Code

Clone into your [personal skills directory](https://code.claude.com/docs/en/skills) or extract the ZIP into `~/.claude/skills/game-ops/`.

```sh
git clone https://github.com/JadeDing395/game-ops-skill.git "$HOME/.claude/skills/game-ops"
```

Send `/game-ops Open the demo and help me connect a platform.` These instructions assume Claude Code can run commands on your computer.

### WorkBuddy desktop

1. Keep the [Skill ZIP](https://github.com/JadeDing395/game-ops-skill/raw/refs/heads/main/dist/game-ops.zip) compressed for upload. Use this archive with `SKILL.md` at the root. GitHub’s source archive adds an enclosing folder.
2. Go to **Skills → Add skill → Upload skill** (技能 → 添加技能 → 上传技能). Select the ZIP and enable Game Ops under Installed. See the [WorkBuddy skills guide](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market).
3. Start a local task and paste the prompt below. If you only cloned the repository, have WorkBuddy read the local `SKILL.md` first.

> Use game-ops. Open the bundled assets/index.html in my browser. Let me try the cards and choose a platform. When I request a sync, verify my account and open the local dashboard after import.

## Bring your own games

Open **Platforms** to find 14 game channels and 4 social networks. The directory lists what you can track. Each channel has its own access requirements.

| Source | How to import |
| --- | --- |
| TapTap Play | Run the TapTap launcher, select **Connect and import** and review access on TapTap. The official tool requests publishing permission by default. Game Ops uses it only for authorization and read-only queries. |
| RedNote (Xiaohongshu) and Mini Tools | Reuse your signed-in browser through WorkBuddy, or run GameOps and load the bundled extension. Click to read, check the preview and confirm before saving. |
| NetEase Shenyou, Bilibili, Douyin and X | Ask your assistant to verify the account and read the available metrics in an authorized browser or official export. |
| Google Playground and Roblox Build | Check published titles in [Your Games](https://playground.google/yourgames) or Creator Hub. Verify access to analytics separately. |
| Bilibili Toy, Douyin Mini Sites and Interest Cards, Tencent Youdianling, YouTube Playables, TapTap Maker, Unity Spark and Meta Horizon | The directory provides a starting page or documentation. Your assistant must verify the relevant dashboard, permission and reporting period. |
| NetEase Xingxia | Check Shenyou for overlapping releases first. A separate portal has yet to be verified. |

After your first successful import, open the personal page returned by the assistant. The bundled file remains a demo. The live dashboard notices writes to the same local profile. New platform data requires an import, an assistant sync or a configured scheduler. See [connection instructions](INSTALL.md) and the [data reference](references/sources.md).

## Privacy and license

Connect only accounts you control. Your generated dashboard contains private data. Share the original repository link. Keep local URLs, profiles, credentials and exports private. Your assistant’s own privacy settings also apply.

**© 2026 [JadeDing395](https://github.com/JadeDing395) · [Game Ops self-use license 1.0](LICENSE)**

Individuals and teams may use and modify Game Ops internally for their own games and content accounts, including revenue-generating games. Keep the credit, copyright notice, original repository link and license. Rebranding for distribution, redistribution, resale and offering the tool as a service require prior written permission. See the original Chinese license for the full terms and exceptions. [Contact the author](https://github.com/JadeDing395/game-ops-skill/issues/new) for other uses.
