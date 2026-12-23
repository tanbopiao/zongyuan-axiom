# zongyuan-axiom 枢纽公理

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
公理裁决内核：立法在册、推导在册、溯源断链即拒、重放可验，纯标准库。

｜火斗云智AIOS

## 定名语义

- 道统出处：枢纽定枢，公理立极——万法之源，裁决之基；公理者，不证自明之约，万命题溯之而后立
- 工程映射：纯标准库的公理裁决内核——重复立法即现形，溯源断链即拒，历史可重演

## 这是什么

一个纯标准库的公理裁决内核：公理与推导之法在册管理（注册制），命题只能从已立公理或已证命题按在册之法推导而来，前提缺失即拒；任何命题可回溯至公理链，断链即伪；同号两判即现形，绝不静默吞并；任意时刻可从操作账目重放整册，逐位一致——「历史可重演」是本内核的第一契约。

## 道统映射

| 道统名 | 内核对象 | 职责 |
|--------|----------|------|
| 立法 | `enact` | 公理注册：编号重复即拒，空言即拒 |
| 立法 | `register_rule` | 推导之法注册：法名重复即拒 |
| 推导 | `derive` | 命题推导：前提须在册，推导之法须已立 |
| 溯源 | `trace / verify` | 命题回溯至公理链，断链即伪 |
| 矛盾 | 编号唯一性 | 同号两判即现形，不静默吞并 |
| 摘要 | `digest` | SHA-256(canonical 册态)，册面一字被改必现形 |

## 快速开始

```python
from zongyuan_axiom import AxiomCodex

codex = AxiomCodex()
codex.register_rule("合取")
codex.enact("A1", "端有真态")
codex.enact("A2", "真态可验")
codex.derive("C1", ["A1", "A2"], "合取", "端之真态可验")

print(codex.trace("C1"))    # 溯源：['A1', 'A2']
print(codex.verify("C1"))   # 核验：True
print(codex.digest())       # 摘要：SHA-256
```

命令行：

```bash
python tools/zongyuan_axiom.py stats  ledger.json
python tools/zongyuan_axiom.py digest ledger.json
python tools/zongyuan_axiom.py verify ledger.json C1
```

## MCP 门面

内核随长随开放：`mcp_server/` 提供 stdio 门面，十件工具——`register_rule`（立推导之法）、`enact`（立法）、`derive`（推导）、`trace`（溯源）、`verify`（核验）、`replay`（重放）、`ledger`（操作序快照）、`digest`（摘要）、`stats`（清点）、`describe`（自述）。

```bash
python run_mcp_server.py   # 一键启动 stdio MCP 服务器
```

门面依赖 `mcp>=1.0`（仅门面需要，内核保持纯标准库）。`server.json` 登记 `io.github.tanbopiao/zongyuan-axiom`。

## 设计约定

- 纯标准库（`json`/`hashlib`），无第三方依赖。
- 在册从严：重复立法、空言、前提缺失、推导之法未立一律 `AxiomError`，不静默。
- 编号全局唯一：公理与命题同册占号，越号即拒。
- 摘要基于册态：账目任何一字被改，重放摘要必不一致——「篡改现形」是本内核的第一契约。
- 防篡改前提（统一声明）：本链可发现局部或单点篡改；持有全量记录的攻击者可整体重写并重算通过——链头哈希需带外留存（或对链头签名）方可对抗整体重写。

## 回归

`regression.md` 登记回归铁律（立法、推导、溯源、矛盾、摘要五域契约）。运行：

```bash
python3 -m unittest discover -s . -p "test_*.py"
```

## 许可证

MIT。仓库：<https://github.com/tanbopiao/zongyuan-axiom>

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [火斗云智AIOS工具货架](https://github.com/tanbopiao)（21 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is zongyuan-axiom?**
zongyuan-axiom 枢纽公理 (zongyuan-axiom) — 公理裁决内核：立法在册、推导在册、溯源断链即拒、重放可验，纯标准库。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
# 安装与使用见 README 快速开始节
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
