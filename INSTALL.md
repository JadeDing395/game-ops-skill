# 本机运行与排错

安装入口见 [README](README.md)。只体验示例时，直接用系统浏览器打开 `assets/index.html`。GitHub 文件页和禁用脚本的内嵌预览只能查看源码或静态提示。

## 运行

以下命令在包含 `SKILL.md` 的目录执行。Windows 可将 `python3` 换成 `py -3`。脚本使用 Python 3.9 以上版本，无需 pip 或 Node。

```sh
python3 scripts/board.py init --profile private
python3 scripts/board.py status --profile private
python3 scripts/board.py connect --profile private
```

- `init` 可重复执行，保留已有档案并返回个人看板的文件路径。没有真实数据时显示示例。
- `connect` 在本机临时打开平台选择页。浏览器没有自动打开时，使用终端打印的 localUrl。五分钟内完成选择，提交一次后本机服务关闭。此命令返回选择的平台名称，随后由运行它的助手完成只读同步。单独在终端执行不会自动读取平台数据。
- 如果电脑不允许启动本地服务，使用个人看板上的「发布平台 → 连接平台 → 复制同步指令」。若助手在云电脑运行，它可能无法访问本机浏览器。可切换到本机任务，或提供平台导出文件。
- 扫码后助手仍看不到后台时，请在助手可读的授权窗口完成登录。无需把密码或会话信息发给助手。
- 如果只看到「刷新数据」，请更新克隆目录或重新导入最新安装包，关闭旧页面，重新运行 `init` 并打开返回的新路径。Git 克隆安装可在确认没有本地改动后执行 `git pull --ff-only`。

## 同步与复查

由助手按 [字段说明](references/sources.md) 把实际数据转换为本轮 JSON。不要直接传入未经转换的原始报表。以下命令中的路径替换为本人授权的临时文件。

```sh
python3 scripts/board.py update --profile private --input /path/to/sync.json
python3 scripts/board.py render --profile private
python3 scripts/board.py actions --profile private
```

检查返回的每个来源的 error、at 和 through。失败时保留旧数据及时间。render 只重建页面，actions 只返回个人档案中的建议、计划和改版记录。数据保存在 `~/.game-ops/private/`。同一位创作者可使用多个平台账号，按来源键区分。不同创作者应使用各自的系统用户和档案。档案名只用于分组，不能阻止共用系统账号的人读取文件。
