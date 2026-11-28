"""枢纽公理内核 · 五域回归（立法/推导/溯源/矛盾/摘要）

回归铁律见 regression.md。全部夹具现场构筑，不依赖外部服务。
"""

import hashlib
import json
import unittest

from zongyuan_axiom import AxiomCodex, AxiomError, ENACT


class LedgerDomain(unittest.TestCase):
    """立法域：在册即立，重复即拒，空言即拒。"""

    def test_enact_registers_axiom(self):
        codex = AxiomCodex()
        codex.enact("A1", "凡端归真")
        self.assertTrue(codex.verify("A1"))

    def test_duplicate_axiom_id_rejected(self):
        codex = AxiomCodex()
        codex.enact("A1", "第一义")
        with self.assertRaises(AxiomError):
            codex.enact("A1", "另一义")  # 重复立法即现形

    def test_empty_statement_rejected(self):
        codex = AxiomCodex()
        with self.assertRaises(AxiomError):
            codex.enact("A1", "")

    def test_duplicate_rule_rejected(self):
        codex = AxiomCodex()
        codex.register_rule("合取")
        with self.assertRaises(AxiomError):
            codex.register_rule("合取")


class DeriveDomain(unittest.TestCase):
    """推导域：前提须已在册，推导之法须已立。"""

    def test_derive_from_axioms(self):
        codex = AxiomCodex()
        codex.register_rule("合取")
        codex.enact("A1", "端有真态")
        codex.enact("A2", "真态可验")
        codex.derive("C1", ["A1", "A2"], "合取", "端之真态可验")
        self.assertTrue(codex.verify("C1"))

    def test_unknown_premise_rejected(self):
        codex = AxiomCodex()
        codex.register_rule("合取")
        codex.enact("A1", "端有真态")
        with self.assertRaises(AxiomError):
            codex.derive("C1", ["A1", "不存在"], "合取", "妄推")

    def test_unknown_rule_rejected(self):
        codex = AxiomCodex()
        codex.enact("A1", "端有真态")
        with self.assertRaises(AxiomError):
            codex.derive("C1", ["A1"], "未立之法", "妄推")

    def test_chained_derivation(self):
        codex = AxiomCodex()
        codex.register_rule("传递")
        codex.enact("A1", "甲真")
        codex.derive("C1", ["A1"], "传递", "甲真之推")
        codex.derive("C2", ["C1"], "传递", "甲真之再推")
        self.assertTrue(codex.verify("C2"))

    def test_derive_before_premise_exists_rejected(self):
        codex = AxiomCodex()
        codex.register_rule("传递")
        with self.assertRaises(AxiomError):
            codex.derive("C1", ["A1"], "传递", "先推后立")


class TraceDomain(unittest.TestCase):
    """溯源域：命题回溯至公理链，断链即拒。"""

    def test_trace_returns_axiom_ids(self):
        codex = AxiomCodex()
        codex.register_rule("传递")
        codex.enact("A1", "甲真")
        codex.enact("A2", "乙真")
        codex.derive("C1", ["A1", "A2"], "传递", "甲乙皆真")
        self.assertEqual(sorted(codex.trace("C1")), ["A1", "A2"])

    def test_verify_unknown_claim_false(self):
        codex = AxiomCodex()
        codex.enact("A1", "甲真")
        self.assertFalse(codex.verify("无此号"))

    def test_broken_chain_manifests(self):
        codex = AxiomCodex()
        codex.register_rule("传递")
        codex.enact("A1", "甲真")
        codex.derive("C1", ["A1"], "传递", "推论")
        # 账目被偷换：前提指向不存之号，重放即现形（断链账目拒收）
        ops = codex.ledger()
        for op in ops:
            if op["op"] == "derive":
                op["premises"] = ["被抽走的桩"]
        with self.assertRaises(AxiomError):
            AxiomCodex.replay(ops)


class ConflictDomain(unittest.TestCase):
    """矛盾域：同号两判即现形，不静默吞并。"""

    def test_rederive_same_id_rejected(self):
        codex = AxiomCodex()
        codex.register_rule("合取")
        codex.enact("A1", "甲真")
        codex.derive("C1", ["A1"], "合取", "一判")
        with self.assertRaises(AxiomError):
            codex.derive("C1", ["A1"], "合取", "两判")

    def test_axiom_and_claim_id_collision_rejected(self):
        codex = AxiomCodex()
        codex.register_rule("合取")
        codex.enact("X", "公理占号")
        with self.assertRaises(AxiomError):
            codex.derive("X", ["X"], "合取", "越号")


class DigestDomain(unittest.TestCase):
    """摘要域：同态同摘；册面一字被改，重放必现形（篡改现形铁律）。"""

    def _seed(self):
        codex = AxiomCodex()
        codex.register_rule("合取")
        codex.enact("A1", "端有真态")
        codex.derive("C1", ["A1"], "合取", "真态可验")
        return codex

    def test_digest_stable(self):
        codex = self._seed()
        self.assertEqual(codex.digest(), AxiomCodex.replay(codex.ledger()).digest())

    def test_tampered_ledger_manifests_in_digest(self):
        codex = self._seed()
        honest = codex.digest()
        ops = codex.ledger()
        for op in ops:
            if op["op"] == "enact":
                op["statement"] = "被偷换的立言"  # 册面一字被改
        self.assertNotEqual(AxiomCodex.replay(ops).digest(), honest)  # 篡改必现形

    def test_replay_bit_identical(self):
        codex = self._seed()
        rebuilt = AxiomCodex.replay(codex.ledger())
        self.assertEqual(rebuilt.digest(), codex.digest())
        self.assertEqual(rebuilt.stats(), codex.stats())

    def test_stats_counts(self):
        codex = self._seed()
        stats = codex.stats()
        self.assertEqual(stats["rules"], 1)
        self.assertEqual(stats["axioms"], 1)
        self.assertEqual(stats["claims"], 1)
        self.assertEqual(stats["ops"], 3)


class TestReplayContractDomain(unittest.TestCase):
    """域六：重放合制与账目快照契约（破口回归）。

    破口一：replay 对非 dict / 缺字段操作裸抛 AttributeError/KeyError；
    破口二：ledger() 浅拷贝，外部改 premises 列表可回渗内部账目。
    """

    def test_replay_rejects_non_dict_op(self):
        with self.assertRaises(AxiomError):
            AxiomCodex.replay([None])

    def test_replay_rejects_missing_fields(self):
        with self.assertRaises(AxiomError):
            AxiomCodex.replay([{"op": ENACT}])

    def test_replay_rejects_unknown_op(self):
        with self.assertRaises(AxiomError):
            AxiomCodex.replay([{"op": "hack"}])

    def test_ledger_snapshot_is_deep(self):
        codex = AxiomCodex()
        codex.register_rule("modus")
        codex.enact("A1", "凡人皆有死")
        codex.derive("C1", ["A1"], "modus", "苏格拉底有死")
        snapshot = codex.ledger()
        snapshot[-1]["premises"].append("A1")  # 外部篡改副本
        replayed = AxiomCodex.replay(codex.ledger())
        self.assertEqual(replayed.digest(), codex.digest())


if __name__ == "__main__":
    unittest.main()
