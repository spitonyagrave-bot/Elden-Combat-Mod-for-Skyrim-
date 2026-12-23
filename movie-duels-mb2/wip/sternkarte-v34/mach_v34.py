# Sternkarte v34 = v29 mit neuen Daten: neue Galaxie-Ansicht "sternkarte" (Joels Vorlage 17.12.) + alte Seiten 1-13 als Listen ("sternkarte1"..13).
# Aufruf: python3 mach_v34.py ../sternkarte-v29/sternkarte.menu neu.menu tabelle.inc
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from daten import P, M, AERA
src, dst, inc = sys.argv[1], sys.argv[2], sys.argv[3]
alt = open(src, encoding="latin-1").read()
alt = alt[alt.index("menuDef", alt.index("menuDef") + 10):] # the old list pages of the v29/v30 menu

# ---- era rule of every map from the old pages (showCvar/hideCvar on ow_aera)
aera = {}
for it in re.findall(r"itemDef\s*\{(.*?)\n  \}", alt, re.S):
    m = re.search(r'(?:maptransition|ow_reise) ([^"]+)"', it)
    if not m:
        continue
    k = m.group(1).strip()
    e = {"1", "2", "3"}
    if 'cvarTest "ow_aera"' in it:
        s = re.search(r'showCvar \{([^}]*)\}', it); h = re.search(r'hideCvar \{([^}]*)\}', it)
        if s:
            e = set(re.findall(r'"(\d)"', s.group(1)))
        if h:
            e = e - set(re.findall(r'"(\d)"', h.group(1)))
    aera[k] = e
aera.update(AERA)

# ---- old pages (already turned into sternkarte1..13 by v29)
# ---- helpers
items = []
def item(name, rect, **kw):
    lines = [f"    name {name}"]
    if kw.get("group"): lines.append(f"    group {kw['group']}")
    if kw.get("button"): lines.append("    type ITEM_TYPE_BUTTON")
    if kw.get("text") is not None: lines.append(f'    text "{kw["text"]}"')
    if kw.get("cvar"): lines.append(f'    cvar "{kw["cvar"]}"')
    lines.append("    rect %d %d %d %d" % rect)
    if kw.get("shader"):
        lines += ["    style WINDOW_STYLE_SHADER", f'    background "{kw["shader"]}"']
    if kw.get("fill"):
        lines += ["    style WINDOW_STYLE_FILLED", "    backcolor %s" % kw["fill"]]
    if kw.get("border"):
        lines += ["    border 1", "    bordersize 1", "    bordercolor %s" % kw["border"]]
    if kw.get("text") is not None or kw.get("cvar"):
        lines += [f"    textalign {kw.get('align', 'ITEM_ALIGN_LEFT')}", f"    textalignx {kw.get('ax', 0)}", "    textaligny 0",
                  "    font 2", f"    textscale {kw.get('scale', 0.4)}"]
    lines.append("    forecolor %s" % kw.get("color", "1 1 1 1"))
    if kw.get("test"):
        lines.append(f'    cvarTest "{kw["test"][0]}"')
        lines.append("    showCvar { %s }" % " ; ".join(f'"{v}"' for v in kw["test"][1]))
    lines.append("    visible 1")
    if kw.get("enter"): lines.append("    mouseEnter { %s }" % kw["enter"])
    if kw.get("exit"): lines.append("    mouseExit { %s }" % kw["exit"])
    if kw.get("action"): lines.append("    action { %s }" % kw["action"])
    if not kw.get("button"): lines.append("    decoration")
    items.append("  itemDef\n  {\n" + "\n".join(lines) + "\n  }\n")

GOLD = "0.95 0.75 0.25 1"; CYAN = "0.55 0.85 1 1"; GRAU = "0.6 0.7 0.8 1"; WEISS = "1 1 1 1"
def btn(name, rect, text, action, scale=0.36, color=CYAN, test=None, align="ITEM_ALIGN_LEFT", ax=3, fill=None, border=None, cvar=None):
    item(name, rect, text=text, cvar=cvar, button=True, action=action, scale=scale, color=color, test=test, align=align, ax=ax, fill=fill,
         border=border, enter=f"setitemcolor {name} forecolor 1 0.85 0.4 1", exit=f"setitemcolor {name} forecolor {color}")

ERAS = ["1", "2", "3"]
def sel(key, eras=ERAS):
    return ("ow_sk_wahl", [key + e for e in sorted(eras)])

