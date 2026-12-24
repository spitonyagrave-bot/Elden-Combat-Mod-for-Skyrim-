# Neue Sternkarte: Tabellen fuer den Spielcode und das kleine Menue, das sie oeffnet.
#   python3 mach.py CODE_GAME_ORDNER ZIEL.menu
# schreibt g_openworld_galaxis_daten.inc, ersetzt die Tabellen in g_openworld_sternkarte.inc und baut sternkarte.menu:
# neues kleines Menue "sternkarte" + die alte Galaxie als Reserve "sternkarte0" + die alten Listenseiten.
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from daten import P, M, AERA
from orte import O
code, menu = sys.argv[1], sys.argv[2]
alt = open(D + "/../sternkarte-v34/sternkarte.menu", encoding="latin-1").read()
erste = alt.index("menuDef"); zweite = alt.index("menuDef", erste + 10)
galaxie, seiten = alt[erste:zweite], alt[zweite:]
# Aera-Regel je Karte aus den alten Seiten
aera = {}
for it in re.findall(r"itemDef\s*\{(.*?)\n  \}", seiten, re.S):
    m = re.search(r'(?:maptransition|ow_reise) ([^"]+)"', it)
    if not m: continue
    e = {"1", "2", "3"}
    if 'cvarTest "ow_aera"' in it:
        s = re.search(r'showCvar \{([^}]*)\}', it); h = re.search(r'hideCvar \{([^}]*)\}', it)
        if s: e = set(re.findall(r'"(\d)"', s.group(1)))
        if h: e -= set(re.findall(r'"(\d)"', h.group(1)))
    aera[m.group(1).strip()] = e
aera.update(AERA)
# Lage: Entwurf bilder/Entwurf-Sternkarte-neu.png, auf 0..1 des freien Feldes
X0, X1, Y0, Y1 = 306, 1226, 118, 572
adj = {"garnison": (-32, -26), "mandalore": (22, 2), "malachor": (24, 0), "taris": (12, 12), "flotte": (18, 12), "byss": (-10, -8), "onderon": (-16, 6),
       "corellia": (14, 8), "rand": (14, 0), "nur": (24, -6), "utapau": (-6, 2), "schlund": (8, -16), "todesstern": (4, -14)}
def lage(p):
    x = X0 + (p["x"] - 38) / (422 - 38) * (X1 - X0); y = Y0 + (p["y"] - 112) / (436 - 112) * (Y1 - Y0); a = adj.get(p["key"], (0, 0))
    return (x + a[0] - X0) / (X1 - X0), (y + a[1] - Y0) / (Y1 - Y0)
ROUTEN = [("mygeeto","garnison"),("garnison","mandalore"),("mandalore","korriban"),("garnison","coruscant"),("garnison","narshaddaa"),("coruscant","onderon"),
          ("onderon","bespin"),("bespin","hoth"),("coruscant","corellia"),("corellia","geonosis"),("geonosis","tatooine"),("narshaddaa","tatooine"),("tatooine","scarif"),
          ("mygeeto","ossus")]
GEGEND = [("Hydianischer Weg",0.40,0.24),("Rimma-Handelsroute",0.075,0.95),("Unbekannte Regionen",0.08,0.62)]
q = lambda s: '"' + s.replace('"', '\\"') + '"'
nr = {p["key"]: i for i, p in enumerate(P)}
KAMP = {"Jedi": 0, "Sith KK": 1, "Klon": 2, "Exil": 3, "Sith": 4, "Basen": 5, "Imperium": 5}
o = ["// erzeugt von wip/sternkarte-neu/mach.py (daten.py, orte.py): Planeten, Orte und Missionen der neuen Sternkarte",
     "struct nk_planet_t { const char *key, *name, *gegend, *herr[2], *heute[2], *unterwelt[2]; float u, v; };",
     "struct nk_ort_t { short planet; const char *viertel, *name, *karte; short zeichen, aeren; const char* satz; };",
     "struct nk_mission_t { const char *wort, *titel; short ort, kampagne; };",
     "enum { NKZ_LADEN = 1, NKZ_GEFAHR = 2, NKZ_BAR = 4, NKZ_SCHIFF = 8 };",
     "const nk_planet_t nk_planet[] = {"]
