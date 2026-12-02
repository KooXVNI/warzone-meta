"""Calculează build-ul „Build recomandat” (consens) din scripts/sources.json și îl scrie în data/meta.json.

Reguli:
- un slot intră în build dacă îl folosesc cele mai multe surse (max. 5 sloturi, cât permite jocul);
- pe fiecare slot câștigă atașamentul ales de cele mai multe surse;
- la egalitate câștigă sursa cea mai recentă și e marcat ca „împărțit”.
Rulează: python3 scripts/consensus.py
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDER = ["Optic", "Muzzle", "Barrel", "Underbarrel", "Magazine", "Stock", "Rear Grip", "Ammunition", "Laser", "Bolt", "Comb"]

# Tier-list Dexerto pentru Warzone Season 1 (publicat 6 nov 2026, înainte de patch-ul din 2 dec)
DEXERTO = {
    "S": ["CSG-35", "Han 86", "ISO Nightshade", "KG-7 Vulcan", "M4", "VEL 46"],
    "A": ["Astaroth .57", "Axion", "Cronen Osprey", "FiNN LMG", "Hyeon Burst", "PPSh-41", "WZ.55 Striga", "X-58 Nyx"],
    "B": ["APOC-338", "Cronen Squall", "Kastov 762", "Mosin-Nagant", "Oden", "Patriot XMR", "Rezi 12", "SANG 9mm", "Signal 50"],
    "C": [".50 GS", "MAR-9", "Mojave .357", "Oris 8.6", "Type 73", "Warlord"],
}
DEX = {w: t for t, ws in DEXERTO.items() for w in ws}


def consensus(sources):
    newest = sorted(sources, key=lambda s: s["date"], reverse=True)
    use = Counter(slot for s in sources for slot in s["slots"])
    ranked = sorted(use, key=lambda k: (-use[k], ORDER.index(k)))
    # la egalitate între sloturi pentru ultimul loc, câștigă slotul din sursa cea mai recentă
    slots = ranked[:5]
    edge = use[slots[-1]] if len(ranked) > 5 else None
    left_out = [k for k in ranked[5:] if use[k] == edge]
    if left_out:
        tied_slots = [k for k in ranked if use[k] == edge]
        keep = [k for k in tied_slots if k in newest[0]["slots"]] + [k for k in tied_slots if k not in newest[0]["slots"]]
        n_keep = sum(1 for k in slots if use[k] == edge)
        slots = [k for k in slots if use[k] != edge] + keep[:n_keep]
        left_out = keep[n_keep:]
    out = []
    for slot in sorted(slots, key=ORDER.index):
        votes = Counter(s["slots"][slot] for s in sources if slot in s["slots"])
        top = max(votes.values())
        tied = [a for a, c in votes.items() if c == top]
        pick = next(s["slots"][slot] for s in newest if s["slots"].get(slot) in tied)
        alt = [f"{a} ({c})" for a, c in votes.most_common() if a != pick]
        slot_tie = bool(left_out) and use[slot] == edge
        if slot_tie:
            for k in left_out:
                for a, c in Counter(s["slots"][k] for s in sources if k in s["slots"]).most_common():
                    alt.append(f"{k}: {a} ({c})")
        out.append({
            "slot": slot, "name": pick, "votes": top, "of": len(sources),
            "split": len(tied) > 1 or slot_tie, "alt": alt,
        })
    return out


def main():
    src = json.loads((ROOT / "scripts/sources.json").read_text(encoding="utf-8"))
    meta = json.loads((ROOT / "data/meta.json").read_text(encoding="utf-8"))
    for tier in meta["modes"]["br"]["tiers"]:
        for w in tier["weapons"]:
            w.pop("consensus", None); w.pop("streamer", None)
            if w["name"] in DEX:
                w["dexerto"] = DEX[w["name"]]
            key = f'{w["name"]}|{w["role"]}'
            if key in src:
                s = src[key]
                w["consensus"] = {
                    "slots": consensus(s["sources"]),
                    "sources": [{k: x[k] for k in ("name", "url", "date")} for x in s["sources"]],
                }
                if "streamer" in s:
                    st = s["streamer"]
                    w["streamer"] = {
                        "name": st["name"], "url": st["url"], "date": st["date"], "note": st.get("note"),
                        "slots": [[k, v] for k, v in sorted(st["slots"].items(), key=lambda kv: ORDER.index(kv[0]))],
                    }
    meta["modes"]["br"]["dexertoSource"] = {"name": "Dexerto – tier list Warzone Season 1", "url": "https://www.dexerto.com/wikis/warzone/weapon-tier-list/", "date": "2026-11-06"}
    (ROOT / "data/meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for tier in meta["modes"]["br"]["tiers"]:
        for w in tier["weapons"]:
            if "consensus" in w:
                print(f'{w["name"]} ({w["role"]}): ' + " | ".join(
                    f'{c["slot"]}: {c["name"]} {c["votes"]}/{c["of"]}{" ÎMPĂRȚIT" if c["split"] else ""}' for c in w["consensus"]["slots"]))


if __name__ == "__main__":
    main()
