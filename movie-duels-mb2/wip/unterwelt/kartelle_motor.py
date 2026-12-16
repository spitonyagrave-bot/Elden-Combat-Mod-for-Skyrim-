# v2.46 Build B Unterwelt: generator for 10 cartels x (10 ranks + boss).
# Writes quests_kartelle.txt (own quest file), szenen_kartelle.txt (appended to szenen.txt),
# dialog_kartelle.txt (appended to dialoge.txt). ASCII only (ae oe ue ss). Data: kartelle_daten.py.
# Lore rule (Joel): canon figures never die by the player's hand (Jabba, Hondo, Bane, Vizsla, Xizor, Vos, Zann,
# Karrde, Krim, Scintel): the boss kneels, then you break him or take over his business. Ranks are invented.
import sys, os

Q, S, D = [], [], []

def scene(name, lines):
    S.append(f"szene {name}")
    S.extend(lines)
    S.append("ende")
    S.append("")

def titelz(t, z):
    return f"titel ^3{t}:^7 {z}"

# station blocks of every rank role (rank 1..10). Each: list of station words; the cartel gives the texts.
ROLLEN = {
    1: ("Eintreiber", ["zeuge", "kampf"], True, 650),
    2: ("Spaeher", ["patrouille", "spur"], True, 700),
    3: ("Schmuggler", ["kontrolle", "sabotage"], True, 800),
    4: ("Buchhalter", ["terminal", "hinterhalt"], False, 0),
    5: ("Bestochener Beamter", ["zeuge", "kontrolle"], False, 0),
    6: ("Waffenmeister", ["sabotage", "kampf"], True, 1000),
    7: ("Killer", ["spur", "hinterhalt"], True, 1100),
    8: ("Leibwaechter", ["patrouille", "kampf"], True, 1200),
    9: ("Kerkermeister", ["gefangener", "halten"], True, 1250),
    10: ("Rechte Hand", ["zeuge", "hinterhalt", "kampf"], True, 1400),
}

def rang(K, n, r):
    """K: cartel dict, n: rank number, r: rank dict"""
    key = K["key"]
    w = f"{key}{n}"
    qn = f"rm_{w}"
    fig = f"k_{key}{n}"
    rolle, blocks, duell, hp = ROLLEN[n]
    karte = r["karte"]
    tname = r["name"]
    C, CT = K["kontakt"], K["kontakt_typen"]
    Q.append("# ------------------------------------------------------------------")
    Q.append(f"# {K['name']} Rang {n} ({rolle}): {tname}")
    Q.append(f"quest {qn}")
    Q.append(f"titel {K['kurz']} {n}/10: {r['titel']}")
    Q.append(f"mission {w} {karte}")
    Q.append(f"missionsaera {K['aera']}")
    Q.append(f"figur {fig} {r['typen']} {karte} wache keine ab 1 bis 4 einzig heisst {tname}")
    Q.append(f"szene 1 sz_{w}_intro {karte}")
    Q.append(f"ziel 1 rede {fig} | {r['ziel']}")
    Q.append(f"einsatz 1 {fig} {r.get('feind', K['feind'])} {K['seite']}")
    texts = r["st"]
    assert len(texts) == len(blocks), (w, len(texts), len(blocks))
    for b, t in zip(blocks, texts):
        Q.append(f"station 1 {b} | {t}")
    Q.append(f"station 1 ziel | @sz_{w}_ziel")
    if duell:
        Q.append(f"ziel 2 kampf {fig} | Besiege {tname}.")
        Q.append(f"ziel 3 rede {fig} | {tname} liegt am Boden. Entscheide, was mit ihm geschieht.")
    Q.append(f"szene 4 sz_{w}_epilog {karte}")
    Q.append(f"ziel 4 text | {C} meldet sich.")
    lohn = 250 + n * 75
    Q.append(f"ende hell | {tname} ist gefallen. Rang {n} von 10 im {K['name']}. | credits {lohn}")
    Q.append(f"ende neutral | {tname} ist entkommen. Nochmal: Sternkarte Seite 13 oder ow_kartell {key} {n}.")
    Q.append("")
    # intro: the contact by holo
    il = ["blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5", "warte 1", f"holo {CT}", "kamera holo nah"]
    il.append(f"sag holo als {C} | {r['i1']}")
    il += ["kamera spieler nah", f"sag spieler als Du | {r.get('p1', 'Wo finde ich ihn?')}"]
    il += ["kamera holo nah", f"sag holo als {C} | {r['i2']}"]
    il += ["holoweg", "kamera spieler fahrt 4", "warte 1", titelz(f"{K['kurz'].upper()} {n}/10", r["ziel"])]
    scene(f"sz_{w}_intro", il)
    # the target appears
    zl = ["blende schwarz 0.4", f"kamera {fig} totale", "blende auf 0.8", f"sag {fig} als {tname} | {r['t1']}",
          "kamera spieler nah", f"sag spieler als Du | {r.get('p2', 'Dein Boss hat einen Rang weniger.')}",
          f"kamera {fig} nah", f"sag {fig} als {tname} | {r['t2']}",
          titelz("EINSATZ", f"Besiege {tname}." if duell else f"Sprich mit {tname}.")]
    scene(f"sz_{w}_ziel", zl)
    # epilogue: the contact reacts to the choice
    el = ["blende schwarz 0.6", f"holo {CT}", "kamera holo nah", "blende auf 1"]
    for i, a in enumerate(r["wahl"]):
        el.append(f"nur wert {w}_wahl {i + 1} | sag holo als {C} | {a[2]}")
    el.append(f"sag holo als {C} | {r['e']}")
    el += ["holoweg", "kamera spieler fahrt 4", "blende schwarz 2", f"befehl quest {qn} ende hell", "blende auf 1"]
    scene(f"sz_{w}_epilog", el)
    # dialogue of the target
    D.append("# " + "=" * 60)
    D.append(f"# v2.46 {K['name']} Rang {n} {rolle}: {tname}")
    D.append(f"dialog figur {fig}")
    D.append("knoten start")
    D.append(f"text ({tname} mustert dich misstrauisch.)")
    D.append("antwort ende | (Gehen.)")
    D.append("")
    D.append("knoten ziel1")
    D.append(f"text {r['k']}")
    def wahl_cmds(i, a):
        tag = a[3] if len(a) > 3 else "gnade"
        val = 2 if tag == "spitzel" else 1
        c = f"wert {w}_wahl ={i + 1}; wert {key}_r{n} ={val}"
        if tag == "hart":
            c += f"; moral -2; stirbt {fig}"
        elif tag == "spitzel":
            c += "; moral -1; abgang"
        elif tag == "geld":
            c += f"; credits {lohn}; moral -1; abgang"
        else:
            c += "; moral 1; abgang"
        return c + f"; quest {qn} 4"
    if duell:
        duel = f"duellmit {fig} {hp} 30 3 102"
        for a in r.get("kampf", ["(Angreifen.)", "Dein Kartell schuldet mir etwas."]):
            D.append(f"antwort ende | {a} | quest {qn} 2; {duel}")
        D.append("")
        D.append("knoten ziel2")
        D.append("text (Greift an!)")
        D.append(f"antwort ende | (Kaempfen.) | {duel}")
        D.append("")
        D.append("knoten ziel3")
        D.append(f"text {r['d']}")
    for i, a in enumerate(r["wahl"]):
        D.append(f"antwort ende | {a[0]} | {wahl_cmds(i, a)}")
    D.append("")

