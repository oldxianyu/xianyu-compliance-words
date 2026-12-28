# 闲鱼违禁词与合规替代词库

闲鱼等二手/内容平台的违禁词与合规替代词长期维护库，AI 工具类目优先。

## 方法

- 分级：P0 命中下架/封号，P1 广告法极限词，P2 场景敏感词
- 存活状态：现行可用 / 抽检限流 / 平台拦截
- 替代原则：删导流、去极限词、绝对承诺改可核实说明；谐音缩写只作识别，不鼓励规避平台规则

## 目录

- `data/words.json` 结构化词条（违禁词、等级、替代说法、存活状态、来源、最后核实日期 `last_verified`、触发原因是否证实 `trigger_confirmed`）
- `scripts/check.py` 本地检测脚本（无第三方依赖）
- `LICENSE` MIT 许可证
- `docs/xianyu-ai-tools.md` 闲鱼 AI 工具类目实战清单
- `CHANGELOG.md` 更新记录

## 本地检测

```bash
python3 scripts/check.py "要检查的标题或详情"
python3 scripts/check.py --file listing.txt
cat listing.txt | python3 scripts/check.py -
```

命中时逐条输出等级、类别、存活状态、建议替代、最后核实日期和触发原因是否证实，并以退出码 1 结束；未命中退出码为 0。命中只是复核提示，不等于平台必然拦截；`trigger_confirmed` 为 `false` 表示尚无证据证明单个词条就是某次下架或限流的原因。

## 更新机制

- 每周巡查：平台规则变化、新暗语、实战被下架词
- 每月复核：存活状态、失效替代词清理
- 每次更新记入 CHANGELOG，注明来源与日期

## 来源

方法融合自两个 MIT 开源仓库：
- guipi888/content-compliance-review（7 平台词库、P0/P1/P2 分级、本地检测）
- Domainsun/awesome-chinese-secondhand-slang（二手暗语、存活三级、结构化 JSON）

## 免责声明

词库来自公开运营经验与实战记录，平台不公开完整违禁词表，实际判定以发布时平台实时检测为准。本库用于合规经营，不用于制假售假、诈骗或逃避法律监管。
