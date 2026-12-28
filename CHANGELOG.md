# 更新记录

## 2026-12-28

- 修正替代说法：「破限版」改为「AI智能体工具安装配置」；「微信/Telegram」改为「本平台聊天内沟通」。
- 补实战词条：Hermes、Cursor、Dify 与「千问/DeepSeek本地部署」组合表述，`trigger_confirmed` 均记 `false`。
- 每周巡查补录：闲鱼 2026-12-11《治理公告》六类红线 8 条（代充、共享账号/拼车、代注册/代问答/代生成、API密钥/API Key、中转站/代理接口/镜像接口、Token额度/调用额度、越狱、去水印/去除AI标识），替代说法一律「无合规替代，勿上架」；另补 2026-12-25 文案检查 2 条（链接、考试）。词条总数 12 → 22。

## 2026-12-27

- 新增 `scripts/check.py` 本地检测脚本：支持直接传文案、`--file` 和标准输入，命中时输出替代说法并以退出码 1 结束。
- 词条新增 `last_verified`（最后核实日期）与 `trigger_confirmed`（触发原因是否证实）字段；现有词条最后核实日期记为 2026-12-24，单字触发原因均未证实，记为 `false`。
- 根目录补 MIT `LICENSE`。

## 2026-12-24

- 建仓。融合 content-compliance-review（分级/检测）与 awesome-chinese-secondhand-slang（暗语/存活状态）方法，均 MIT。
- 首批词条：闲鱼 AI 工具类目实战下架词（微信、Telegram、Claude Code、Codex、破限版）及安全替代。