def boss(K, b):
    key = K["key"]
    w = f"{key}boss"
    qn = f"rm_{w}"
    fig = f"k_{key}boss"
    karte = b["karte"]
    C, CT = K["kontakt"], K["kontakt_typen"]
    Q.append("# ==================================================================")
    Q.append(f"# {K['name']} FINALE: {b['name']}")
    Q.append(f"quest {qn}")
    Q.append(f"titel {K['kurz']} FINALE: {b['titel']}")
    Q.append(f"mission {w} {karte}")
    Q.append(f"missionsaera {K['aera']}")
    Q.append(f"figur {fig} {b['typen']} {karte} wache keine ab 1 bis 4 einzig heisst {b['name']}")
    # bodyguards: ranks 8, 9, 10 (a fallen rank is missing here)
    for i, (rn, gtyp, gname) in enumerate(b["wachen"]):
        Q.append(f"figur {fig}_w{i + 1} {gtyp} {karte} wache keine ab 1 bis 4 einzig ohnewert {key}_r{rn} 1 heisst {gname}")
    for extra in b.get("extra_figuren", []):
        Q.append(extra)
    Q.append(f"szene 1 sz_{w}_intro {karte}")
    Q.append(f"ziel 1 rede {fig} | {b['ziel']}")
    Q.append(f"einsatz 1 {fig} {b.get('feind', K['feind'])} {K['seite']}")
    # stations: each fallen rank removes its part of the defence (and leaves a trace instead)
    for rn, block, text, leer in b["stationen"]:
        Q.append(f"station 1 {block} ohnewert {key}_r{rn} 1 | {text}")
        Q.append(f"station 1 spur nurwert {key}_r{rn} 1 | {leer}")
    Q.append(f"station 1 ziel | @sz_{w}_ziel")
    Q.append(f"ziel 2 kampf {fig} | Besiege {b['name']}.")
    Q.append(f"ziel 3 rede {fig} | {b['name']} kniet. Entscheide ueber das {K['name']}.")
    Q.append(f"szene 4 sz_{w}_epilog {karte}")
    Q.append(f"ziel 4 text | Das {K['name']} ist gebrochen.")
    Q.append(f"ende hell | {b['ende']} | credits 3000")
    Q.append(f"ende neutral | {b['name']} ist entkommen. Nochmal: ow_kartell {key} boss.")
    Q.append("")
    il = ["blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5", "warte 1", f"holo {CT}", "kamera holo nah"]
    for t in b["intro"]:
        il.append(f"sag holo als {C} | {t}")
    # the informants a turned rank became
    for rn in (4, 5):
        il.append(f"nur wert {key}_r{rn} 2 | sag holo als {C} | {K['spitzel'][rn]}")
    il += ["kamera spieler nah", f"sag spieler als Du | {b['p1']}", "holoweg",
           f"holo {b['typen']}", "kamera holo nah"]
    il += [f"sag holo als {b['name']} | {t}" for t in b["drohung"]]
    il += ["holoweg", "kamera spieler fahrt 4", titelz(f"{K['kurz'].upper()} FINALE", b["ziel"])]
    scene(f"sz_{w}_intro", il)
    zl = ["blende schwarz 0.4", f"kamera {fig} totale", "blende auf 0.8"]
    zl += [f"sag {fig} als {b['name']} | {b['t1']}"]
    # what the fallen ranks left behind: he notices
    for rn, satz in b["fehlt"]:
        zl.append(f"nur nicht wert {key}_r{rn} 0 | sag {fig} als {b['name']} | {satz}")
    zl += ["kamera spieler nah", f"sag spieler als Du | {b['p2']}", f"kamera {fig} nah",
           f"sag {fig} als {b['name']} | {b['t2']}", titelz("FINALE", f"Besiege {b['name']}.")]
    scene(f"sz_{w}_ziel", zl)
    el = ["blende schwarz 0.6", f"kamera {fig} nah", "blende auf 1"]
    for i, a in enumerate(b["wahl"]):
        el.append(f"nur wert {w}_wahl {i + 1} | sag {fig} als {b['name']} | {a[2]}")
    el += [f"holo {CT}", "kamera holo nah", f"sag holo als {C} | {b['e']}", "holoweg",
           "kamera spieler fahrt 5", "blende schwarz 2", f"befehl quest {qn} ende hell", "blende auf 1"]
    scene(f"sz_{w}_epilog", el)
    D.append("# " + "=" * 60)
    D.append(f"# v2.46 {K['name']} FINALE: {b['name']}")
    D.append(f"dialog figur {fig}")
    D.append("knoten start")
    D.append(f"text {b.get('start', '(' + b['name'] + ' beachtet dich nicht.)')}")
    D.append("antwort ende | (Gehen.)")
    D.append("")
    D.append("knoten ziel1")
    D.append(f"text {b['k']}")
    feind = "; ".join(f"feind {fig}_w{i + 1}" for i in range(len(b["wachen"])))
    # the boss is as strong as his cartel: fewer ranks left = less to fight
    stufen = [(0, 6, b["hp"]), (6, 8, int(b["hp"] * 0.8)), (8, 10, int(b["hp"] * 0.65)), (10, 99, int(b["hp"] * 0.5))]
    for a in b["kampf"]:
        for lo, hi, hp in stufen:
            bed = (f"braucht wert {key}_rang {lo}; " if lo else "") + (f"braucht nicht wert {key}_rang {hi}; " if hi < 99 else "")
            D.append(f"antwort ende | {a} | {bed}quest {qn} 2; {feind}; duellmit {fig} {hp} 30 3 102")
    D.append("")
    D.append("knoten ziel2")
    D.append("text (Greift an!)")
    for lo, hi, hp in stufen:
        bed = (f"braucht wert {key}_rang {lo}; " if lo else "") + (f"braucht nicht wert {key}_rang {hi}; " if hi < 99 else "")
        D.append(f"antwort ende | (Kaempfen.) | {bed}{feind}; duellmit {fig} {hp} 30 3 102")
    D.append("")
    D.append("knoten ziel3")
    D.append(f"text {b['d']}")
    for i, a in enumerate(b["wahl"]):
        D.append(f"antwort ende | {a[0]} | wert {w}_wahl ={i + 1}; wert {key}_boss =1; {a[1]}; abgang; quest {qn} 4")
    D.append("")

def schreiben(out):
    os.makedirs(out, exist_ok=True)
    open(f"{out}/quests_kartelle.txt", "w").write(
        "# v2.46 Build B Unterwelt: 10 Kartelle x (10 Raenge + Boss). Erzeugt von wip/unterwelt/kartelle_motor.py.\n"
        "# Start: Sternkarte Seite 13, ow_kartell KEY [boss|N], oder ow_mission WORT.\n\n" + "\n".join(Q) + "\n")
    open(f"{out}/szenen_kartelle.txt", "w").write("\n".join(S) + "\n")
    open(f"{out}/dialog_kartelle.txt", "w").write("\n".join(D) + "\n")
    print("quests", sum(1 for l in Q if l.startswith("quest ")), "szenen", sum(1 for l in S if l.startswith("szene ")),
          "zeilen", len(S), "dialoge", sum(1 for l in D if l.startswith("dialog ")))
