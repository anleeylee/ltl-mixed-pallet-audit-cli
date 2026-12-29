# -*- coding: utf-8 -*-
import math

def class_text(value):
    text = str(value)
    return text[:-2] if text.endswith(".0") else text

def audit_pallet(pallet):
    commodities=pallet["commodities"]
    if not commodities: raise ValueError("at least one commodity is required")
    tare=float(pallet.get("tare_weight",0)); gross=sum(float(c["weight"]) for c in commodities)+tare
    if gross <= 0: raise ValueError("gross weight must be positive")
    highest=max(float(c["class"]) for c in commodities)
    shares=[dict(description=c["description"],freight_class=str(c["class"]),weight_lb=float(c["weight"]),weight_share=float(c["weight"])/gross,qualifies_5pct=float(c["weight"])/gross>=0.05) for c in commodities]
    qualifying=[c for c in shares if c["qualifies_5pct"]]
    tare_class=(min((float(c["freight_class"]) for c in qualifying),default=highest)) if tare else None
    docs={k:bool(pallet.get(k,False)) for k in ("compliant_packaging","itemized_bol","packing_slip","pallet_weight_line")}
    documented_total=gross; actual=pallet.get("actual_total_weight")
    discrepancy=max(0.0,float(actual)-documented_total) if actual not in (None,"") else 0.0
    negative=bool(actual not in (None,"") and float(actual)<documented_total)
    adjusted=[]
    for c in shares:
        extra=discrepancy if float(c["freight_class"])==highest else 0.0
        adjusted.append(dict(c,discrepancy_allocation_lb=extra,adjusted_weight_lb=c["weight_lb"]+extra))
    return dict(pallet_id=pallet.get("pallet_id",""),documented_total_weight_lb=gross,
        actual_total_weight_lb=float(actual) if actual not in (None,"") else None,
        weight_discrepancy_lb=discrepancy,negative_weight_discrepancy=negative,
        generic_bol_class=class_text(highest),pallet_tare_class=class_text(tare_class) if tare_class is not None else "none",
        itemized_classes=sorted(set(c["freight_class"] for c in shares)),documentation=docs,
        documentation_complete=all(docs.values()),commodities=adjusted,
        review="Carrier discrepancy adjustment allocates the positive difference to the highest-classed article; negative differences require investigation.")

def audit(manifest): return [audit_pallet(p) for p in manifest["pallets"]]