for p in P:
    u, v = lage(p); uw = (p["uw"] + ["", ""])[:2]
    o.append("\t{ " + ", ".join([q(p["key"]), q(p["name"]), q(p["reg"]), "{ %s, %s }" % tuple(map(q, p["herr"])), "{ %s, %s }" % tuple(map(q, p["ger"])),
             "{ %s, %s }" % tuple(map(q, uw)), "%.4ff" % u, "%.4ff" % v]) + " },")
o += ["};", "const nk_ort_t nk_ort[] = {"]
ortnr, gross = {}, 0
for p in P:
    namen = {m: t for t, m in p["karten"]}; liste = [m for _, l in O[p["key"]] for m, _, _ in l]
    assert sorted(liste) == sorted(namen), (p["key"], set(liste) ^ set(namen))
    gross = max(gross, len(liste)); assert len(O[p["key"]]) <= 4
    for vname, l in O[p["key"]]:
        for m, z, satz in l:
            ortnr.setdefault(m, len(ortnr)); f = sum({"L": 1, "G": 2, "B": 4, "S": 8}[c] for c in z.split()); assert len(satz) < 100, satz
            e = sum(1 << (int(c) - 1) for c in aera.get(m, {"1", "2", "3"}))
            name = namen[m].replace(" (The Works)", "")
            o.append("\t{ %d, %s, %s, %s, %d, %d, %s }," % (nr[p["key"]], q(vname), q(name), q(m), f, e, q(satz)))
o += ["};", "const nk_mission_t nk_mission[] = {"]
for w, k, t, kamp in M: o.append("\t{ %s, %s, %d, %d }," % (q(w), q(t), ortnr[k], KAMP[kamp]))
o += ["};", "const short nk_route[][2] = { %s };" % ", ".join("{ %d, %d }" % (nr[a], nr[b]) for a, b in ROUTEN),
      "const struct { const char* name; float u, v; } nk_gegend[] = { %s };" % ", ".join("{ %s, %.3ff, %.3ff }" % (q(a), b, c) for a, b, c in GEGEND),
      "constexpr int NK_PLANETEN = %d, NK_ORTE = %d, NK_MISSIONEN = %d;" % (len(P), len(ortnr), len(M)), ""]
open(code + "/g_openworld_galaxis_daten.inc", "w", newline="\n").write("\n".join(o))
# Tabellen der alten Sternkarte (Marken, Nachrichten ueber Planeten)
z = ["// erzeugt von wip/sternkarte-neu/mach.py (daten.py): Karte -> Planet der Sternkarte",
     "static const char* const owsk_planeten[] = { %s };" % ", ".join('"%s"' % p["key"] for p in P), "static const char* const owsk_karten[][2] = {"]
mp = [(m, p["key"]) for p in P for _, m in p["karten"]]
z += ["\t" + " ".join('{ "%s", "%s" },' % x for x in mp[i:i + 4]) for i in range(0, len(mp), 4)] + ["};"]
f = code + "/g_openworld_sternkarte.inc"; s = open(f, encoding="latin-1", newline="").read(); crlf = "\r\n" in s; s = s.replace("\r\n", "\n")
s, n = re.subn(r"// erzeugt von wip/sternkarte-.*?\n};", lambda _: "\n".join(z), s, count=1, flags=re.S); assert n == 1
open(f, "w", encoding="latin-1", newline="").write(s.replace("\n", "\r\n") if crlf else s)
neu = '''// Sternkarte: die Karte selbst zeichnet das Spiel (ow_sternkarte, g_openworld_galaxis.inc). Dieses Menue oeffnet sie nur.
// "sternkarte0" ist die alte Galaxie-Ansicht als Reserve. Erzeugt von wip/sternkarte-neu/mach.py
menuDef
{
  name "sternkarte"
  fullScreen 0
  rect 0 0 640 480
  visible 1
  onOpen { uiScript closeingame ; exec "ow_sternkarte" }
  onESC { uiScript closeingame }
}

'''
a0 = galaxie.replace('name "sternkarte"', 'name "sternkarte0"', 1).replace("close sternkarte ;", "close sternkarte0 ;")
alt = re.sub(r'(?m)^(\s*text ")(.*)(")$', lambda m: m[1] + m[2].replace('"', "'") + m[3], a0 + seiten)  # Anfuehrungszeichen im Text brechen die Zeile ab
open(menu, "w", encoding="latin-1", newline="\n").write(neu + alt)
print(len(P), "Planeten", len(ortnr), "Orte, hoechstens", gross, "je Planet")
