# 本机运行与排错

安装入口见 [README](README.md)。只体验示例时，直接用系统浏览器打开 `assets/index.html`。GitHub 文件页和禁用脚本的内嵌预览只能查看源码或静态提示。

## 运行

以下命令在包含 `SKILL.md` 的目录执行。Windows 可将 `python3` 换成 `py -3`。脚本使用 Python 3.9 以上版本，无需 pip。TapTap Play 自动导入还需要 Node.js 18 或更高版本。

```sh
python3 scripts/board.py init --profile private
python3 scripts/board.py status --profile private
python3 scripts/board.py connect --profile private
```

- `init` 可重复执行，保留已有档案并返回个人看板的文件路径。没有真实数据时显示示例。
- `connect` 打开本机平台选择页。仅将终端打印的 localUrl 提供给本人。页面空闲 20 分钟后关闭本机服务。TapTap Play 正在等待授权或导入时会延长连接，其余平台完成选择后返回给助手处理。
- 使用旧安装包时请更新整个目录并关掉旧标签页。地址含有随机会话标识，不可收藏后重复使用。

## 恢复导入

TapTap Play 首次连接或重新授权，在解压目录中运行以下命令，也可双击同目录下对应系统的 TapTap 启动文件。

```sh
python3 -B scripts/board.py connect --profile private --taptap
```

- **只有「已登录，通知助手同步」** 说明仍在旧页面。关闭它，用新版启动文件打开。普通官网的登录状态不能替代工具授权。
- **启动程序中断** 时，已在官方授权页确认的用户可重启后点击「连接并导入」，优先检查已有授权。如果 WorkBuddy 结束了等待中的命令，请从本机解压目录直接启动并保持终端窗口打开。Mac 若文件没有执行权限，可在终端使用上面的命令。
- **授权被拒绝或超时** 时不会写入模拟数据。点击「重新授权」获取新链接。核实工具请求的权限后再决定是否同意。
- **账号不匹配** 时保持原档案，重新选择已绑定的账号。新账号请更换命令的 `--profile` 值。旧档案仅有昵称、无法核对身份时，请先使用新档案。
- **已授权后刷新** 可执行 `python3 -B scripts/board.py tap-sync --profile private`，打开返回的 page。此命令不新建授权。连接页的临时地址关闭后，仍可直接打开档案中的「游戏运营看板.html」。
- **隐私与权限** 官方创作工具的默认授权包含发布权限。本流程只查询，不发布。官方工具及其授权文件保存在 `~/.game-ops/<档案名>/` 中，不与其他档案共用。不要上传、分享或将该目录打包。若不接受权限，可取消授权，改交给助手处理官方导出。
- 其他平台仍需助手能够访问对应的官方后台。若独立浏览器的登录状态不可见，请使用助手已授权的窗口或官方导出。

## 同步与复查

由助手按 [字段说明](references/sources.md) 把实际数据转换为本轮 JSON。不要直接传入未经转换的原始报表。以下命令中的路径替换为本人授权的临时文件。

```sh
python3 scripts/board.py update --profile private --input /path/to/sync.json
python3 scripts/board.py render --profile private
python3 scripts/board.py actions --profile private
```

检查返回的每个来源的 error、at 和 through。失败时保留旧数据及时间。render 只重建页面，actions 只返回个人档案中的建议、计划和改版记录。数据保存在 `~/.game-ops/private/`。同一位创作者可使用多个平台账号，按来源键区分。不同创作者应使用各自的系统用户和档案。档案名只用于分组，不能阻止共用系统账号的人读取文件。
