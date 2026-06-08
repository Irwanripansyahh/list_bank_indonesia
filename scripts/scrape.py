"""
Fetch semua data bank dari ATM Bersama API,
download logo ke /images/, dan update api/list_bank.json.
"""

import json
import os
import re
import urllib.request
from pathlib import Path

API_URL = (
    "https://cms1.atmbersama.com/api/v2/bank/get"
    "?mode=paginated&search=&page%5Bsize%5D=200&page%5Bnumber%5D=1"
)
IMAGE_BASE = "https://cms1.atmbersama.com/storage/"  # hanya untuk download, tidak disimpan ke JSON

ROOT = Path(__file__).parent.parent
IMAGES_DIR = ROOT / "images"
API_DIR = ROOT / "api"

IMAGES_DIR.mkdir(exist_ok=True)
API_DIR.mkdir(exist_ok=True)


def safe_filename(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_.-]", "_", name)


def download_image(src: str, bank_code: str, bank_name: str) -> str | None:
    if not src:
        return None
    ext = src.rsplit(".", 1)[-1] if "." in src else "png"
    filename = f"{bank_code}_{safe_filename(bank_name)}.{ext}"
    dest = IMAGES_DIR / filename
    if not dest.exists():
        url = IMAGE_BASE + src
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                dest.write_bytes(r.read())
            print(f"  downloaded: {filename}")
        except Exception as e:
            print(f"  WARN: failed {filename}: {e}")
            return None
    return f"images/{filename}"


def main():
    req = urllib.request.Request(API_URL, headers={"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = json.loads(r.read())

    banks = []
    for bank in raw:
        logo_src = (bank.get("logo") or {}).get("src", "")
        local_path = download_image(logo_src, bank["code"], bank["name"])

        banks.append({
            "id": bank["id"],
            "name": bank["name"],
            "code": bank["code"],
            "image_local": local_path,
        })

    banks.sort(key=lambda x: int(x["code"]) if x["code"].isdigit() else 9999)

    output = {
        "status": "success",
        "source": "ATM Bersama (https://atmbersama.com/banks)",
        "total": len(banks),
        "data": banks,
    }

    out_path = API_DIR / "list_bank.json"
    out_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nDone: {len(banks)} banks → {out_path}")


if __name__ == "__main__":
    main()
