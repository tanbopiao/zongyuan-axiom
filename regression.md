# 回归铁律 · zongyuan-axiom

五域契约，任何改动不得破例：

| 域 | 铁律 | 用例 |
|----|------|------|
| 立法域 | 公理在册即立；编号重复即拒（重复立法即现形）；空言即拒；推导之法重复即拒 | test_enact_registers_axiom / test_duplicate_axiom_id_rejected / test_empty_statement_rejected |
| 推导域 | 前提须为已立公理或已证命题；推导之法须在册；先推后立即拒 | test_derive_from_axioms / test_unknown_premise_rejected / test_derive_before_premise_exists_rejected |
| 溯源域 | 命题回溯至公理链；断链即伪；未知编号即伪；断链账目重放即现形 | test_trace_returns_axiom_ids / test_verify_unknown_claim_false / test_broken_chain_manifests |
| 矛盾域 | 同号两判即现形；公理与命题越号即拒 | test_rederive_same_id_rejected / test_axiom_and_claim_id_collision_rejected |
| 摘要域 | 同态同摘；册面一字被改，重放摘要必不一致（篡改现形铁律）；重放逐位一致 | test_digest_stable / test_tampered_ledger_manifests_in_digest / test_replay_bit_identical |

运行：

```bash
python3 -m unittest discover -s . -p "test_*.py"
```

## 重放与快照契约（2026-11-29 增补）
- replay 逐笔校验操作合制：非 dict、缺字段、未知操作一律抛 AxiomError，不裸抛异常。
- ledger() 返回深快照：列表字段一并复制，外部改动不回渗内部账目。
- trace 保证公理链完备，不保证返回次序。
