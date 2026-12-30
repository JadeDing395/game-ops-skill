# Setup and troubleshooting

[简体中文](INSTALL.zh-CN.md) · [Install in Codex, Claude Code or WorkBuddy](README.md#install-in-an-assistant)

## Open the demo

Extract the entire [Skill archive](https://github.com/JadeDing395/game-ops-skill/raw/refs/heads/main/dist/game-ops.zip). Open **Start.html** or **assets/index.html** in a browser with JavaScript enabled. Leave the files together. A source viewer or restricted chat preview may only show a loading message. Click **English** or **中文** to switch languages. Storage settings, the file location and the port of a new local session can affect whether the browser remembers a choice.

## Run locally

Use a terminal in the directory containing `SKILL.md`. Install Python 3.9+ with its standard library. No pip packages are required. On Windows use `py -3` instead of `python3` if needed.

```sh
python3 -B scripts/board.py init --profile private
python3 -B scripts/board.py status --profile private
python3 -B scripts/board.py connect --profile private --live
```

- **init** creates or reopens a profile. Open the path returned as `page` for a snapshot. Until the first successful sync, a demo banner marks all sample data.
- **status** shows bindings, collection times, reporting cutoffs and errors. Check the account before importing.
- **connect --live** opens a local dashboard for up to eight hours. The GameOps launcher runs this command. Keep the terminal open. If the wrong browser opens, paste the printed `localUrl` into the signed-in browser on this computer. The link is private and temporary.
- **connect** without flags lets an assistant receive a platform selection. It normally expires after 20 minutes of inactivity. The selection alone does not fetch stats.
- After upgrading, close old tabs and launch from the new directory. Use the current URL. For a blocked or non-executable launcher, review the source and run the equivalent Python command from the extracted directory.

## TapTap Play

Run **TapTap.command** on macOS or **TapTap.cmd** on Windows. The terminal equivalent also works on Linux. Python 3.9+ and Node.js 18+ are required.

```sh
python3 -B scripts/board.py connect --profile private --taptap
```

1. Select **Connect and import**. The first run downloads and runs the [official TapTap Play tool](https://play.taptap.com/create/).
2. Click **Review access on TapTap Play**. Check the creator identity and permissions on the official page. The default request includes publishing privileges. Game Ops only checks identity, authorizes and reads live games and stats. You may decline and use an official export instead.
3. After approval the dashboard imports available data for today, 7 days and 30 days. Check the account, title count and timestamp. A verified account may have zero live games.

### Recovery

- **Signed in but nothing happened** — Signing in on the homepage does not grant device authorization. Open the launcher and follow the [device approval flow](https://play.taptap.com/create/#signing-in). A page asking you to notify an assistant after login may be an old version.
- **Connection ended** — Keep the launcher running outside a short-lived assistant task. Reopen it and select **Connect and import** to check existing authorization. If approval expired, select **Authorize again**.
- **Wrong account** — Use the original account, or choose a different profile name for a new account. Start a fresh profile if an old binding has only a nickname and identity cannot be verified.
- **Already approved** — Run `python3 -B scripts/board.py tap-sync --profile private` to refresh without initiating a new authorization. Open the returned page. Authorization and tool files stay in this profile.

## RedNote browser sync

Choose **one** of the following routes. Use the same browser profile where you signed in to Xiaohongshu.

### With WorkBuddy

Connect that Chrome or Edge profile under **Settings → Agent → Browser control** and confirm the WorkBuddy extension is connected. Keep the creator tab open. In a local task, ask the assistant to do the following.

> Sync RedNote from my existing signed-in external browser tab. Keep the sidebar closed. Verify my account and write the data to the private Game Ops profile.

The built-in sidebar has a separate sign-in. If the assistant cannot see your tab, check the [browser connection](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Right-Sidebar) before signing in again. To watch for local updates, run GameOps in the same profile.

### With the bundled extension

1. Extract the ZIP to a permanent folder. In Chrome open `chrome://extensions` or in Edge open `edge://extensions`. Enable developer mode, select **Load unpacked** and choose **xhs-browser**. This extension is distributed with the package. Review the files and permissions before loading it. Reload it after updates.
2. Start **GameOps.command** (Mac) or **GameOps.cmd** (Windows), or use the live command above. Leave the terminal open.
3. Under **Platforms**, choose **RedNote** under social accounts or **RedNote Mini Tools** under game platforms. Click **Sync from browser**. Stay on the dashboard with the dialog open and click **Game Ops · RedNote Sync** in the browser toolbar.
4. The extension opens a dedicated Creator Center tab. If needed, sign in there yourself. Keep the tab available until the preview appears. Check the account, dates or game titles, then select **Confirm import**. Close the dialog to cancel. For a second account, finish the first read and switch browser profiles.
5. The social overview uses the available recent 7- or 30-day period. Rounded platform values remain approximate. Mini Tools reads the visible published list and lifetime user counts without automatic pagination. If existing items are missing, the import stops. Ask the assistant for per-post data, additional pages and detailed periods.

The extension reads on click. Signing in, downloading a report or refreshing the official site does not import it. The live dashboard checks for local changes about every three seconds. A pending import preview waits for you to finish. Static HTML, another machine and other profiles do not receive updates.

## Other platforms and follow-up

Use an authorized connector, an assistant with access to the existing creator tab or an official export. Never send cookies, tokens, passwords or verification codes. Ask the assistant to convert authorized records into the [sync format](references/sources.md). Replace the placeholder below with the private input file. Raw exports require conversion first.

```sh
python3 -B scripts/board.py update --profile private --input /path/to/sync.json
python3 -B scripts/board.py render --profile private
python3 -B scripts/board.py actions --profile private
```

Check each source’s `error`, `at` and `through`. Failed sources keep their previous readings and times. Render rebuilds the page. Actions lists recommendations, plans and recorded changes. Hourly sync requires a scheduler in your assistant and an available local session.

Data lives in `~/.game-ops/private/` by default. A creator may bind several accounts under separate source keys. Use separate operating-system users for different creators. Profile names organize data but do not isolate people sharing a system login. Never share the generated page, local URL or profile directory.
