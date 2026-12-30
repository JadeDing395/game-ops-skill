# 平台取数

从 assets/channels.json 读取平台名、入口与栏目。使用当前 Agent 可用的官方平台连接器或本人授权的浏览器，优先查账号级汇总，再查作品。遇到没有统计接口的后台，通过当前 Agent 的浏览器读取本人已授权创作页。先检查可用标签页，复用自己管理的标签，核实账号和窗口。只读公开或授权的统计字段，避免登录操作、修改、提审和发布。页面未加载时最多重新读取一次，失败时标明原因。未绑定的渠道保持待接入。

## 已支持的后台

- TapTap Play 无对应连接器时，按 SKILL.md 的 TapTap Play 部分启动本机官方工具授权和自动导入。有对应连接器时调 taptap-play 的 game_stats，参数 days 分别为 1、7、30，limit=1，省略 platform、game、dir。核对 metricsAvailable、days 和 platform=all。每个 result 只保留这三个字段及 games、totals。检查已绑定作品 ID 仍属本账号。按作品 ID 获取 7 日详情补全收藏、分享和反馈，优先查评论有变化的游戏。评论仅提炼主题和条数，删去昵称、原文和用户标识。分享面板打开、复制链接、分享人数、分享后试玩各自展示。按同一作者的公开游戏链接补齐作品链接。
- 小红书小工具从创作中心的「小工具」逐个核对 AppID、发布状态和累计使用人数。列表累计放 all.players。详细数据按每日结算日期展示，近 7 天去重人数使用后台「使用人数(去重)」。只在选择窗口后确实有相应统计时填写。每日数据只取最新已结算日，不能把日去重人数相加。对照创作首页的小红书账号 ID。
- 网易神游在「作品管理」逐项查看详情，按作品 ID 读取近 7 日、近 30 日，确认选中状态后取游玩数、用户数、人均累计时长、新增收藏、点赞、评论、总评分人数与平均分。当天仅使用自定义日期的同日起止。没有评分人数时省略均分和五星好评率。若无创作者 ID，首次绑定用已核实的作品 ID，后续必须验证该作品仍归当前作者。
- 小红书内容账号从创作首页笔记数据总览读取账号 ID、曝光、观看、封面点击、完播率、赞评藏、分享、净涨粉和主页访客。抖音创作中心账号总览读取抖音号、播放、主页访问、点赞、分享、评论、净增粉丝。粉丝指数单列说明。B 站创作中心视频数据读播放、评论、点赞、分享、收藏、粉丝数，核实个人中心的空间 UID。使用各平台实际日期范围，粉丝存量单列。X 验证主页用户名和 Edit profile，读取粉丝数，个人帖子核实作者、时间和链接后读取展示、点赞、回复、转发、收藏。只在平台给出明确数据时填写对应项目。内容帖有独立明细时保存为 rows，按帖子 ID 合并，保留已经完成的 24 小时记录。
- B 站 Toy、抖音小站、抖音兴趣卡、腾讯游点灵、YouTube Playables、TapTap Maker、Google Playground、Unity Spark、Roblox Build、Meta Horizon、网易星匣按平台入口核对创作者 ID、作品 ID、后台统计页和日期。没有入口时请用户提供本人的后台地址。只读真实数据或用户提供的官方统计导出。记录每个来源的实际窗口。小游戏试玩、卡片点击、落地页访问、平台账号粉丝各自保留独立含义。接通以后把已验证的入口和对应字段说明记入当前档案，后续同步复用。

