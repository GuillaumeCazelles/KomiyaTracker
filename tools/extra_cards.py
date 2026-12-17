"""Add the Komiya cards TCGdex FR misses to the snapshot built by build_data.py.

Two groups, both cross-checked against Bulbapedia's "Illus. by Tomokazu Komiya" category:
- cards released outside Japan but absent from TCGdex FR (data and image from TCGdex EN);
- Japan-only cards (data and image from Bulbapedia, written out below).

Usage: python -I -X utf8 tools/extra_cards.py <komiya.json> <pokedex index.html>
"""
import json, re, sys, time, urllib.request

SNAP, POKEDEX = sys.argv[1], sys.argv[2]
UA = {"User-Agent": "komiya-tracker-build"}

def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            if i == tries - 1: return None
            time.sleep(1 + i)

# French Pokémon names, from Mon Pokédex's own table (index = national dex number - 1).
dex_src = open(POKEDEX, encoding="utf-8").read()
DEX = json.loads(re.search(r"const DEX = (\[.*?\]);\n", dex_src, re.S).group(1))
fr_name = lambda n: DEX[n - 1][0]

EN_ONLY = ["ecard3-50", "ecard3-51", "ecard3-52", "ecard3-60", "ecard3-61", "ecard3-79", "ecard3-112",
           "ex7-13", "ex7-28", "ex7-43", "ex7-60", "ex7-79",
           "pl4-41", "pl4-57", "pl4-61",
           "bw11-23", "bw11-49", "bw11-99",
           "basep-43"]

BULBA = "https://archives.bulbagarden.net/media/upload/"
# id, set id, number, French name, dex, sort date, image path on Bulbapedia, rarity
JP_SETS = {
    "jp-vending1": ("Expansion Sheet 1 (Vending)", "1998"),
    "jp-vending2": ("Expansion Sheet 2 (Vending)", "1999"),
    "jp-vending3": ("Expansion Sheet 3 (Vending)", "1999"),
    "jp-fanclub": ("Promo Pokémon Fan Club", "2000"),
    "jp-vs": ("Pokémon Card ★VS", "2001"),
    "jp-garura": ("Promo tournoi New Garura", "2002-02"),
    "jp-play": ("Promo PLAY (Summer Battle Road)", "2003"),
    "jp-smp": ("Promo SM-P (exposition Munch)", "2018-11"),
    "jp-m7": ("Aura Seeker (M7)", "2026"),
}
JP = [
    ("jp-vending1-weedle", "jp-vending1", "—", fr_name(13), 13, "5/53/WeedleVendingS1.jpg", "Commune"),
    ("jp-vending1-doduo", "jp-vending1", "—", fr_name(84), 84, "2/2b/DoduoVendingS1.jpg", "Commune"),
    ("jp-vending1-chansey", "jp-vending1", "—", fr_name(113), 113, "d/d8/ChanseyVendingS1.jpg", "Peu Commune"),
    ("jp-vending2-machop", "jp-vending2", "—", fr_name(66), 66, "6/61/MachopVendingS2.jpg", "Commune"),
    ("jp-vending2-onix", "jp-vending2", "—", fr_name(95), 95, "4/49/OnixVendingS2.jpg", "Peu Commune"),
    ("jp-vending2-voltorb", "jp-vending2", "—", fr_name(100), 100, "b/bf/VoltorbVendingS2.jpg", "Commune"),
    ("jp-vending2-koffing", "jp-vending2", "—", fr_name(109), 109, "7/7b/KoffingVending2.jpg", "Commune"),
    ("jp-vending3-growlithe", "jp-vending3", "—", fr_name(58), 58, "6/67/GrowlitheVendingS3.jpg", "Commune"),
    ("jp-vending3-machoke", "jp-vending3", "—", fr_name(67), 67, "a/a7/MachokeVendingS3.jpg", "Commune"),
    ("jp-vending3-rhydon", "jp-vending3", "—", fr_name(112), 112, "7/7d/RhydonVendingS3.jpg", "Peu Commune"),
    ("jp-vending3-seadra", "jp-vending3", "—", fr_name(117), 117, "1/18/SeadraVendingS3.jpg", "Peu Commune"),
    ("jp-fanclub-newyear", "jp-fanclub", "—", "Cadeau du Nouvel An", None, "4/45/NewYearPresentFanClubPromo.jpg", "Promo"),
    ("jp-vs-061", "jp-vs", "061/141", f"{fr_name(15)} de Jeannine", 15, "4/42/JanineBeedrillTyranitarHalfDeck.jpg", "Commune"),
    ("jp-vs-062", "jp-vs", "062/141", f"{fr_name(24)} de Jeannine", 24, "f/f4/JanineArbokVS62.jpg", "Commune"),
    ("jp-vs-063", "jp-vs", "063/141", f"{fr_name(49)} de Jeannine", 49, "e/eb/JanineVenomothVS63.jpg", "Commune"),
    ("jp-vs-064", "jp-vs", "064/141", f"{fr_name(110)} de Jeannine", 110, "5/59/JanineWeezingVS64.jpg", "Commune"),
    ("jp-vs-065", "jp-vs", "065/141", f"{fr_name(168)} de Jeannine", 168, "0/07/JanineAriadosVS65.jpg", "Commune"),
    ("jp-vs-066", "jp-vs", "066/141", f"{fr_name(169)} de Jeannine", 169, "8/83/JanineCrobatVS66.jpg", "Commune"),
    ("jp-vs-067", "jp-vs", "067/141", f"{fr_name(213)} de Jeannine", 213, "8/84/JanineShuckleVS67.jpg", "Commune"),
    ("jp-garura-027", "jp-garura", "027/P", "Changement de génération !", None, "6/6d/TouchGenerationChangePPromo27.jpg", "Promo"),
    ("jp-play-008", "jp-play", "008/PLAY", "Fan de cartes Pokémon", None, "0/0d/Pok%C3%A9monCardFanPLAYPromo8.jpg", "Promo"),
    ("jp-smp-286", "jp-smp", "286/SM-P", f"{fr_name(54)} (Le Cri)", 54, "0/07/PsyduckSMPromo286.jpg", "Promo"),
    ("jp-m7-060", "jp-m7", "060/078", fr_name(965), 965, "6/65/VaroomAuraSeeker60.jpg", "Commune"),
]

