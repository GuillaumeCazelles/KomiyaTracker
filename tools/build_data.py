"""Build the Komiya card snapshot from TCGdex (FR) with image fallbacks.
Usage: python -I build_data.py <data_dir> <out.json>
"""
import json, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

DATA, OUT = sys.argv[1], sys.argv[2]
API = "https://api.tcgdex.net/v2"
UA = {"User-Agent": "komiya-tracker-build"}

def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            if i == tries - 1: return None
            time.sleep(1 + i)

POCKET = re.compile(r"^(A\d|B\d|P-A|P-B)")
lst = json.load(open(f"{DATA}/komiya_fr.json", encoding="utf-8"))
lst = [c for c in lst if not POCKET.match(c["id"])]

# Images checked by hand when no TCGdex FR image exists.
FALLBACK = {
    "sm3.5-6": "https://assets.tcgdex.net/de/sm/sm3.5/6/high.webp",
    "sm3.5-33": "https://assets.tcgdex.net/de/sm/sm3.5/33/high.webp",
    "sm3.5-38": "https://assets.tcgdex.net/de/sm/sm3.5/38/high.webp",
    "basep-32": "https://assets.tcgdex.net/en/base/basep/32/high.webp",
    "dp5-43": "https://assets.tcgdex.net/en/dp/dp5/43/high.webp",
    "dp5-50": "https://assets.tcgdex.net/en/dp/dp5/50/high.webp",
    "dp7-50": "https://assets.tcgdex.net/en/dp/dp7/50/high.webp",
    "sm11-50": "https://assets.tcgdex.net/en/sm/sm11/50/high.webp",
    "dp7-56": "https://assets.tcgdex.net/en/dp/dp7/56/high.webp",
    "dp7-65": "https://assets.tcgdex.net/en/dp/dp7/65/high.webp",
    "dp7-76": "https://assets.tcgdex.net/en/dp/dp7/76/high.webp",
    "tk-ex-latio-4": "https://images.pokemontcg.io/tk1b/4_hires.png",
    "2016xy-7": "https://images.pokemontcg.io/mcd16/7_hires.png",
    "swsh12.5gg-GG04": "https://images.pokemontcg.io/swsh12pt5gg/GG04_hires.png",
    "smp-SM169": "https://images.pokemontcg.io/smp/SM169_hires.png",
}

def price(d):
    if not d: return None
    cm = (d.get("pricing") or {}).get("cardmarket")
    if not cm:
        for v in d.get("variants_detailed") or []:
            cm = (v.get("pricing") or {}).get("cardmarket")
            if cm: break
    if not cm: return None
    v = cm.get("trend") or cm.get("trend-holo") or cm.get("avg") or cm.get("low")
    return round(v, 2) if v else None

def detail(c):
    return c, get(f"{API}/fr/cards/{c['id']}")

with ThreadPoolExecutor(6) as ex:
    details = list(ex.map(detail, lst))

set_ids = sorted({(d or {}).get("set", {}).get("id") or c["id"].rsplit("-", 1)[0] for c, d in details})
sets = {}
with ThreadPoolExecutor(6) as ex:
    for sid, s in zip(set_ids, ex.map(lambda s: get(f"{API}/fr/sets/{s}"), set_ids)):
        sets[sid] = s or {}

out_sets, cards = {}, []
for c, d in details:
    d = d or {}
    sid = d.get("set", {}).get("id") or c["id"].rsplit("-", 1)[0]
    s = sets.get(sid, {})
    if sid not in out_sets:
        out_sets[sid] = {"name": s.get("name") or d.get("set", {}).get("name") or sid,
                         "serie": (s.get("serie") or {}).get("name", ""),
                         "date": s.get("releaseDate") or "",
                         "total": (s.get("cardCount") or {}).get("official")}
    img = c.get("image")
    img = f"{img}/high.webp" if img else FALLBACK.get(c["id"], "")
    cards.append({
        "id": c["id"], "s": sid, "n": c["localId"], "name": c["name"],
        "img": img, "lang": "fr" if c.get("image") else ("" if not img else "autre"),
        "r": d.get("rarity") or "", "dex": (d.get("dexId") or [None])[0],
        "cat": d.get("category") or "", "p": price(d),
    })

def numkey(n):
    m = re.match(r"(\D*)(\d+)", n)
    return (m.group(1), int(m.group(2))) if m else (n, 0)

cards.sort(key=lambda c: (out_sets[c["s"]]["date"] or "9999", c["s"], numkey(c["n"])))
json.dump({"date": time.strftime("%Y-%m-%d"), "sets": out_sets, "cards": cards},
          open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(cards), "cards,", len(out_sets), "sets,",
      sum(1 for c in cards if not c["img"]), "without image,",
      sum(1 for c in cards if c["p"] is None), "without price,",
      sum(1 for c in cards if not out_sets[c["s"]]["date"]), "without set date")