# ---- background and top bar
item("hg", (0, 0, 640, 480), shader="gfx/ow/sk/galaxis")
item("kopf", (0, 0, 640, 34), fill="0.01 0.03 0.07 0.85", border="0.3 0.6 0.9 0.8")
item("kopf_titel", (10, 5, 330, 16), text="GALAKTISCHE NAVIGATION - HOLONETZ", scale=0.55, color=CYAN)
item("kopf_unter", (10, 21, 330, 10), text="Planet anklicken: rechts Herrschaft, Geruechte, Landeplaetze und Missionen", scale=0.28, color=GRAU)
for e, t in [("1", "AERA: KLONKRIEGE"), ("2", "AERA: IMPERIUM"), ("3", "AERA: NACH ORDER 66")]:
    item("aera" + e, (346, 6, 140, 12), text=t, scale=0.36, color=GOLD, test=("ow_aera", [e]))
item("fahndung", (346, 20, 140, 10), cvar="ow_sk_fahndung", scale=0.3, color="1 0.5 0.4 1")
item("cr_t", (500, 6, 60, 12), text="CREDITS", scale=0.32, color=GRAU)
item("cr_v", (500, 19, 120, 12), cvar="ow_credits", scale=0.38, color=GOLD)
btn("zu", (604, 6, 30, 22), "X", "uiScript closeingame", scale=0.5, color="1 0.6 0.5 1", align="ITEM_ALIGN_CENTER", ax=15)

# ---- hooks (point 4)
item("hk_box", (6, 38, 300, 61), fill="0.01 0.04 0.09 0.8", border="0.95 0.75 0.25 0.7")
item("hk_titel", (12, 40, 280, 10), text="NAECHSTE SCHRITTE  (anklicken = starten,  Raute auf der Karte = dort)", scale=0.27, color=GOLD)
item("hk_leer", (12, 54, 280, 10), text="Gerade keine offenen Hinweise. Waehle einen Planeten.", scale=0.3, color=GRAU, test=("ow_sk_hn", ["0"]))
for i in (1, 2, 3):
    btn(f"hk{i}", (10, 39 + i * 12, 294, 11), None, f'uiScript closeingame ; exec "ow_haken {i}"', scale=0.3,
        color="1 0.9 0.6 1", test=("ow_sk_hn", [str(n) for n in range(i, 4)]), cvar=f"ow_sk_h{i}")

