# Linux x86_64 agy 1.5.25 修正版（2026-12-05）

Carbon 三档、Neon 四档、Hydrogen 四档的最终压缩预算固定为 786432 tokens，保留 262144 tokens 输出预算。自动压缩默认开启。两处规则文件读取上限提高到 1 MiB，两项规则预算提高到各 131072 tokens。Argon 已从普通模型列表移除。

在主仓根目录一键恢复，随后重启 agy。

```bash
python3 wechat/assets/340-A/x86-linux/restore-agy.py
```

恢复器核对 SHA256，备份当前安装并原子替换 ~/.local/bin/agy。Bash 中保留以下设置。

```bash
export AGY_CLI_AUTO_COMPACT_OVERRIDE=100%
export AGY_CLI_DISABLE_AUTO_UPDATE=true
```

自动压缩开关使用 auto-compact.py status|on|off，切换后重启 agy。默认保持 on。补丁器 fix-argon-context-x86.py 已更新为仅接受 1.5.25 对应哈希，文件名沿用历史名称。

11 个 Gemini 档位均通过真实请求验证，两处窗口元数据均为 786432，user_rules 逐字包含完整 124311 字节 AGENTS.md。验证详情见 verification.txt。本次没有超过 256K 的压力测试，未实测满窗自动摘要。Claude 5.5 的窗口及规则消息结构与 Gemini 不同，本次只修改上述三个 Gemini 系列的窗口预算，Claude 尚未完成规则注入验证。

本目录 agy.gz.part1 / agy.gz.part2、补丁清单及恢复脚本对应当前构建。functions.json 保留为旧版历史定位参考。在本目录运行 sha256sum -c SHA256SUMS 校验文件。
