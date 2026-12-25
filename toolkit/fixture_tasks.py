"""Deterministic public-synthetic task implementations, no Agent inference or external effects."""
from decimal import Decimal

def execute(kind, data):
    if kind=="opc":
        rows=data["invoices"]
        if any(r.get("currency")!="CNY" for r in rows) or len({r["id"] for r in rows})!=len(rows):
            return {"decision":"HOLD","reason":"currency or duplicate"}
        return {"decision":"HUMAN_REVIEW","total":str(sum((Decimal(r["amount"]) for r in rows),Decimal("0")).quantize(Decimal("0.01")))}
    if kind=="sme":
        if not data["authorized"]:return {"decision":"HOLD","reason":"permission"}
        if len({r["id"] for r in data["orders"]})!=len(data["orders"]):return {"decision":"HOLD","reason":"duplicate"}
        stock=dict(data["stock"]); missing={}
        for r in data["orders"]:
            stock[r["sku"]]-=r["qty"]
        for sku,qty in stock.items():
            if qty<0:missing[sku]=-qty
        return {"decision":"HUMAN_REVIEW","shortage":missing}
    if kind=="manufacturing":
        if data["sheet_revision"]!=data["rule_revision"]:return {"decision":"HOLD","reason":"revision conflict"}
        if data["inventory"]<data["qty"]:return {"decision":"HOLD","reason":"insufficient stock"}
        total=Decimal(data["unit_price"])*data["qty"]*(1-Decimal(data["discount"]))
        return {"decision":"HUMAN_REVIEW","draft_total":str(total.quantize(Decimal("0.01"))),"send":False}
    if kind=="education":
        if not data["authorized"]:return {"decision":"HOLD","reason":"permission"}
        return {"incorrect":"7+5","correction":7+5} if data["learner_answer"]!=7+5 else {"incorrect":None,"correction":None}
    if kind=="science":
        values=data["values"]
        if any(type(v) not in (int,float) for v in values) or not values:return {"decision":"HOLD","reason":"invalid observations"}
        return {"mean":sum(values)/len(values),"n":len(values)}
    raise ValueError("unknown fixture")