# ---- planets (point 1)
for p in P:
    k, x, y = p["key"], p["x"], p["y"]
    da = p.get("da") # v33: a place that is only there with its own pk3: the game sets this cvar to today's era digit or "0"
    nur = (da, ["2", "3"]) if da else None
    item(f"pr_{k}", (x - 17, y - 17, 34, 34), shader="gfx/ow/sk/ring", test=sel(k))
    item(f"pb_{k}", (x - 12, y - 12, 24, 24), shader=f"gfx/ow/sk/p_{k}", test=nur)
    lw = len(p["name"]) * 5 + 8
    item(f"plh_{k}", (x - lw // 2, y + 12, lw, 10), fill="0 0.02 0.05 0.6", test=nur)
    item(f"pl_{k}", (x - 60, y + 12, 120, 10), text=p["name"], scale=0.27, color="0.85 0.93 1 1", align="ITEM_ALIGN_CENTER", ax=60, test=nur)
    item(f"pm_{k}", (x + 7, y - 20, 12, 12), shader="gfx/ow/sk/haken", test=(f"ow_sk_m_{k}", ["1"]))
    item(f"pd_{k}", (x - 19, y - 22, 11, 11), shader="gfx/ow/sk/hier", test=(f"ow_sk_d_{k}", ["1"]))
    # v34: a legend seen there, a bounty of yours there; switch "Unterwelt": who rules the streets
    item(f"pg_{k}", (x + 13, y - 9, 12, 12), shader="gfx/ow/sk/legende", test=(f"ow_sk_l_{k}", ["1"]))
    item(f"pz_{k}", (x - 25, y - 9, 12, 12), shader="gfx/ow/sk/ziel", test=(f"ow_sk_z_{k}", ["1"]))
    for ui, u in enumerate(p["uw"]):
        item(f"puh{ui}_{k}", (x - 46, y + 22 + ui * 9, 92, 9), fill="0 0.02 0.05 0.75", test=("ow_sk_uw", ["1"]))
        item(f"pu{ui}_{k}", (x - 60, y + 22 + ui * 9, 120, 9), cvar=f"ow_ku_{u}", scale=0.25, color=WEISS, align="ITEM_ALIGN_CENTER", ax=60, test=("ow_sk_uw", ["1"]))
    for e in ERAS:
        item(f"pk{e}_{k}", (x - 16, y - 16, 32, 40), button=True, test=(da or "ow_aera", [e]),
             action=f"setcvar ow_sk_wahl {k}{e}",
             enter=f"setitemcolor pl_{k} forecolor 1 0.85 0.4 1", exit=f"setitemcolor pl_{k} forecolor 0.85 0.93 1 1")

# ---- planet window (point 2 + travel = point 5)
PX, PY, PW, PH = 446, 38, 188, 400
item("pf", (PX, PY, PW, PH), fill="0.02 0.06 0.12 0.9", border="0.4 0.75 1 0.9")
mis_by_map = {}
for w, karte, titel, kamp in M:
    mis_by_map.setdefault(karte, []).append((w, titel, kamp))
for p in P:
    k = p["key"]
    item(f"fb_{k}", (PX + 8, PY + 8, 48, 48), shader=f"gfx/ow/sk/p_{k}", test=sel(k))
    item(f"fn_{k}", (PX + 62, PY + 10, 120, 16), text=p["name"], scale=0.45 if len(p["name"]) < 12 else 0.34, color=WEISS, test=sel(k))
    item(f"fr_{k}", (PX + 62, PY + 28, 120, 10), text=p["reg"].upper(), scale=0.28, color=GRAU, test=sel(k))
    y = PY + 62
    item(f"fh_{k}", (PX + 8, y, 60, 10), text="HERRSCHAFT", scale=0.27, color=GOLD, test=sel(k)); y += 10
    item(f"fhk_{k}", (PX + 8, y, 176, 10), text=p["herr"][0], scale=0.3, color=WEISS, test=sel(k, ["1"]))
    item(f"fhi_{k}", (PX + 8, y, 176, 10), text=p["herr"][1], scale=0.3, color=WEISS, test=sel(k, ["2", "3"])); y += 11
    for u in p["uw"]:
        item(f"fu_{k}_{u}", (PX + 8, y, 176, 10), cvar=f"ow_k_{u}", scale=0.28, color="0.95 0.65 0.35 1", test=sel(k)); y += 10
    item(f"fg_{k}", (PX + 8, y + 2, 60, 10), text="HEUTE HIER", scale=0.27, color=GOLD, test=sel(k)); y += 12
    for e, txt in (("1", p["ger"][0]), ("23", p["ger"][1])):
        # two short lines (menu text does not wrap)
        zeilen = [""]
        for wd in txt.split():
            if len(zeilen[-1]) + len(wd) + 1 > 30: zeilen.append(wd)
            else: zeilen[-1] += (" " if zeilen[-1] else "") + wd
        assert len(zeilen) <= 3, txt
        for zi, z in enumerate(zeilen):
            item(f"fg{e}{zi}_{k}", (PX + 8, y + zi * 9, 176, 10), text=z, scale=0.28, color="0.85 0.93 1 1", test=sel(k, list(e)))
    y += 28
    item(f"fl_{k}", (PX + 8, y, 176, 10), cvar=f"ow_sk_lv_{k}", scale=0.28, color="0.5 1 0.6 1", test=sel(k)); y += 9
    item(f"fl2_{k}", (PX + 8, y, 176, 10), cvar=f"ow_sk_lw_{k}", scale=0.28, color="0.5 1 0.6 1", test=sel(k)); y += 10
    item(f"ff_{k}", (PX + 8, y, 176, 10), cvar="ow_sk_fahndung", scale=0.28, color="1 0.5 0.4 1", test=sel(k)); y += 13
    # landing sites, per era like the old pages
    rows = [(t, m) for t, m in p["karten"]]
    mis = [x for t, m in p["karten"] for x in mis_by_map.get(m, [])]
    n_rows = len(rows) + (len(mis) + 1 if mis else 0) + 1
    rh = min(12, (PY + PH - 6 - y) // n_rows)
    sc = 0.3 if rh >= 11 else 0.27
    item(f"fk_{k}", (PX + 8, y, 176, 10), text="LANDEPLAETZE  (Klick = Sprung)", scale=0.27, color=GOLD, test=sel(k)); y += rh
    for i, (t, m) in enumerate(rows):
        eras = aera.get(m, set(ERAS))
        btn(f"fz{i}_{k}", (PX + 6, y, 178, rh), "> " + t, f'uiScript closeingame ; exec "ow_reise {m}"', scale=sc, test=sel(k, eras))
        y += rh
    # v2.62b: say why nothing can be clicked in this era (Joel: "Deathstar fehlt immer noch")
    ohne = [e for e in ERAS if not any(e in aera.get(m, set(ERAS)) for t, m in rows)]
    if ohne:
        da = [n for e, n in (("1", "Klonkriege"), ("2", "Imperium"), ("3", "nach Order 66")) if e not in ohne]
        item(f"fo_{k}", (PX + 8, y - rh * len(rows), 176, 10), text="Nur in der Aera " + " oder ".join(da) + ".", scale=0.28, color="1 0.6 0.4 1", test=sel(k, ohne))
    if mis:
        item(f"fm_{k}", (PX + 8, y + 1, 176, 10), text="MISSIONEN HIER", scale=0.27, color=GOLD, test=sel(k)); y += rh
        for i, (w, titel, kamp) in enumerate(mis):
            btn(f"fmi{i}_{k}", (PX + 6, y, 178, rh), f"{titel} [{kamp}]", f'uiScript closeingame ; exec "ow_mission {w}"',
                scale=sc, color="1 0.85 0.5 1", test=sel(k))
            y += rh
    assert y <= PY + PH, (k, y)

# ---- v34: switch for the underworld and what the little pictures mean
btn("uw_an", (6, 429, 94, 12), "UNTERWELT: AUS", "setcvar ow_sk_uw 1", scale=0.28, ax=5, fill="0.10 0.04 0.02 0.85", border="0.95 0.5 0.25 0.7",
    color="0.95 0.65 0.35 1", test=("ow_sk_uw", ["0", ""]))
btn("uw_aus", (6, 429, 94, 12), "UNTERWELT: AN", "setcvar ow_sk_uw 0", scale=0.28, ax=5, fill="0.25 0.09 0.03 0.9", border="1 0.6 0.3 1",
    color="1 0.8 0.5 1", test=("ow_sk_uw", ["1"]))
for i, (b, t) in enumerate([("haken", "Vorschlag"), ("ziel", "dein Kopfgeld"), ("legende", "Legende"), ("hier", "du")]):
    item(f"lg{i}", (12 + i * 74, 88, 9, 9), shader=f"gfx/ow/sk/{b}")
    item(f"lgt{i}", (23 + i * 74, 88, 62, 9), text=t, scale=0.25, color=GRAU)

# ---- bottom bar (point 3): all old pages and tools
LEISTE = [("Kampagnen", "close sternkarte ; open sternkarte12"), ("Kartelle", "close sternkarte ; open sternkarte13"),
          ("Order 66", "close sternkarte ; open sternkarte11"), ("Holonetz", 'uiScript closeingame ; exec "ow_holo"'),
          ("Questlog", 'uiScript closeingame ; exec "ow_tagebuch"'), ("Zum Schiff", 'uiScript closeingame ; exec "ow_reise yt2000e"'),
          ("Charakter", "close sternkarte ; open sternkarte8"), ("Helden", "close sternkarte ; open sternkarte10"),
          ("Werkzeuge", "close sternkarte ; open sternkarte9"), ("Listen", "close sternkarte ; open sternkarte1"),
          ("Bericht", 'uiScript closeingame ; exec "ow_bericht"')]
item("leiste", (0, 444, 640, 36), fill="0.01 0.03 0.07 0.88", border="0.3 0.6 0.9 0.8")
bw = 640 // len(LEISTE)
for i, (t, a) in enumerate(LEISTE):
    btn(f"lt{i}", (i * bw + 2, 448, bw - 4, 26), t.upper(), a, scale=0.27, align="ITEM_ALIGN_CENTER", ax=(bw - 4) // 2,
        fill="0.03 0.08 0.15 0.9", border="0.3 0.6 0.9 0.6")

menu = f'''// Sternkarte v34 - Galaxie-Ansicht (Movie Duels SP Open World), erzeugt von mach_v34.py
menuDef
{{
  name "sternkarte"
  fullScreen 0
  rect 0 0 640 480
  visible 1
  focusColor 1 0.85 0.4 1
  onESC {{ uiScript closeingame }}
{"".join(items)}}}
'''
open(dst, "w", encoding="latin-1", newline="\n").write(menu + "\n" + alt)
print("items in galaxy menu:", len(items))

# ---- table for the DLL (g_openworld_sternkarte.inc)
mp = []
for p in P:
    for t, m in p["karten"]:
        mp.append((m, p["key"]))
with open(inc, "w", encoding="latin-1", newline="\n") as f:
    f.write("// erzeugt von wip/sternkarte-v34/mach_v34.py (daten.py): Karte -> Planet der Sternkarte\n")
    f.write("static const char* const owsk_planeten[] = { %s };\n" % ", ".join('"%s"' % p["key"] for p in P))
    f.write("static const char* const owsk_karten[][2] = {\n")
    for i in range(0, len(mp), 4):
        f.write("\t" + " ".join('{ "%s", "%s" },' % (m, k) for m, k in mp[i:i + 4]) + "\n")
    f.write("};\n")
