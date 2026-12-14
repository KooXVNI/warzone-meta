"""Generează data/camos.json – camourile Shared (Special) din MW4.

Surse (verificate pe 14 dec 2026):
- Destructoid, „All camos in Modern Warfare 4” (cerințe MP + DMZ pentru toate cele 33 de arme de la lansare)
- MyPandaPlay, „All 127 MW4 Camos” (nivelul armei la care se deschide fiecare camo)
- CODMunity Camo Tracker MW4 (MP + DMZ + Warzone pentru KG-7 Vulcan, Rezi 12, ISO Nightshade, FiNN LMG, MAR-9, SANG 9mm)
- mw4camo.com (MP + DMZ + Warzone pentru cele 8 puști de asalt)
Unde sursele se contrazic, camoul primește `check` cu explicația.
Rulează: python3 scripts/build_camos.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

T = {
    "mounted": "{n} kill-uri sprijinit (mounted)",
    "silenced": "{n} kill-uri cu amortizor (suppressor)",
    "nodie": "{k} kill-uri fără să mori, de {t} ori",
    "nodmg": "{k} kill-uri fără să iei damage, de {t} ori",
    "pb": "{n} kill-uri de foarte aproape (point blank)",
    "behind": "{n} kill-uri din spate",
    "noreload": "2 kill-uri fără să reîncarci, de {t} ori",
    "longshot": "{n} kill-uri de la distanță mare (longshot)",
    "hipfire": "{n} kill-uri fără să ochești (hipfire)",
    "miri": "{n} kill-uri cu lansatorul de grenade Miri 40mm",
    "ads": "{n} kill-uri ochind (ADS)",
    "double": "{n} double kill-uri",
    "prone": "{n} kill-uri culcat (prone)",
    "headshot": "{n} kill-uri cu headshot",
    "jumping": "{n} kill-uri în săritură",
    "moving": "{n} kill-uri în mișcare",
    "crouched": "{n} kill-uri ghemuit (crouch)",
    "quickscope": "{n} kill-uri quickscope",
    "focused": "{n} kill-uri în Focus (ținând respirația)",
    "in5": "2 kill-uri în 5 secunde, de {t} ori",
    "in10": "2 kill-uri în 10 secunde, de {t} ori",
    "akimbo": "{n} kill-uri cu Akimbo (două pistoale)",
    "ledge": "{n} kill-uri atârnat de o margine",
    "oneshot": "{n} kill-uri dintr-un foc (one shot)",
    "direct": "{n} kill-uri cu lovitură directă",
    "destroy": "Distruge {n} killstreak-uri sau vehicule",
    "heavy": "{n} kill-uri cu lovitura grea de melee (heavy melee)",
}


def r(kind, n=None, t=None, k=None):
    if kind is None:
        return None
    return T[kind].format(n=n, t=t, k=k if k is not None else (3 if kind == "nodie" else 2))


SRC = {
    "destructoid": {"name": "Destructoid", "url": "https://www.destructoid.com/all-camos-in-modern-warfare-4-weapon-camos-guide/"},
    "mypanda": {"name": "MyPandaPlay", "url": "https://mypandaplay.com/tools/mw4-camos/"},
    "codmunity": {"name": "CODMunity", "url": "https://codmunity.gg/camo-tracker/mw4"},
    "mw4camo": {"name": "mw4camo.com", "url": "https://mw4camo.com/camos/"},
}

# (camo, nivel, MP, DMZ, Warzone sau None, check sau None)
W = [
 ("Han 86", "Assault Rifle", ["destructoid", "mypanda", "mw4camo"], [
   ("Smoke", 25, r("mounted", 20), r("mounted", 75), r("mounted", 10), None),
   ("Stormwave", 46, r("silenced", 50), r("silenced", 125), r("silenced", 25), None),
   ("Red", 72, r("nodie", t=15), r("nodmg", k=3, t=50), r("nodie", t=8), None)]),
 ("M4", "Assault Rifle", ["destructoid", "mypanda", "mw4camo"], [
   ("Myriad", 26, r("pb", 20), r("pb", 75), r("pb", 10), None),
   ("Night Ops", 51, r("mounted", 20), r("mounted", 75), r("mounted", 10), None),
   ("Green", 72, r("behind", 25), r("behind", 100), r("behind", 15), None)]),
 ("Hyeon Burst", "Assault Rifle", ["destructoid", "mypanda", "mw4camo"], [
   ("Ponderosa", 23, r("noreload", t=10), r("noreload", t=30), r("noreload", t=5), None),
   ("Red Rain", 46, r("longshot", 20), r("longshot", 75), r("longshot", 10), None),
   ("Kitty Kaos", 68, r("silenced", 100), r("silenced", 250), None,
    "Sursele nu se pun de acord: Destructoid și IGN zic kill-uri cu amortizor, MyPandaPlay zice kill-uri pe full-auto. Uită-te în joc la textul provocării.")]),
 ("Patriot XMR", "Assault Rifle", ["destructoid", "mypanda", "mw4camo"], [
   ("Dune Sea", 24, r("hipfire", 20), r("hipfire", 75), r("hipfire", 10), None),
   ("Scorch", 49, r("silenced", 50), r("silenced", 125), r("silenced", 25), None),
   ("Disperse", 72, r("longshot", 30), r("longshot", 100), r("longshot", 15), None)]),
 ("Kastov 762", "Assault Rifle", ["destructoid", "mypanda", "mw4camo"], [
   ("Samnim", 24, r("nodie", t=10), r("nodmg", k=5, t=25), r("nodie", t=5), None),
   ("Raster Aux", 48, r("longshot", 20), r("longshot", 75), r("longshot", 10), None),
   ("Yellow", 71, r("hipfire", 30), r("hipfire", 100), r("hipfire", 15), None)]),
 ("Oden", "Assault Rifle", ["destructoid", "mypanda", "mw4camo"], [
   ("Dark Moss", 25, r("miri", 25), r("miri", 75), r("miri", 15), None),
   ("Shale", 44, r("noreload", t=10), r("noreload", t=30), r("noreload", t=5), None),
   ("Hot Rod", 65, r("ads", 100), r("ads", 250), r("ads", 45), None)]),
 ("Axion", "Assault Rifle", ["destructoid", "mypanda", "mw4camo"], [
   ("Splinter Rock", 23, r("longshot", 20), r("longshot", 75), r("longshot", 10), None),
   ("Sunset Tropic", 45, r("miri", 25), r("miri", 75), r("miri", 10), None),
   ("Cyan", 69, r("noreload", t=25), r("noreload", t=50), r("noreload", t=15),
    "MyPandaPlay zice „de 10 ori” la MP, Destructoid și mw4camo zic „de 25 de ori”. Am pus varianta cu 2 surse.")]),
 ("Cronen Squall", "Assault Rifle", ["destructoid", "mypanda", "mw4camo"], [
   ("Oni", 24, r("pb", 20), r("pb", 75), r("pb", 10), None),
   ("Urban Smoke", 45, r("mounted", 20), r("mounted", 20), r("mounted", 10), None),
   ("Optical Reverb", 67, r("nodie", t=15), r("ads", 50), r("nodie", t=10),
    "La DMZ, cerința nu e confirmată de a doua sursă.")]),
 ("ISO Nightshade", "SMG", ["codmunity", "destructoid", "mypanda"], [
   ("Asphalt", 22, r("ads", 50), r("ads", 125), r("ads", 25), None),
   ("Black Topo", 44, r("double", 10), r("double", 30), r("in10", t=5), None),
   ("Brown", 64, r("nodie", t=15), r("nodmg", k=3, t=50), r("longshot", 10),
    "În Warzone provocarea e alta decât în MP (longshot, nu „fără să mori”), după CODMunity. MyPandaPlay o dă ca longshot și la MP.")]),
 ("VEL 46", "SMG", ["destructoid", "mypanda"], [
   ("Jungle Shadow", 20, r("ads", 50), r("ads", 125), None,
    "Destructoid zice 50 de kill-uri ochind, MyPandaPlay zice 20 de kill-uri culcat. Uită-te în joc."),
   ("Ghast", 40, r("prone", 20), r("prone", 100), None, None),
   ("Gunmetal", 60, r("headshot", 20), r("headshot", 75), None, None)]),
 ("WZ.55 Striga", "SMG", ["destructoid", "mypanda"], [
   ("Stellation", 20, r("silenced", 50), r("silenced", 125), None, None),
   ("Rattlesnake", 41, r("jumping", 20), r("jumping", 50), None, None),
   ("Dark Tan", 60, r("pb", 40), r("pb", 100), None, None)]),
 ("PPSh-41", "SMG", ["destructoid", "mypanda"], [
   ("Blackwell", 20, r("double", 10), r("double", 30), None, None),
   ("Iron", 41, r("longshot", 20), r("longshot", 75), None, None),
   ("Currents", 62, r("ads", 100), r("ads", 250), None, None)]),
 ("X-58 Nyx", "SMG", ["destructoid", "mypanda"], [
   ("Sniper Veil", 17, r("moving", 20), r("moving", 75), None, None),
   ("Carbonated", 35, r("longshot", 20), r("longshot", 75), None, None),
   ("Lime", 53, r("headshot", 40), r("headshot", 100), None, None)]),
 ("Rezi 12", "Shotgun", ["codmunity", "destructoid", "mypanda"], [
   ("Struck Oil", 22, r("pb", 20), r("pb", 75), r("pb", 10), None),
   ("Brushstroke", 42, r("longshot", 10), r("longshot", 50), r("longshot", 5), None),
   ("White Pine", 60, r("jumping", 40), r("jumping", 100), r("jumping", 20), None)]),
 ("Warlord", "Shotgun", ["destructoid", "mypanda"], [
   ("Redshift", 21, r("moving", 20), r("moving", 75), None, None),
   ("Corrupted Clay", 41, r("double", 10), r("double", 30), None, None),
   ("Magma Ire", 60, r("prone", 50), r("prone", 125), None, None)]),
 ("FiNN LMG", "LMG", ["codmunity", "destructoid", "mypanda"], [
   ("Desert Tactics", 18, r("pb", 20), r("pb", 75), r("pb", 10), None),
   ("Green Tiger", 39, r("noreload", t=10), r("noreload", t=30), r("noreload", t=5), None),
   ("Thunderhead", 60, r("longshot", 30), r("longshot", 100), r("longshot", 15), None)]),
 ("Type 73", "LMG", ["destructoid", "mypanda"], [
   ("Ash Pine", 23, r("mounted", 20), r("mounted", 75), None, None),
   ("Outcrop", 45, r("double", 10), r("double", 30), None, None),
   ("Foxtrail", 65, r("headshot", 40), r("headshot", 100), None, None)]),
 ("APOC-338", "LMG", ["destructoid", "mypanda"], [
   ("Phantom Flux", 15, r("hipfire", 20), r("hipfire", 75), None, None),
   ("Mineral", 36, r("longshot", 20), r("longshot", 75), None, None),
   ("Tiger Swipe", 56, r("prone", 100), r("prone", 250), None, None)]),
 ("MAR-9", "Marksman Rifle", ["codmunity", "destructoid", "mypanda"], [
   ("Mangrove", 26, r("mounted", 20), r("mounted", 75), r("mounted", 10), None),
   ("Fungal Grid", 49, r("crouched", 25), r("crouched", 75), r("crouched", 15), None),
   ("White", 73, r("longshot", 30), r("longshot", 100), r("longshot", 15), None)]),
 ("Oris 8.6", "Marksman Rifle", ["destructoid", "mypanda"], [
   ("Hibiscus", 27, r("quickscope", 10), r("quickscope", 50), None, None),
   ("Fire Topo", 49, r("double", 20), r("double", 50), None, None),
   ("Deep Space", 70, r("nodie", t=15), r("nodmg", k=3, t=50), None, None)]),
 ("Mosin-Nagant", "Marksman Rifle", ["destructoid", "mypanda"], [
   ("Ice Sheer", 25, r("headshot", 25), r("headshot", 75), None, None),
   ("Fractal Snow", None, r("noreload", t=10), r("nodmg", k=2, t=30), None,
    "Nivelul la care se deschide nu e publicat; o singură sursă pentru cerință."),
   ("Sticker Shock", None, r("focused", 100), r("focused", 250), None,
    "Nivelul la care se deschide nu e publicat; o singură sursă pentru cerință.")]),
 ("KG-7 Vulcan", "Sniper", ["codmunity", "destructoid", "mypanda"], [
   ("Treeline", 22, r("hipfire", 10), r("hipfire", 25), r("hipfire", 5), None),
   ("Spidersilk", 47, r("headshot", 20), r("headshot", 75), r("headshot", 10), None),
   ("Tension", 75, r("nodmg", k=2, t=20), r("nodmg", k=2, t=30), r("nodmg", k=2, t=10), None)]),
 ("Astaroth .57", "Sniper", ["destructoid", "mypanda"], [
   ("Dry Brush", 20, r("nodie", t=10), r("nodmg", k=3, t=25), None, None),
   ("Backcountry", 37, r("mounted", 20), r("mounted", 75), None, None),
   ("Dread Plague", 54, r("in5", t=20), r("in5", t=50), None, None)]),
 ("Signal 50", "Sniper", ["destructoid", "mypanda"], [
   ("Anaconda", 28, r("in5", t=10), r("in5", t=25), None, None),
   ("Ripplewave", 52, r("quickscope", 20), r("quickscope", 30), None, None),
   ("Sunburn", 74, r("longshot", 40), r("oneshot", 100), None, None)]),
 ("SANG 9mm", "Pistol", ["codmunity", "destructoid", "mypanda"], [
   ("Autumn", 13, r("ads", 25), r("ads", 75), r("ads", 15), None),
   ("Snakeskin", 25, r("nodie", t=5), r("nodmg", k=3, t=15), r("nodie", t=3), None),
   ("Space Time", 38, r("akimbo", 50), r("akimbo", 125), r("akimbo", 25), None)]),
 ("Krait P68", "Pistol", ["destructoid", "mypanda"], [
   ("Off Grid", 13, r("ledge", 15), r("ledge", 50), None, None),
   ("Urban Flamingo", 25, r("pb", 15), r("pb", 50), None, None),
   ("Smokescreen", 38, r("silenced", 50), r("silenced", 125), None,
    "Destructoid zice 50, MyPandaPlay zice 30. Uită-te în joc.")]),
 (".50 GS", "Pistol", ["destructoid", "mypanda"], [
   ("Frosted", 18, r("headshot", 20), r("headshot", 75), None,
    "Destructoid zice 20, MyPandaPlay zice 25. Uită-te în joc."),
   ("Splatter Ops", 34, r("double", 7), r("double", 20), None, None),
   ("Red Tiger", 50, r("pb", 30), r("pb", 75), None, None)]),
 ("Mojave .357", "Pistol", ["destructoid", "mypanda"], [
   ("Miami", 16, r("oneshot", 15), r("oneshot", 50), None, None),
   ("Wallpaper", 30, r("noreload", t=10), r("noreload", t=20), None, None),
   ("Garland", 44, r("pb", 30), r("pb", 75), None, None)]),
 ("PILA", "Launcher", ["destructoid", "mypanda"], [
   ("Frontier", 16, r("direct", 10), r("direct", 25), None, None),
   ("Sandwash", 31, r("double", 5), r("double", 100), None, None),
   ("Digital Fall", 46, r("destroy", 30), r("destroy", 50), None, None)]),
 ("RPG-8", "Launcher", ["destructoid", "mypanda"], [
   ("Digi Bark", 16, r("prone", 10), r("prone", 25), None,
    "Destructoid zice kill-uri culcat, MyPandaPlay zice kill-uri cu lovitură directă. Uită-te în joc."),
   ("Stone Bits", 31, r("longshot", 10), r("longshot", 25), None, None),
   ("Bubblegum Ops", 46, r("destroy", 30), r("destroy", 50), None, None)]),
 ("JOKR", "Launcher", ["destructoid", "mypanda"], [
   ("Thicket", 16, r("double", 5), r("double", 15), None, None),
   ("Tectonic", 31, r("longshot", 10), r("longshot", 25), None, None),
   ("Blue Tiger", 46, r("destroy", 30), r("destroy", 50), None, None)]),
 ("PM-40 Anvil", "Launcher", ["destructoid", "mypanda"], [
   ("Night Snow", 16, r("direct", 25), r("direct", 25), None, None),
   ("Recursive", 31, r("noreload", t=5), r("noreload", t=20), None, None),
   ("Urban Standard", 46, r("moving", 40), r("moving", 100), None, None)]),
 ("FSS Carbon Edge 1095", "Melee", ["destructoid", "mypanda"], [
   ("Raster Lite", 16, r("jumping", 25), r("jumping", 100), None, None),
   ("Stockpile", 31, r("heavy", 25), r("heavy", 75), None, None),
   ("Deathbed", 46, r("in5", t=25), r("in5", t=50), None, None)]),
]

out = {
    "updated": "2026-12-14",
    "sources": SRC,
    "missing": "Cronen Osprey și CSG-35 (armele din Battle Pass-ul Season 1) au tot câte 3 camouri Shared, dar cerințele lor nu sunt încă publicate complet (de la CSG-35 se știe doar numele Polyhedron). Le vezi în joc, în Gunsmith → Appearance.",
    "weapons": [],
}
for name, cls, src, camos in W:
    assert len(camos) == 3, name
    out["weapons"].append({
        "name": name, "class": cls, "sources": src,
        "camos": [{"name": c, "level": lv, "mp": mp, "dmz": dmz, "wz": wz, **({"check": ck} if ck else {})}
                  for c, lv, mp, dmz, wz, ck in camos],
    })
(ROOT / "data/camos.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
n = sum(len(w["camos"]) for w in out["weapons"])
print(len(out["weapons"]), "arme,", n, "camouri,", sum(1 for w in out["weapons"] for c in w["camos"] if c["wz"]), "cu cerință Warzone,",
      sum(1 for w in out["weapons"] for c in w["camos"] if "check" in c), "de verificat")