Google Playground 从 [Your Games](https://playground.google/yourgames) 核对已发布作品与草稿，参考[官方帮助](https://playground.google/helpcenter)。登录页能打开不代表能读取统计。网易星匣暂未核实独立后台，应先在网易神游核实作品归属，避免重复计入。抖音小站、抖音兴趣卡和内容账号虽共用创作者中心，数据必须分别核实。

### 小红书逐篇笔记

核对创作首页账号 与当前档案绑定的 ID 一致后，在同一浏览器打开 https://creator.xiaohongshu.com/statistics/data-analysis?source=official 的「笔记数据」。读取近半年已发布笔记表格，按分页核对总数。把每篇的标题、首发时间（北京时间 YYYY-MM-DDTHH:MM）和累计指标写入「小红书」来源的 rows，保留首页的 periods 和结算截止日 through。每次同步都读此表。已有笔记沿用原 ID，新笔记用 xhs-加首发时间的 12 位数字。表格的曝光、观看、封面点击率、点赞、评论、收藏、涨粉、分享、人均观看秒数依次对应 periods.all 的 impressions、views、cover、likes、comments、bookmarks、gained、shares、mean。空白和横线省略，零照录，百分比除以 100。记录实际读取时间 at，逐篇更新时间用行内 note 保存 YYYY-MM-DD HH:MM。只读到部分数据或表格暂不可用时保留旧行及原时间。账号不符时不要合并。

## 数据格式

每个来源填 at，取最后一次实际读取该来源的北京时间，格式为 YYYY-MM-DD HH:MM。实时汇总的 through 取该汇总读数时间，日结数据取平台标注的截止日。保存时间由脚本单独记录。

本轮文件是一个 JSON 对象，仅列出本次需要更新的字段。下例展示字段结构，数字只作格式示例。

```json
{
  "sources": {
    "TapTap Play": {"account":"已核实的创作者标识","tap":{"1":{},"7":{},"30":{}},"details":{"作品ID":{"link":"https://play.taptap.com/g/example","metrics":{"bookmarks":1},"feedback":"仅在读到实际评论并附核实字段时保留"}}},
    "网易神游":{"account":"作品 sample-game","through":"2026-12-28","rows":[{"id":"sample-game","title":"作品名","game":"对应的游戏ID","periods":{"7":{"players":3,"uses":3,"mean":93,"ratings":0}}}]},
    "X":{"account":"@username","through":"2026-12-28 19:20","note":"主页当前粉丝","periods":{"all":{"followers":1}},"rows":[{"id":"帖子ID","title":"帖子标题","published":"2026-12-27T19:20","periods":{"24h":{"views":10,"likes":1,"shares":0}}}]},
    "B 站":{"error":"创作中心暂时无法读取"}
  },
  "plans":[{"when":"2026-12-30T20:30","platform":"小红书","title":"发帖主题","action":"素材和发布步骤","copy":"配文"}],
  "changes":{"TapTap Play/作品ID":{"date":"2026-12-29","baseline":{"impressions":500,"took":35,"mean":40},"status":"观察中"}}
}
```

TapTap Play 的 tap 字段内填完整精简后的 result。其他渠道的 rows 为本轮核实的作品列表，只有在确认完整时才写 complete=true。游戏跨平台映射用核实过的 game 字段，不能仅凭同名合并。作品链接只允许不含参数的公开 HTTPS。账号统计和作品统计各自使用 periods，键为 1、7、30、all 或 24h。日期以北京时间为准，through 为数据截止日，未给出时仅实时数据可用当前采集时间。缺失字段省略。对比窗口不全时注明原因。仅在需要修改计划时传 plans，保留未执行的安排。changes 按作品键更新，保留原基线。

指标名为 impressions 曝光、viewers 观看人数、views 播放、players 去重玩家、uses 次数、took 上手曝光、play 总秒数、mean 人均秒、fails 加载失败、loadP90Ms 加载耗时、likes 点赞、comments 评论、bookmarks 收藏、shares 转发或分享、sharers 分享人数、shareOpens 面板打开、shareCopies 复制链接、sharePlayed 分享后试玩、stars 平均分、ratings 评分人数、positive 五星占比、d1 次日留存、cover 封面点击率、completion 完播率、followers 粉丝、gained 净增、visits 主页访问、clicks 可归因的试玩点击。比例取 0 到 1。作品附加字段 action、cost、review、target 分别写试改内容、耗时、证据与难度、复查条件。

### 多账号与缺失累计数据

同一平台有多个账号时，每个账号必须作为独立来源保存，来源键使用 `平台#账号ID`，例如 `小红书#账号A` 和 `小红书#另一个账号ID`。账号 ID、作品清单、统计窗口和授权状态分别记录，不能按平台名称合并，也不能用同名作品合并。看板应按账号分组展示，平台汇总只能在用户明确要求且口径一致时计算。

小红书小工具的累计使用人数只接受后台明确给出的列表累计字段，写入 `periods.all.players`。后台暂时没有累计字段时省略该字段，界面显示“待平台提供”，不能用每日去重人数相加代替累计人数，也不能把缺失写成 0。详细数据仍可在确有窗口数据时写入 `periods.7` 或其他实际窗口。

玩家反馈必须可追溯。输入需要同时带 `feedbackVerified: true`、匿名 `feedback` 摘要，以及可追溯的评论位置 `feedbackSource` 和评论日期 `feedbackAt`（YYYY-MM-DD），仅有评论数无效。没有这些证据时不写入反馈字段，也不发送正向或负向反馈通知。
