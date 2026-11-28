"""示例：立公理、立推导之法、推命题、溯源核验——拿到手即可跑通。"""

from zongyuan_axiom import AxiomCodex

codex = AxiomCodex()

# 1) 立推导之法与公理：重复立法即现形
codex.register_rule("合取")
codex.enact("A1", "端有真态")
codex.enact("A2", "真态可验")

# 2) 推导：前提须已在册，推导之法须已立
codex.derive("C1", ["A1", "A2"], "合取", "端之真态可验")

# 3) 溯源与核验：命题回溯至公理链
print("C1 溯源：", codex.trace("C1"))
print("C1 核验：", codex.verify("C1"))
print("造册：", codex.stats())
print("摘要：", codex.digest())
