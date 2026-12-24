"""Download 2026 (115年) election results from the CEC election database (db.cec.gov.tw).

Saves raw JSON byte-for-byte under data/raw/cec_results_2026_20261215/ plus manifest.json.
- 115年直轄市長選舉 (C1) and 115年縣市長選舉 (C2): candidate totals by city/county.
- 115年直轄市議員選舉 區域 (T1): candidate totals by electoral district, one file per metro.
  Indigenous districts are not downloaded (excluded from the council sample).
Each record has ticket_num, ticket_percent, is_victor ('*' = elected) and is_current
(Y = incumbent of the office, as published by the CEC).

Run inside the project:  python data/code/collect_cec_results_2026_20261215.py
"""
from __future__ import annotations

import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests


def find_project_root(start: Path) -> Path:
    for candidate in (start.resolve(), *start.resolve().parents):
        if (candidate / "AGENTS.md").is_file() and (candidate / "templates").is_dir():
            return candidate
    raise FileNotFoundError("Run inside the project containing AGENTS.md and templates/.")


ROOT = find_project_root(Path(__file__).parent)
RAW_DIR = ROOT / "data" / "raw" / "cec_results_2026_20261215"
RAW_DIR.mkdir(parents=True, exist_ok=True)
BASE = "https://db.cec.gov.tw/static/elections"
HEADERS = {"User-Agent": "Mozilla/5.0 (research data collection)"}

FILES = {
    "cec_list_ELC_C1.json": f"{BASE}/list/ELC_C1.json",
    "cec_list_ELC_C2.json": f"{BASE}/list/ELC_C2.json",
    "cec_list_ELC_T1.json": f"{BASE}/list/ELC_T1.json",
    "cec_2026_C1_mayor_metro.json":
        f"{BASE}/data/tickets/ELC/C1/00/30c6d409ffd4adbb8c006ce93b1527a1/C/00_000_00_000_0000.json",
    "cec_2026_C2_mayor_county.json":
        f"{BASE}/data/tickets/ELC/C2/00/a6c6cd25c412b6f615fd67cf86a33ca1/C/00_000_00_000_0000.json",
}
T1_THEME = "7b2f866651534cb46df965eb46833293"  # 115年直轄市議員選舉 區域
for prv, city in {"63": "Taipei", "64": "Kaohsiung", "65": "NewTaipei",
                  "66": "Taichung", "67": "Tainan", "68": "Taoyuan"}.items():
    FILES[f"cec_2026_T1_council_{prv}_{city}.json"] = (
        f"{BASE}/data/tickets/ELC/T1/T1/{T1_THEME}/A/{prv}_000_00_000_0000.json")

manifest_path = RAW_DIR / "manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
for name, url in FILES.items():
    path = RAW_DIR / name
    if path.exists():
        print(f"keep  {name}")
        continue
    r = requests.get(url, headers=HEADERS, timeout=120)
    r.raise_for_status()
    json.loads(r.content)
    path.write_bytes(r.content)
    manifest[name] = {"url": url, "downloaded_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                      "bytes": len(r.content), "sha256": hashlib.sha256(r.content).hexdigest()}
    print(f"saved {name} ({len(r.content):,} bytes)")
    time.sleep(1.0)
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
