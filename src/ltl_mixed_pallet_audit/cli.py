# -*- coding: utf-8 -*-
import argparse,csv,json
from pathlib import Path
from .core import audit

def main():
    ap=argparse.ArgumentParser(description="Batch NMFC Item 640 mixed-pallet audit")
    ap.add_argument("input",type=Path); ap.add_argument("--json",type=Path,required=True); ap.add_argument("--csv",type=Path)
    a=ap.parse_args(); data=json.loads(a.input.read_text(encoding="utf-8")); results=audit(data)
    a.json.write_text(json.dumps(dict(rule_version="Item 640 Sec. 3(b); Docket 2026-3 disapproved",pallets=results),indent=2),encoding="utf-8")
    if a.csv:
        fields=["pallet_id","documented_total_weight_lb","actual_total_weight_lb","weight_discrepancy_lb","generic_bol_class","pallet_tare_class","documentation_complete"]
        with a.csv.open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore"); w.writeheader(); w.writerows(results)
    print(json.dumps(dict(pallets=len(results),incomplete=sum(not p["documentation_complete"] for p in results),output=str(a.json))))
if __name__ == "__main__": main()
