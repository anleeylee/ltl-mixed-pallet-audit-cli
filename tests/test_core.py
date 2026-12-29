# -*- coding: utf-8 -*-
import unittest
from ltl_mixed_pallet_audit.core import audit_pallet
class MixedTests(unittest.TestCase):
    def base(self): return dict(pallet_id="P1",tare_weight=40,compliant_packaging=True,itemized_bol=True,packing_slip=True,pallet_weight_line=True,commodities=[dict(description="A",weight=160,**{"class":70}),dict(description="B",weight=800,**{"class":85})])
    def test_generic_and_itemized(self):
        r=audit_pallet(self.base()); self.assertEqual(r["generic_bol_class"],"85"); self.assertEqual(r["pallet_tare_class"],"70"); self.assertTrue(r["documentation_complete"])
    def test_five_percent(self):
        p=self.base(); p["commodities"][0]["weight"]=20; p["commodities"][1]["weight"]=940
        r=audit_pallet(p); self.assertFalse(r["commodities"][0]["qualifies_5pct"]); self.assertEqual(r["pallet_tare_class"],"85")
    def test_discrepancy(self):
        p=self.base(); p["actual_total_weight"]=1100; r=audit_pallet(p)
        self.assertEqual(r["weight_discrepancy_lb"],100); self.assertEqual(r["commodities"][1]["discrepancy_allocation_lb"],100)
    def test_missing_docs(self):
        p=self.base(); p["packing_slip"]=False; self.assertFalse(audit_pallet(p)["documentation_complete"])
if __name__ == "__main__": unittest.main()
