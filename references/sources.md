# Data collection and import format

[中文字段说明](sources.zh-CN.md) · [Local setup](../INSTALL.md)

Read [the channel catalog](../assets/channels.json) for canonical names and entry points. Store the exact first column as the source key, even when the UI is English. For example, RedNote is `小红书`, Mini Tools is `小红书小工具`, NetEase Shenyou is `网易神游`, Bilibili is `B 站` and Douyin is `抖音`. Preserve existing bindings. Give a second account its own key such as `小红书#account-B`. Never merge by title or account nickname.

Use an official connector, an authorized creator tab or an official export. Read account totals first, then individual items. Reuse the same tab and check identity, ownership, period and reporting cutoff. Retry an unloaded page once. Preserve old data on failure. Never submit, publish or collect credentials.

## Sources

- **TapTap Play** — Without a connector use the [local importer](../INSTALL.md#taptap-play). With the TapTap Play connector call `game_stats` for days 1, 7 and 30, limit 1, omitting platform, game and dir. Check metricsAvailable, matching days and platform set to all. Retain these fields and games and totals in each tap result. Verify previous IDs still belong to this creator. Fetch seven-day details by ID for saves, shares and comments, prioritizing changed counts. Put public links and verified summaries in details keyed by game ID. Distinguish share panel opens, link copies, unique sharers and subsequent plays.
- **RedNote Mini Tools** — Match the Creator Center account ID. Verify each AppID and published status. Use only the explicit lifetime count from the list for `periods.all.players`. Use the selected detailed period and the latest settled date for daily data. Never add daily unique counts. Missing lifetime values stay missing.
- **NetEase Shenyou** — Open each title under 作品管理. Verify the selected 7- and 30-day periods. For today use identical custom start and end dates. Capture plays, unique users, average cumulative time, new saves, likes, comments, ratings count and average. Omit stars and five-star share with no raters. If creator ID is unavailable, bind a verified game ID and check ownership on every sync.
- **RedNote social** — Read account ID, impressions, views, cover clicks, completion, reactions, shares, net follower change and profile visits from the creator overview. For an assistant-led refresh, also check [post analytics](https://creator.xiaohongshu.com/statistics/data-analysis?source=official) in the same profile. In 笔记数据 verify pagination for published posts in the last six months. Preserve existing IDs. When necessary derive a stable ID from the first publication minute using `xhs-YYYYMMDDHHMM` and check for collisions. Retain publication time, title and cumulative impressions, views, cover, likes, comments, bookmarks, gained, shares and mean seconds. Keep overview periods and cutoff. Save the per-row observation time in note. Retain earlier rows with original dates on partial reads.
- **Douyin, Bilibili and X** — Check Douyin account number, Bilibili space UID or X handle and ownership (Edit profile). Record actual dates, views, profile visits, likes, shares, replies, saves and follower changes only where present. Keep current followers and follower indices distinct. Verify X post author, time and URL. Merge by post ID and preserve completed 24-hour records.
- **Other channels** — Verify creator ID, item ID, dashboard and dates before importing. For Google Playground check [Your Games](https://playground.google/yourgames) for drafts and releases. Check Shenyou before counting Xingxia. Verify Douyin Mini Sites, Interest Cards and social data independently. Keep gameplay, card clicks, page visits and followers distinct. Ask for an official dashboard URL or export if no verified entry is available.

## Sync JSON

Use only verified changes. The following fictional example illustrates the schema. Never import it into a personal profile.

```json
{
  "sources": {
    "网易神游": {
      "account": "sample-creator",
      "at": "2026-06-18 18:00",
      "through": "2026-06-17",
      "rows": [{"id":"sample-game","title":"Sample game","periods":{"7":{"players":3,"uses":4,"mean":93,"ratings":0}}}]
    },
    "X": {
      "account":"@example",
      "at":"2026-06-18 18:00",
      "through":"2026-06-18 18:00",
      "periods":{"all":{"followers":1}},
      "rows":[{"id":"sample-post","title":"Sample post","published":"2026-06-17T18:00","periods":{"24h":{"views":10,"likes":1,"shares":0}}}]
    },
    "B 站":{"error":"Creator dashboard unavailable"}
  },
  "plans":[{"when":"2026-06-19T19:30","platform":"X","title":"Post idea","action":"Capture the first move","copy":"Which way would you go?"}],
  "changes":{"网易神游/sample-game":{"date":"2026-06-18","baseline":{"players":3,"uses":4,"mean":93},"status":"Monitoring"}}
}
```

- Use Beijing time (UTC+8). Set `at` to actual collection time, YYYY-MM-DD HH:MM. Set `through` to the platform cutoff or the actual read time for real-time data. Save time is separate. On failure pass only an error for that source.
- Supply rows with stable IDs, titles and periods. Only mark `complete` true after verifying the entire list. Link cross-platform titles with an explicitly verified shared `game` ID. Use public HTTPS URLs without credentials, query or fragment. Keep account and item periods separate. Use keys `1`, `7`, `30`, `all` and `24h` for today, trailing windows, lifetime and the first day after publication. Omit missing values, retain measured zeros and convert percentages to fractions.
- Game metrics include impressions, viewers, players (unique), uses, took (impressions leading to a start), play (total seconds), mean (seconds per player), fails, loadP90Ms, d1, ratings, stars and positive (five-star fraction). Engagement fields include views, likes, comments, bookmarks, shares, sharers, shareOpens, shareCopies, sharePlayed, cover, completion, followers, gained (net change), visits and clicks (attributed play clicks).
- A feedback summary requires a real comment, `feedbackVerified: true`, anonymous `feedback`, traceable `feedbackSource` and `feedbackAt` (YYYY-MM-DD). Remove names, verbatim text and player identifiers. A count alone cannot establish a player opinion.
- For experiments use action, cost, review, target and comparison for the change, effort, evidence, success criteria and verified similar games. Update changes by full source/item key. Preserve the original baseline. Pass plans only to replace the schedule, retaining outstanding entries.
