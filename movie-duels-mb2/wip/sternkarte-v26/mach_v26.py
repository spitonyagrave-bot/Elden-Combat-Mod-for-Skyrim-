# Sternkarte v26 = v25 + Reiter "13 Kartelle" auf jeder Seite + neue Seite sternkarte13 (10 Kartelle).
import re, sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="latin-1").read()

KART = [("hutten", "Hutten-Kartell", "Klonkriege"), ("pykes", "Pyke-Syndikat", "Klonkriege"),
        ("watch", "Death Watch", "Klonkriege"), ("hondo", "Ohnaka-Bande", "Klonkriege"),
        ("gilde", "Kopfgeldjaeger-Gilde", "Klonkriege"), ("zyg", "Zygerrianische Sklavenhaendler", "Klonkriege"),
        ("sonne", "Schwarze Sonne", "Imperium"), ("dawn", "Crimson Dawn", "Imperium"),
        ("zann", "Zann-Konsortium", "Imperium"), ("karrde", "Karrdes Organisation", "Imperium")]

def reiter(menu):
    return f'''  itemDef
  {{
    name reiter12
    type ITEM_TYPE_BUTTON
    text "13  Kartelle"
    rect 28 272 130 20
    style WINDOW_STYLE_FILLED
    backcolor 0.04 0.05 0.08 0.9
    border 1
    bordersize 1
    bordercolor 0.3 0.24 0.1 1
    textalign ITEM_ALIGN_LEFT
    textalignx 8
    textaligny 0
    font 2
    textscale 0.45
    forecolor 0.95 0.75 0.25 1
    visible 1
    mouseEnter {{ setitemcolor reiter12 backcolor 0.25 0.18 0.05 0.95 }}
    mouseExit {{ setitemcolor reiter12 backcolor 0.04 0.05 0.08 0.9 }}
    action {{ close {menu} ; open sternkarte13 }}
  }}
'''

# split into menuDefs
teile = re.split(r'(?m)^(?=menuDef)', t)
neu = []
for teil in teile:
    m = re.search(r'name "(sternkarte\d*)"', teil)
    if not m:
        neu.append(teil); continue
    menu = m.group(1)
    # insert the new tab right after the reiter11 item
    i = teil.find("name reiter11")
    assert i > 0, menu
    ende = teil.find("\n  }\n", i) + len("\n  }\n")
    teil = teil[:ende] + reiter(menu) + teil[ende:]
    neu.append(teil)
    if menu == "sternkarte12":
        vorlage = teil

# page 13 from page 12: keep everything up to the first mission header, then own rows
kopf = vorlage[:vorlage.find("  itemDef\n  {\n    name mkopf0")]
kopf = kopf.replace('name "sternkarte12"', 'name "sternkarte13"').replace('"MISSIONEN: 5 Kampagnen"', '"KARTELLE: 10 x 10 Raenge + Boss"')
kopf = kopf.replace('"Seite 12"', '"Seite 13"').replace("close sternkarte12 ;", "close sternkarte13 ;")
kopf = kopf.replace("setitemcolor reiter12 backcolor 0.04 0.05 0.08 0.9", "setitemcolor reiter12 backcolor 0.25 0.18 0.05 0.95")
zeilen = []
for i, (key, name, aera) in enumerate(KART):
    y = 64 + i * 34
    zeilen.append(f'''  itemDef
  {{
    name k{i}_name
    text "{name}  ({aera})"
    rect 172 {y} 260 13
    textalign ITEM_ALIGN_LEFT
    textalignx 0
    font 2
    textscale 0.42
    forecolor 0.95 0.75 0.25 1
    visible 1
    decoration
  }}
  itemDef
  {{
    name k{i}_status
    cvar "ow_kst_{key}"
    rect 172 {y + 14} 262 11
    textalign ITEM_ALIGN_LEFT
    textalignx 0
    font 2
    textscale 0.36
    forecolor 1 1 1 1
    visible 1
    decoration
  }}
''')
    for j, (txt, arg, x, w) in enumerate((("Naechster Rang", "", 438, 86), ("Finale", " boss", 528, 80))):
        nm = f"k{i}_b{j}"
        zeilen.append(f'''  itemDef
  {{
    name {nm}
    type ITEM_TYPE_BUTTON
    text "{txt}"
    rect {x} {y} {w} 28
    style WINDOW_STYLE_FILLED
    backcolor 0.06 0.09 0.14 0.92
    border 1
    bordersize 1
    bordercolor 0.6 0.45 0.15 1
    textalign ITEM_ALIGN_CENTER
    textalignx {w // 2}
    textaligny 3
    font 2
    textscale 0.36
    forecolor 1 1 1 1
    visible 1
    mouseEnter {{ setitemcolor {nm} backcolor 0.45 0.32 0.08 0.95 }}
    mouseExit {{ setitemcolor {nm} backcolor 0.06 0.09 0.14 0.92 }}
    action {{ uiScript closeingame ; exec "ow_kartell {key}{arg}" }}
  }}
''')
seite13 = kopf + "".join(zeilen) + "}\n"
out = "".join(neu).rstrip() + "\n\n" + seite13
open(dst, "w", encoding="latin-1").write(out)
print("menus", out.count("\nmenuDef") + out.startswith("menuDef"), "reiter12", out.count("name reiter12"))
