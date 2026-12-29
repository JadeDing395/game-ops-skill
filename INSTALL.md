# 游戏运营看板 Skill 安装说明

这是一个跨 Agent 的本地 Skill 包。它只要求 Python 3.9+ 标准库，不要求 Cindy、Node 或特定厂商 SDK。

## 安装

将整个 `game-ops/` 目录导入目标 Agent 的 Skill 管理入口，并确保入口文件是 `SKILL.md`。Codex、Claude、Workbuddy 以及其他支持 Markdown Skill 的 Agent 都可以使用同一份目录。没有 Skill 管理入口时，把本目录作为项目工具目录，并让 Agent 遵循 `SKILL.md`。

安装包只含规则、脚本和平台字段，不含任何账号、cookies、令牌、个人状态或历史数据。状态首次运行后保存到当前用户的 `~/.game-ops/<profile>/`，每个创作者使用独立 profile。

## 运行

```bash
python3 scripts/board.py init --profile private
python3 scripts/board.py status --profile private
python3 scripts/board.py render --profile private
python3 scripts/board.py actions --profile private
```

Agent 需要使用自己可用的浏览器或平台连接器完成授权和只读取数，再生成临时 JSON，执行 `update`。没有连接器时只能展示已有数据，不能补猜测数据。

## 多账号

同一平台的多个账号用独立来源键保存，例如 `小红书#账号A` 和 `小红书#账号B`。账号、作品、窗口和授权状态分别保留，禁止按平台名或同名作品自动合并。