snap = json.load(open(SNAP, encoding="utf-8"))
have = {c["id"] for c in snap["cards"]}
cards = [c for c in snap["cards"] if not c.get("ed")]  # rebuildable: drop earlier extras

def price(d):
    cm = (d.get("pricing") or {}).get("cardmarket")
    if not cm:
        for v in d.get("variants_detailed") or []:
            cm = (v.get("pricing") or {}).get("cardmarket")
            if cm: break
    v = cm and (cm.get("trend") or cm.get("trend-holo") or cm.get("avg") or cm.get("low"))
    return round(v, 2) if v else None

RAR = {"Common": "Commune", "Uncommon": "Peu Commune", "Rare": "Rare", "Rare Holo": "Holo Rare", "Promo": "Promo"}
for cid in EN_ONLY:
    d = get(f"https://api.tcgdex.net/v2/en/cards/{cid}") or {}
    assert (d.get("illustrator") or "") == "Tomokazu Komiya", cid
    sid = d["set"]["id"]
    if sid not in snap["sets"]:
        s_fr = get(f"https://api.tcgdex.net/v2/fr/sets/{sid}") or {}
        s_en = get(f"https://api.tcgdex.net/v2/en/sets/{sid}") or {}
        s = s_fr or s_en
        snap["sets"][sid] = {"name": s.get("name") or d["set"]["name"], "serie": (s.get("serie") or {}).get("name", ""),
                             "date": s.get("releaseDate") or s_en.get("releaseDate") or "",
                             "total": (s.get("cardCount") or {}).get("official")}
    dex = (d.get("dexId") or [None])[0]
    cards.append({"id": cid, "s": sid, "n": d["localId"], "name": fr_name(dex) if dex else d["name"],
                  "img": f"{d['image']}/high.webp" if d.get("image") else "", "lang": "en",
                  "r": RAR.get(d.get("rarity") or "", d.get("rarity") or ""), "dex": dex, "cat": d.get("category") or "", "p": price(d), "ed": "en"})

for sid, (name, date) in JP_SETS.items():
    snap["sets"][sid] = {"name": name, "serie": "Exclusivités japonaises", "date": date, "total": None}
for cid, sid, num, name, dex, path, rar in JP:
    cards.append({"id": cid, "s": sid, "n": num, "name": name, "img": BULBA + path, "lang": "jp",
                  "r": rar, "dex": dex, "cat": "", "p": None, "ed": "jp"})

def numkey(n):
    m = re.match(r"(\D*)(\d+)", n)
    return (m.group(1), int(m.group(2))) if m else (n, 0)
cards.sort(key=lambda c: (snap["sets"][c["s"]]["date"] or "9999", c["s"], numkey(c["n"])))
snap["cards"] = cards
json.dump(snap, open(SNAP, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(cards), "cards;", sum(c.get("ed") == "en" for c in cards), "without FR listing;",
      sum(c.get("ed") == "jp" for c in cards), "Japan-only")
