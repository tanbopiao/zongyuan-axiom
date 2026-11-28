"""枢纽公理内核 —— 公理裁决（zongyuan-axiom）

道统出处：枢纽定枢，公理立极——万法之源，裁决之基；
公理者，不证自明之约，万命题溯之而后立。
工程映射：纯标准库的公理裁决内核——立法在册、推导在册、
溯源断链即拒、重复立法即现形、重放逐位一致。

# 生长记录 2026-11-28：内核 v0.1 落地，五域回归全绿
# 生长记录 2026-11-29：replay 补操作合制校验（裸异常破口）；
#                      ledger() 改深快照（读接口外改回渗破口）；新增 MCP 门面
"""

import hashlib
import json

ENACT = "enact"          # 立法
DERIVE = "derive"        # 推导
REGISTER_RULE = "register_rule"  # 立推导之法


class AxiomError(ValueError):
    """册不合制：重复立法、空言立法、前提缺失或推导之法未立，一律拒收。"""


def _canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


class AxiomCodex:
    """公理册：立法、推导、溯源、裁决，只追加可重放。"""

    def __init__(self):
        self._rules = {}     # 推导之法：法名 → True
        self._axioms = {}    # 公理：编号 → 立言
        self._claims = {}    # 命题：编号 → {"premises","rule","statement"}
        self._ledger = []    # 只追加操作序

    # ---- 账目域 ----
    def _record(self, op):
        self._ledger.append(dict(op))

    # ---- 立法域 ----
    def register_rule(self, name):
        """立推导之法：法名重复即拒。"""
        if not isinstance(name, str) or not name:
            raise AxiomError("推导之法须有非空法名")
        if name in self._rules:
            raise AxiomError(f"推导之法已立：{name}")
        self._rules[name] = True
        self._record({"op": REGISTER_RULE, "name": name})
        return name

    def enact(self, axiom_id, statement):
        """立法：编号重复即拒（重复立法即现形），空言即拒。"""
        if not isinstance(axiom_id, str) or not axiom_id:
            raise AxiomError("公理编号须为非空字符串")
        if not isinstance(statement, str) or not statement:
            raise AxiomError("公理须有非空立言")
        if axiom_id in self._axioms or axiom_id in self._claims:
            raise AxiomError(f"编号已立，重复立法即现形：{axiom_id}")
        self._axioms[axiom_id] = statement
        self._record({"op": ENACT, "id": axiom_id, "statement": statement})
        return axiom_id

    # ---- 推导域 ----
    def derive(self, claim_id, premises, rule, statement):
        """推导：前提须为已立公理或已证命题，推导之法须在册；编号重复即拒。"""
        if not isinstance(claim_id, str) or not claim_id:
            raise AxiomError("命题编号须为非空字符串")
        if not isinstance(statement, str) or not statement:
            raise AxiomError("命题须有非空立言")
        if claim_id in self._axioms or claim_id in self._claims:
            raise AxiomError(f"编号已立，重复立法即现形：{claim_id}")
        if rule not in self._rules:
            raise AxiomError(f"推导之法未立：{rule}")
        if not isinstance(premises, list) or not premises:
            raise AxiomError("前提须为非空编号列表")
        for pid in premises:
            if pid not in self._axioms and pid not in self._claims:
                raise AxiomError(f"前提缺失，推导即拒：{pid}")
        self._claims[claim_id] = {
            "premises": list(premises), "rule": rule, "statement": statement,
        }
        self._record({"op": DERIVE, "id": claim_id, "premises": list(premises),
                      "rule": rule, "statement": statement})
        return claim_id

    # ---- 溯源域 ----
    def trace(self, claim_id):
        """溯源：命题回溯至公理链；断链即拒（返回 None）。"""
        if claim_id in self._axioms:
            return [claim_id]
        if claim_id not in self._claims:
            return None
        seen, stack, order = set(), [claim_id], []
        while stack:
            current = stack.pop()
            if current in seen:
                continue
            seen.add(current)
            if current in self._axioms:
                order.append(current)
                continue
            claim = self._claims.get(current)
            if claim is None:
                return None  # 断链：前提不存，溯源即拒
            stack.extend(claim["premises"])
        return order

    def verify(self, claim_id):
        """核验：溯源通达公理即为真；断链或未知即伪。"""
        return self.trace(claim_id) is not None

    # ---- 重放域 ----
    _OP_FIELDS = {
        REGISTER_RULE: ("name",),
        ENACT: ("id", "statement"),
        DERIVE: ("id", "premises", "rule", "statement"),
    }

    @classmethod
    def replay(cls, ops):
        """重放：从空册按操作序重演，逐位重建公理册；操作不合制即拒。"""
        codex = cls()
        for position, op in enumerate(ops, start=1):
            if not isinstance(op, dict):
                raise AxiomError(f"第 {position} 笔操作不合制：须为操作字典")
            kind = op.get("op")
            if kind not in cls._OP_FIELDS:
                raise AxiomError(f"第 {position} 笔操作未知：{kind}")
            missing = [f for f in cls._OP_FIELDS[kind] if f not in op]
            if missing:
                raise AxiomError(f"第 {position} 笔操作缺字段：{'、'.join(missing)}")
            if kind == REGISTER_RULE:
                codex.register_rule(op["name"])
            elif kind == ENACT:
                codex.enact(op["id"], op["statement"])
            elif kind == DERIVE:
                codex.derive(op["id"], op["premises"], op["rule"], op["statement"])
        return codex

    def ledger(self):
        """操作序只读快照：列表字段一并复制，外部改动不回渗账目。"""
        return [{k: (list(v) if isinstance(v, list) else v) for k, v in op.items()}
                for op in self._ledger]

    # ---- 摘要域 ----
    def digest(self):
        """摘要：SHA-256(canonical 册态)。册面一字被改，重放必现形。"""
        state = {
            "rules": sorted(self._rules),
            "axioms": {k: self._axioms[k] for k in sorted(self._axioms)},
            "claims": {k: self._claims[k] for k in sorted(self._claims)},
        }
        return hashlib.sha256(_canonical(state).encode("utf-8")).hexdigest()

    def stats(self):
        return {
            "rules": len(self._rules),
            "axioms": len(self._axioms),
            "claims": len(self._claims),
            "ops": len(self._ledger),
        }

    def describe(self):
        return {"name": "zongyuan-axiom", "role": "公理裁决内核",
                "axioms": len(self._axioms), "claims": len(self._claims)}
