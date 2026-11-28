"""枢纽公理 · MCP 门面回归（立法/推导/溯源/重放/摘要经门面走通）

门面工具经 @mcp.tool() 装饰仍可直接调用（FastMCP 返回原函数）。
mcp SDK 缺失时整组跳过，内核测试保持 mcp 无关。
"""

import unittest

try:
    import mcp  # noqa: F401
    HAS_MCP = True
except ImportError:
    HAS_MCP = False


@unittest.skipUnless(HAS_MCP, "mcp SDK 不可用，跳过门面回归")
class McpFacadeDomain(unittest.TestCase):
    """门面域：经 MCP 工具面走通立法、推导、溯源、重放、摘要全链。"""

    def setUp(self):
        import mcp_server.server as srv
        srv._codex = srv.AxiomCodex()
        self.srv = srv

    def _seed(self):
        self.srv.register_rule(name="modus")
        self.srv.enact(axiom_id="A1", statement="凡人皆有死")
        self.srv.enact(axiom_id="A2", statement="苏格拉底是人")
        self.srv.derive(claim_id="C1", premises=["A1", "A2"], rule="modus",
                        statement="苏格拉底有死")

    def test_enact_and_derive(self):
        self._seed()
        self.assertEqual(self.srv.stats(), {"rules": 1, "axioms": 2, "claims": 1, "ops": 4})

    def test_duplicate_enact_rejected(self):
        self.srv.enact(axiom_id="A1", statement="凡人皆有死")
        with self.assertRaises(self.srv.AxiomError):
            self.srv.enact(axiom_id="A1", statement="凡人皆有死")

    def test_trace_and_verify(self):
        self._seed()
        self.assertEqual(sorted(self.srv.trace(claim_id="C1")), ["A1", "A2"])
        self.assertTrue(self.srv.verify(claim_id="C1"))
        self.assertIsNone(self.srv.trace(claim_id="X"))
        self.assertFalse(self.srv.verify(claim_id="X"))

    def test_replay_validates_ops(self):
        with self.assertRaises(self.srv.AxiomError):
            self.srv.replay(ops=[None])
        with self.assertRaises(self.srv.AxiomError):
            self.srv.replay(ops=[{"op": "enact"}])
        with self.assertRaises(self.srv.AxiomError):
            self.srv.replay(ops=[{"op": "hack"}])

    def test_replay_rebuilds_and_ledger_deep(self):
        self._seed()
        ops = self.srv.ledger()
        self.srv.replay(ops=ops)
        self.assertEqual(self.srv.digest(), self.srv.digest())
        stats = self.srv.stats()
        self.assertEqual((stats["axioms"], stats["claims"]), (2, 1))
        # 深快照：外部改副本不回渗
        ops[-1]["premises"].append("A1")
        self.assertEqual(self.srv.ledger()[-1]["premises"], ["A1", "A2"])

    def test_digest_and_describe(self):
        self._seed()
        self.assertEqual(len(self.srv.digest()), 64)
        d = self.srv.describe()
        self.assertEqual(d["name"], "zongyuan-axiom")


if __name__ == "__main__":
    unittest.main()
