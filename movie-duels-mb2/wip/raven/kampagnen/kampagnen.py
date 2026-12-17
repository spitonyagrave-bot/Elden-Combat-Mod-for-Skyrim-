# v2.44 Expertenrunde 12: 24 authored missions (5 campaigns x 5, sith1 Korriban exists).
# Writes quests_kampagnen.txt (appended to quests_raven.txt), szenen_kampagnen.txt (to szenen.txt),
# dialog_kampagnen.txt (to dialoge.txt). ASCII only (ae oe ue ss).
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/gen/out"
Q, S, D = [], [], []

def scene(name, lines):
    S.append(f"szene {name}")
    S.extend(lines)
    S.append("ende")
    S.append("")

LAUFTEXT = {"schuelere2": "schuelerin_treue", "jedi1": "kampagne_jedi", "sithk1": "kampagne_sithk", "exil1": "kampagne_exil", "klon1": "kampagne_klon", "schueler1": "schuelerin"}

def mission(w, karte, titel, ziel_kurz, ziel_typen, ziel_name, feind, seite, stationen, intro, zielszene,
            konfront, entscheidung, epilog, ende, freund="", fseite="", duell=True, hp=1500, kapitel="",
            extra_quest=None, entsch_fig="", extra_dialog=None):
    """stationen: list of (typ, text, scene_name_or_None, scene_lines_or_None)
    konfront: (text, [answer texts]) ; entscheidung: (text, [(answer text, cmds)])"""
    qn = f"rm_{w}"
    Q.append(f"# ------------------------------------------------------------------")
    Q.append(f"# {kapitel} {w}: {titel}")
    Q.append(f"quest {qn}")
    Q.append(f"titel {titel}")
    Q.append(f"mission {w} {karte}")
    era = "order66" if w.startswith("exil") else "imperium" if (w.startswith("sith") and not w.startswith("sithk")) or w.startswith("schueler") else "klonkriege"
    Q.append(f"missionsaera {era}")
    Q.append(f"figur {ziel_kurz} {ziel_typen} {karte} wache keine ab 1 bis 4 einzig heisst {ziel_name}")
    for l in (extra_quest or []):
        Q.append(l)
    Q.append(f"szene 1 sz_{w}_intro {karte}")
    Q.append(f"ziel 1 rede {ziel_kurz} | {intro[0]}")
    Q.append(f"einsatz 1 {ziel_kurz} {feind} {seite}" + (f" {freund} {fseite}" if freund else ""))
    for typ, text, sn, sl in stationen:
        text = text.rstrip(" @")
        Q.append(f"station 1 {typ} | {text}" + (f" @{sn}" if sn else ""))
        if sn:
            scene(sn, sl)
    Q.append(f"station 1 ziel | @sz_{w}_ziel")
    if duell:
        Q.append(f"ziel 2 kampf {ziel_kurz} | Besiege {ziel_name}.")
        Q.append(f"ziel 3 rede {entsch_fig or ziel_kurz} | {entscheidung[2]}")
    Q.append(f"szene 4 sz_{w}_epilog {karte}")
    Q.append(f"ziel 4 text | {epilog[0]}")
    for art, txt in ende:
        Q.append(f"ende {art} | {txt}")
    Q.append(f"ende neutral | {ziel_name} ist entkommen. Versuch es noch einmal: Konsole ow_mission {w}.")
    Q.append("")
    # scenes
    il = list(intro[1])
    if w in LAUFTEXT:  # v2.49: the first mission of a campaign opens with the yellow crawl
        il.insert(1 if il and il[0].startswith("blende schwarz") else 0, f"lauftext {LAUFTEXT[w]}")
    scene(f"sz_{w}_intro", il)
    scene(f"sz_{w}_ziel", zielszene)
    scene(f"sz_{w}_epilog", epilog[1])
    # dialog of the target figure
    duel_cmd = f"duellmit {ziel_kurz} {hp} 30 3 102"
    D.append("# " + "=" * 60)
    D.append(f"# v2.44 {kapitel} {w}: {titel}")
    D.append(f"dialog figur {ziel_kurz}")
    D.append("knoten start")
    D.append(f"text ({ziel_name} beachtet dich nicht.)")
    D.append("antwort ende | (Gehen.)")
    D.append("")
    D.append("knoten ziel1")
    D.append(f"text {konfront[0]}")
    if duell:
        for a in konfront[1]:
            D.append(f"antwort ende | {a} | quest {qn} 2; {duel_cmd}")
        D.append("")
        D.append("knoten ziel2")
        D.append("text (Greift an!)")
        D.append(f"antwort ende | (Kaempfen.) | {duel_cmd}")
        D.append("")
        if not entsch_fig:
            D.append("knoten ziel3")
            D.append(f"text {entscheidung[0]}")
    if not entsch_fig:
        for a, cmds in entscheidung[1]:
            D.append(f"antwort ende | {a} | {cmds}; quest {qn} 4")
    D.append("")
    for l in (extra_dialog or []):
        D.append(l)
    if extra_dialog:
        D.append("")

def epi(w, art, lines):
    return lines + ["blende schwarz 2", f"befehl quest rm_{w} ende {art}", "blende auf 1"]

def titelz(t, z):
    return f"titel ^3{t}:^7 {z}"

DROIDEN = "battledroid|md_sbd_am|battledroid_comm"
KLONE_R = "md_clo_212th|md_clo4_rt|md_clonemarine"
KLONE_I = "md_clo4_rt|md_clo2_jt|bb_shadowclone"
PURGE = "purge_trooper|purge_trooper_hammer"
STURM = "stormtrooper|ST_shock|ST_Officer"
OBI = "md_obi_tcw|md_obi_ep3|md_obi_ep3_robed"
YODA = "md_yoda_cw|md_yoda"
DOOKU = "md_dooku_tcw|md_dooku|md_darkjedi"
SIDIOUS = "md_sidious_ep3_robed|md_sidious_ep3_red|md_sidious"
SIDIOUS_TCW = "md_sidious_tcw|md_sidious_ep3_robed|md_sidious"
VADER = "md_vader|md_vader_anh|md_vader_ep3"
VENTRESS = "md_ventress|md_ven_bh"
SHAAK = "md_shaak_ti|shaak_ti"

# =====================================================================================
# KAMPAGNE A: JEDI, KLONKRIEGE - "Die Klinge im Schatten"
# =====================================================================================
K = "Kampagne Jedi (Klonkriege)"
mission("jedi1", "duel_geonosis_hangar", "Funken ueber Geonosis", "a_droide", "battledroid_comm|battledroid",
        "Droiden-Kommandeur OOM-7", DROIDEN, "separatisten", kapitel=K, hp=700,
        freund=KLONE_R, fseite="republik",
        intro=("Geonosis: Sabotiere den Droidenhangar und hol den gefangenen Klontrupp raus.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5", "warte 1",
            f"holo {OBI}", "kamera holo nah",
            "sag holo als Obi-Wan Kenobi | Die Fabrik auf Geonosis laeuft wieder. Und sie haben einen unserer Trupps erwischt.",
            "kamera holo schulter",
            "sag holo als Obi-Wan Kenobi | Sergeant Hatch und vier Maenner. Hol sie raus, und leg den Hangar still. In dieser Reihenfolge, wenn es geht.",
            "kamera spieler nah", "sag spieler als Du | Und wenn es nicht geht?",
            "kamera holo nah", "sag holo als Obi-Wan Kenobi | Dann vertraue ich deinem Urteil. Moege die Macht mit dir sein.",
            "holoweg", "kamera spieler fahrt 4", "warte 2",
            titelz("FUNKEN UEBER GEONOSIS", "Finde den gefangenen Klontrupp im Hangar.")]),
        stationen=[
            ("patrouille", "Eine Droidenstreife zieht durch die Halle. Bleib im Schatten.", None, None),
            ("gefangener", "Sergeant Hatch, in Fesseln. Er lebt. #md_clo_212th|md_clo4_rt", "sz_jedi1_hatch", [
                "wann sicht", "kamera fig nah",
                "sag fig als Sergeant Hatch | General! Wusste, dass ihr kommt. Die anderen sind tiefer drin, beim Hauptreaktor.",
                "kamera fig schulter", "sag spieler als Du | Kannst du kaempfen?",
                "kamera fig nah", "sag fig als Sergeant Hatch | Gebt mir einen Blaster, und ich zeig es Euch.",
                titelz("EINSATZ", "Zum Reaktor. Hatch folgt dir.")]),
            ("sabotage", "Die Steuerkonsole des Reaktors. Benutzen halten.", None, None),
            ("hinterhalt", "Magnawachen! Jemand wusste, dass du kommst.", "sz_jedi1_vent", [
                "wann start", "blende schwarz 0.3", f"holo {VENTRESS}", "kamera holo totale", "blende auf 0.6",
                "sag holo als Asajj Ventress | Kleiner Jedi. Du kommst zu spaet. Die Plaene der Republik gehoeren schon mir.",
                "kamera holo nah", "sag holo als Asajj Ventress | Lauf mir nach, und deine Klone sterben hier. Oder bleib bei ihnen. Wie ruehrend.",
                "holoweg", titelz("EINSATZ", "Ventress flieht mit den Daten. Der Droiden-Kommandeur haelt die Klone fest.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera a_droide totale", "blende auf 0.8",
                   "sag a_droide als OOM-7 | Halt! Ein Schritt weiter, und die Gefangenen werden... aeh... gefangener!",
                   "kamera spieler nah", "sag spieler als Du | Lass sie gehen.",
                   "kamera a_droide nah", "sag a_droide als OOM-7 | Rodger rodger. Nein. Feuer frei!",
                   titelz("EINSATZ", "Besiege den Droiden-Kommandeur.")],
        konfront=("Die Klone gehoeren mir! Also, der Separatistenallianz. Rodger rodger.", ["(Lichtschwert zuenden.)", "Ergib dich, Blechbuechse."]),
        entscheidung=("(Der Kommandeur liegt in Teilen. Am Ende der Halle startet Ventress' Schiff. Die Klone sind noch gefesselt, der Reaktor glueht.)", [
            ("(Ventress nach.) Hatch, ihr schafft das allein!", "wert jedi1_wahl =1; moral -1"),
            ("(Bei den Klonen bleiben.) Niemand bleibt zurueck.", "wert jedi1_wahl =2; moral 2"),
        ], "Ventress entkommt. Entscheide: ihr nach, oder bei den Klonen bleiben."),
        epilog=("Kenobi meldet sich.", epi("jedi1", "hell", [
            "blende schwarz 0.6", f"holo {OBI}", "kamera holo nah", "blende auf 1",
            "nur wert jedi1_wahl 1 | sag holo als Obi-Wan Kenobi | Du hast ihr Schiff markiert. Gute Arbeit. Aber Hatch... hat es nicht geschafft.",
            "nur wert jedi1_wahl 1 | kamera spieler nah",
            "nur wert jedi1_wahl 1 | sag spieler als Du | Er hat mir den Ruecken freigehalten. Bis zum Schluss.",
            "nur wert jedi1_wahl 2 | sag holo als Obi-Wan Kenobi | Hatch und seine Maenner sind an Bord. Ventress ist entkommen, aber das war die richtige Wahl.",
            "nur wert jedi1_wahl 2 | kamera spieler nah",
            "nur wert jedi1_wahl 2 | sag spieler als Du | Hatch sagt, er schuldet mir was.",
            "kamera holo nah",
            "sag holo als Obi-Wan Kenobi | Die Daten, die sie gestohlen hat, stammen aus Kamino. Irgendwer dort redet. Finde heraus, wer.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("hell", "Der Hangar brennt. Ventress hat Daten aus Kamino. Naechster Auftrag: Kamino (ow_mission jedi2).")])

mission("jedi2", "duel_kamino", "Leck in Tipoca", "a_dravis", "ImpOfficer|ImpCommander",
        "Leutnant Dravis", "md_clo_shadow|bb_shadowclone|md_clo2_jt", "separatisten", kapitel=K, duell=False,
        intro=("Kamino: Jemand in Tipoca City verkauft Republik-Codes. Finde ihn.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {SHAAK}", "kamera holo nah",
            "sag holo als Shaak Ti | Willkommen auf Kamino. Ich wuenschte, der Anlass waere ein besserer.",
            "sag holo als Shaak Ti | Die Codes, die Ventress auf Geonosis hatte, wurden hier abgerufen. Von einem Terminal der Verbindungsoffiziere.",
            "kamera spieler nah", "sag spieler als Du | Ein Mensch also. Kein Klon.",
            "kamera holo nah", "sag holo als Shaak Ti | Das hoffe ich. Die Kaminoaner wollen die Klone der Wache verhoeren. Mit ihren Methoden. Sei schneller.",
            "holoweg", titelz("LECK IN TIPOCA", "Sprich mit der Wache am Terminal-Raum.")]),
        stationen=[
            ("zeuge", "Ein Klon der Wache hat etwas gesehen. #md_clo_shadow|md_clo2_jt|md_clo_212th", "sz_jedi2_zeuge", [
                "wann sicht", "kamera fig nah",
                "sag fig als Klon der Wache | Der Leutnant war nachts da. Zweimal. Er sagte, Befehl von oben.",
                "kamera spieler nah", "sag spieler als Du | Welcher Leutnant?",
                "kamera fig nah", "sag fig als Klon der Wache | Dravis, Sir. Verbindungsoffizier. Er ist gerade zur Plattform.",
                titelz("EINSATZ", "Pruefe das Terminal, bevor Dravis die Spuren loescht.")]),
            ("terminal", "Das Terminal. Benutzen halten, um die Abrufe zu lesen.", None, None),
            ("hinterhalt", "Kommandos ohne Abzeichen! Jemand hat Rueckendeckung bestellt.", None, None),
            ("spur", "Ein Datenstab im Regen. Kontonummer einer Bank auf Muunilinst. @", "sz_jedi2_spur", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Du | Credits fuer Codes. Und genug, um ein neues Leben zu kaufen.",
                titelz("EINSATZ", "Dravis ist auf der Landeplattform.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera a_dravis totale", "blende auf 0.8",
                   "sag a_dravis als Leutnant Dravis | Ihr seid schnell. Zu schnell fuer einen Mann, der nur seine Schulden bezahlen wollte.",
                   "kamera a_dravis nah",
                   "sag a_dravis als Leutnant Dravis | Ich habe keine Klone verraten. Nur Zahlen. Zahlen sterben nicht.",
                   titelz("EINSATZ", "Sprich mit Dravis.")],
        konfront=("(Dravis hebt langsam die Haende.) Die Kaminoaner werden mich verschwinden lassen. Leise. Ihr wisst das. Oder bringt Ihr mich vor den Senat?", []),
        entscheidung=("", [
            ("Du kommst vor ein Gericht der Republik. Oeffentlich.", "wert jedi2_wahl =1; moral 2; abgang"),
            ("(Den Kaminoanern ueberlassen.) Sie werden aus dir herausholen, fuer wen du arbeitest.", "wert jedi2_wahl =2; moral -2; abgang"),
            ("Nenn mir deinen Kontakt. Dann sorge ich dafuer, dass du lebst.", "wert jedi2_wahl =3; moral 1; abgang"),
        ], ""),
        epilog=("Shaak Ti meldet sich.", epi("jedi2", "hell", [
            "blende schwarz 0.6", f"holo {SHAAK}", "kamera holo nah", "blende auf 1",
            "nur wert jedi2_wahl 1 | sag holo als Shaak Ti | Ein Prozess. Der Senat wird toben, aber die Klone schulden dir Vertrauen.",
            "nur wert jedi2_wahl 2 | sag holo als Shaak Ti | Die Kaminoaner haben einen Namen. Aber auch die Wache verhoert. Drei Klone sind nicht zurueckgekommen.",
            "nur wert jedi2_wahl 3 | sag holo als Shaak Ti | Dravis redet. Er nennt den Gouverneur von Theed, Arro Tal. Oder jemanden in seinem Stab.",
            "kamera spieler nah", "sag spieler als Du | Dann geht es nach Naboo.",
            "kamera holo nah", "sag holo als Shaak Ti | Sei vorsichtig. Wer im Senat Feinde jagt, findet sie meist ueberall.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("hell", "Das Leck auf Kamino ist gestopft. Die Spur fuehrt nach Naboo (ow_mission jedi3).")])

mission("jedi3", "duel_theed", "Der Gouverneur", "a_aide", "ImpOfficer|Merchant",
        "Berater Corrin Vael", DROIDEN, "separatisten", kapitel=K, duell=False,
        freund="Padme_senate|padme_ep2|Merchant", fseite="republik",
        intro=("Naboo: Schuetze Gouverneur Arro Tal und finde den Spion in seinem Stab.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {YODA}", "kamera holo nah",
            "sag holo als Meister Yoda | Nach Theed du gehst. Ein Gouverneur, Ziel von Attentaetern er ist.",
            "sag holo als Meister Yoda | Und in seiner Naehe, der Schatten wartet. Hmm. Augen offen halten, du musst.",
            "kamera spieler nah", "sag spieler als Du | Schuetze ich ihn, oder jage ich seinen Stab?",
            "kamera holo nah", "sag holo als Meister Yoda | Beides. Oder keines. Schwer zu sehen, die Zukunft ist.",
            "holoweg", titelz("DER GOUVERNEUR", "Triff den Gouverneur am Palastplatz.")]),
        stationen=[
            ("zeuge", "Gouverneur Arro Tal wartet am Brunnen. #Merchant|NP_Merchant", "sz_jedi3_tal", [
                "wann sicht", "kamera fig nah",
                "sag fig als Gouverneur Arro Tal | Ein Jedi. Gut. Mein Berater meint, ich uebertreibe. Drei Drohungen in einer Woche sind keine Uebertreibung.",
                "kamera spieler nah", "sag spieler als Du | Wer kennt Eure Wege durch die Stadt?",
                "kamera fig nah", "sag fig als Gouverneur Arro Tal | Nur Corrin. Mein Berater. Seit zwoelf Jahren.",
                titelz("EINSATZ", "Begleite den Gouverneur zum Palast.")]),
            ("eskorte", "Bring den Gouverneur sicher durch die Gassen. #Merchant|NP_Merchant", None, None),
            ("hinterhalt", "Droiden-Attentaeter! Sie kannten genau diese Route.", None, None),
            ("spur", "Ein Peilsender im Gepaeck des Gouverneurs. Nur einer hat es gepackt. @", "sz_jedi3_sender", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Du | Ein Peilsender. Separatistisch. Und genau der Mann, der sein Gepaeck traegt.",
                titelz("EINSATZ", "Stell den Berater, bevor er verschwindet.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera a_aide totale", "blende auf 0.8",
                   "sag a_aide als Corrin Vael | Ihr habt den Sender gefunden. Natuerlich.",
                   "kamera a_aide nah",
                   "sag a_aide als Corrin Vael | Sie haben meine Schwester auf Ryloth. Ein Wort von mir, und sie lebt. Ein Wort von Euch, und sie stirbt.",
                   titelz("EINSATZ", "Sprich mit Corrin Vael.")],
        konfront=("Ich habe nie jemanden getoetet. Ich habe nur Wege verraten. Was macht das aus mir, Jedi?", []),
        entscheidung=("", [
            ("Der Gouverneur soll es erfahren. Und der Senat auch.", "wert jedi3_wahl =1; moral 1; abgang"),
            ("Du arbeitest ab jetzt fuer uns. Du schickst ihnen, was ich dir gebe.", "wert jedi3_wahl =2; moral -1"),
        ], ""),
        epilog=("Yoda meldet sich.", epi("jedi3", "hell", [
            "blende schwarz 0.6", f"holo {YODA}", "kamera holo nah", "blende auf 1",
            "nur wert jedi3_wahl 1 | sag holo als Meister Yoda | Die Wahrheit, du gewaehlt hast. Der Gouverneur sein Amt verliert. Ein Preis das ist.",
            "nur wert jedi3_wahl 2 | sag holo als Meister Yoda | Ein Spion fuer uns nun. Gefaehrlich das Spiel ist. Doch einen Code er dir gab. Fuer ein Schiff der Handelsfoederation.",
            "sag holo als Meister Yoda | Der Schatten auf Mandalore sich versteckt. Ein Relais, bei der Todeswache.",
            "kamera spieler nah", "sag spieler als Du | Mandalore ist neutral, Meister.",
            "kamera holo nah", "sag holo als Meister Yoda | Neutral. Hmm. Das sagen sie alle.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("hell", "Der Spion von Naboo ist enttarnt. Die Spur fuehrt nach Mandalore (ow_mission jedi4).")])

mission("jedi4", "duel_mandalore_night", "Die Nacht von Sundari", "a_dw", "md_mando_dw",
        "Death-Watch-Leutnant Kast", "md_mando_dw", "todeswache", kapitel=K, hp=900,
        intro=("Mandalore: Finde das Separatisten-Relais der Todeswache in Sundari.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {OBI}", "kamera holo nah",
            "sag holo als Obi-Wan Kenobi | Sundari bei Nacht. Die Herzogin weiss nicht, dass du da bist. Und so soll es bleiben.",
            "sag holo als Obi-Wan Kenobi | Die Todeswache funkt fuer Dooku. Finde das Relais. Aber vergiss nicht: Jeder Schuss von dir ist Propaganda fuer Vizsla.",
            "holoweg", titelz("DIE NACHT VON SUNDARI", "Folge den Funksignalen durch die Stadt.")]),
        stationen=[
            ("kontrolle", "Ein Posten der Todeswache, als Garde getarnt.", "sz_jedi4_garde", [
                "wann sicht", "kamera fig nah",
                "sag fig als Posten | Ausgangssperre. Die Herzogin wuenscht keine Fremden. Und wir auch nicht.",
                "kamera spieler nah", "sag spieler als Du | Huebsche Garde-Ruestung. Die Farbe am Helm ist nur nicht ganz trocken.",
                titelz("EINSATZ", "Rede dich durch oder nimm einen anderen Weg.")]),
            ("spur", "Ein ausgebrannter Speeder. Todeswache-Farbe am Rumpf.", None, None),
            ("kampf", "Drei Krieger der Todeswache bewachen eine Tuer.", None, None),
            ("terminal", "Das Relais. Benutzen halten, um die Frequenzen zu lesen. @", "sz_jedi4_relais", [
                "wann fertig", "kamera spieler nah",
                "sag spieler als Du | Ein direkter Kanal zu einem Schiff der Handelsfoederation. Und eine Liste. Namen im Senat.",
                titelz("EINSATZ", "Der Leutnant der Todeswache ist noch hier.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera a_dw totale", "blende auf 0.8",
                   "sag a_dw als Kast | Ein Jedi auf Mandalore. Vizsla wird sich freuen. Jetzt hat er seinen Beweis.",
                   titelz("EINSATZ", "Stell Kast.")],
        konfront=("Komm schon, Jedi. Zeig Mandalore, wie friedlich die Republik ist.", ["(Lichtschwert zuenden.)", "Du gehst nirgendwohin."]),
        entscheidung=("(Kast liegt am Boden, der Helm zerkratzt.) Na los. Bring mich zur Herzogin. Oder lass mich verschwinden. Beides spielt Vizsla in die Haende.", [
            ("(Der Garde uebergeben.) Die Herzogin soll sehen, wer ihr Volk verraet.", "wert jedi4_wahl =1; moral 1; abgang"),
            ("(Ihn gehen lassen und alles loeschen.) Niemand war heute Nacht hier.", "wert jedi4_wahl =2; abgang"),
        ], "Kast ist besiegt. Entscheide ueber ihn."),
        epilog=("Kenobi meldet sich.", epi("jedi4", "hell", [
            "blende schwarz 0.6", f"holo {OBI}", "kamera holo nah", "blende auf 1",
            "nur wert jedi4_wahl 1 | sag holo als Obi-Wan Kenobi | Satine hat Kast oeffentlich angeklagt. Mutig. Vizsla wird schaeumen.",
            "nur wert jedi4_wahl 2 | sag holo als Obi-Wan Kenobi | Kein Wort ueber dich in Sundari. Gut. Aber Kast wird Vizsla erzaehlen, was er gesehen hat.",
            "sag holo als Obi-Wan Kenobi | Das Relais funkt zu einem Schiff ueber Geonosis. Ventress ist an Bord. Mit der ganzen Liste.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("hell", "Das Relais schweigt. Ventress wartet auf ihrem Schiff (ow_mission jedi5).")])

mission("jedi5", "duel_tradefed", "Das Herz des Schattens", "a_vent", VENTRESS,
        "Asajj Ventress", DROIDEN + "|md_magnaguard_tcw", "separatisten", kapitel=K, hp=2200,
        intro=("Entere das Schiff der Handelsfoederation und hol dir die Liste von Ventress.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "nur wert jedi1_wahl 2 | kamera spieler nah",
            "nur wert jedi1_wahl 2 | sag spieler als Sergeant Hatch | Hatch hier, General. Wie versprochen. Wir halten Euch den Hangar frei.",
            "nur wert jedi3_wahl 2 | sag spieler als Funkspruch | Der Code von Vael funktioniert. Die Schleusen oeffnen sich.",
            f"holo {OBI}", "kamera holo nah",
            "sag holo als Obi-Wan Kenobi | Das ist das Ende ihres Netzes. Die Liste nennt jeden Spion. Bring sie heil zurueck.",
            "holoweg", titelz("DAS HERZ DES SCHATTENS", "Kaempf dich zur Bruecke vor.")]),
        stationen=[
            ("halten", "Droiden stroemen in den Hangar. Halte durch!", None, None),
            ("sabotage", "Der Schildgenerator. Benutzen halten.", None, None),
            ("patrouille", "Magnawachen auf Streife im Korridor.", None, None),
            ("kampf", "Die Bruecke ist versiegelt. Droiden davor. @", "sz_jedi5_tor", [
                "wann fertig", "kamera spieler nah",
                "sag spieler als Du | Sie wartet hinter der Tuer. Ich spuere ihren Zorn. Und etwas darunter. Angst.",
                titelz("EINSATZ", "Ventress.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera a_vent totale", "blende auf 0.8",
                   "sag a_vent als Asajj Ventress | Endlich. Ich dachte schon, die Republik schickt nur noch Klone.",
                   "kamera a_vent nah",
                   "sag a_vent als Asajj Ventress | Weisst du, was auf dieser Liste steht, Jedi? Ein Name, den dein Orden nicht hoeren will.",
                   titelz("EINSATZ", "Sprich mit Ventress.")],
        konfront=("Willst du sie? Dann hol sie dir.", ["(Lichtschwert zuenden.) Gib sie her.", "Wessen Name?"]),
        entscheidung=("(Ventress wirft dir den Datenstab zu und springt in eine Rettungskapsel.) Lies sie! Dann weisst du, wem du dienst! (Die Kapsel ist weg.)", [
            ("(Die Liste dem Jedi-Rat bringen.)", "wert jedi5_wahl =1; moral 2; abgang"),
            ("(Die Liste dem Kanzler persoenlich bringen. Er hat darum gebeten.)", "wert jedi5_wahl =2; moral -3; abgang"),
        ], "Ventress flieht. Entscheide, wem du die Liste gibst."),
        epilog=("Epilog.", epi("jedi5", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert jedi5_wahl 1 | sag spieler als Du | Der Rat hat die Liste. Ein Name fehlt darauf. Jemand hat ihn geloescht, bevor ich ankam.",
            "nur wert jedi5_wahl 2 | holo md_palpatine|md_ch_palp",
            "nur wert jedi5_wahl 2 | kamera holo nah",
            "nur wert jedi5_wahl 2 | sag holo als Kanzler Palpatine | Ausgezeichnet. Die Republik steht tief in Eurer Schuld. Diese Liste... ist bei mir in sicheren Haenden.",
            "nur wert jedi5_wahl 2 | holoweg",
            "kamera spieler nah", "sag spieler als Du | Der Schatten ist zerschlagen. Warum fuehlt es sich nicht so an?",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Kampagne Jedi (Klonkriege) abgeschlossen. Das Netz des Schattens ist zerschlagen.")])

# =====================================================================================
# KAMPAGNE B: SITH, KLONKRIEGE - "Der Schueler des Grafen"
# =====================================================================================
K = "Kampagne Sith (Klonkriege)"
mission("sithk1", "duel_geonosis_arena", "Die Arena", "b_pad", "md_jed2|md_jed4|md_zett_jukassa",
        "Padawan Tal Rhenn", KLONE_R, "republik", kapitel=K, hp=900,
        intro=("Geonosis: Graf Dooku prueft dich in der Arena.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {DOOKU}", "kamera holo nah",
            "sag holo als Graf Dooku | Die Arena von Geonosis. Hier habe ich einst den Jedi gezeigt, wie zerbrechlich ihr Frieden ist.",
            "sag holo als Graf Dooku | Heute zeigst du mir, ob du mehr bist als ein Werkzeug. Ein Padawan und einige Klone warten in Ketten.",
            "kamera spieler nah", "sag spieler als Du | Und Ventress?",
            "kamera holo nah", "sag holo als Graf Dooku | Ventress hat eigene Aufgaben. Sie wird dir nicht im Weg stehen. Hoffe ich.",
            "holoweg", titelz("DIE ARENA", "Geh in die Arena.")]),
        stationen=[
            ("kampf", "Klone der Republik haben sich aus den Zellen befreit!", "sz_sithk1_frei", [
                "wann start", "kamera spieler nah",
                "sag spieler als Du | Die Zellen sind offen. Von aussen geoeffnet. Ventress.",
                titelz("EINSATZ", "Treib die Klone zurueck.")]),
            ("spur", "Ein zerbrochenes Schloss. Ein Lichtschwerthieb. Rote Klinge.", None, None),
            ("patrouille", "Eine Klonpatrouille sucht die Arena ab.", None, None),
            ("zeuge", "Ein Waerterdroide zittert. #battledroid", "sz_sithk1_wache", [
                "wann sicht", "kamera fig nah",
                "sag fig als Waerterdroide | Die Frau mit den zwei Klingen! Sie hat den Jungen rausgelassen. Er ist beim Tor!",
                titelz("EINSATZ", "Der Padawan flieht zum Tor.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera b_pad totale", "blende auf 0.8",
                   "sag b_pad als Tal Rhenn | Bleib weg! Ich... ich weiss, was du bist.",
                   titelz("EINSATZ", "Stell den Padawan.")],
        konfront=("Meister Plo wird mich holen. Du kannst mich nicht aufhalten.", ["(Rote Klinge zuenden.)", "Plo Koon ist weit weg, Kind."]),
        entscheidung=("(Der Padawan kniet, die Klinge weggeschlagen.) Tu es. Ich habe keine Angst.", [
            ("(Toeten.) Dooku wollte einen Beweis.", "wert sithk1_wahl =1; moral -5; stirbt b_pad"),
            ("(Laufen lassen, einen Peilsender an seinem Guertel.) Lauf. Und fuehr mich zu deinen Freunden.", "wert sithk1_wahl =2; moral -1; abgang"),
        ], "Der Padawan ist besiegt. Entscheide."),
        epilog=("Dooku meldet sich.", epi("sithk1", "dunkel", [
            "blende schwarz 0.6", f"holo {DOOKU}", "kamera holo nah", "blende auf 1",
            "nur wert sithk1_wahl 1 | sag holo als Graf Dooku | Effizient. Ventress wollte dich blamieren. Jetzt sieht sie aus wie die Narrin.",
            "nur wert sithk1_wahl 2 | sag holo als Graf Dooku | Ein Koeder. Gerissen. Der Junge wird uns zu Jedi fuehren, die wir noch nicht kennen.",
            "sag holo als Graf Dooku | Nun nach Tatooine. Jabba hat Routen, die wir brauchen. Und ein Gesandter der Republik ist schon bei ihm.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Dooku ist zufrieden. Naechster Auftrag: Jabbas Palast (ow_mission sithk2).")])

mission("sithk2", "duel_jabba", "Der Hutten-Pakt", "b_gesandt", "md_jed9|md_jed6|md_jed1",
        "Jedi-Gesandter Varos Den", "Weequay|Gamorrean|dev_merc2", "hutten", kapitel=K, hp=1300,
        intro=("Tatooine: Sichere Dooku die Hutten-Routen. Ein Jedi verhandelt schon mit Jabba.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {DOOKU}", "kamera holo nah",
            "sag holo als Graf Dooku | Jabba verkauft an den, der am meisten bietet. Oder an den, den er am meisten fuerchtet.",
            "sag holo als Graf Dooku | Sei das eine oder das andere. Aber der Jedi verlaesst diesen Palast nicht mit einem Vertrag.",
            "holoweg", titelz("DER HUTTEN-PAKT", "Verschaff dir Zutritt zum Palast.")]),
        stationen=[
            ("kontrolle", "Jabbas Palastwache am Tor. @", "sz_sithk2_tor", [
                "wann sicht", "kamera fig nah",
                "sag fig als Palastwache | Der Mächtige Jabba empfaengt heute nur einen Gast. Und der traegt schon ein Lichtschwert.",
                "kamera spieler nah", "sag spieler als Du | Dann empfaengt er heute zwei.",
                titelz("EINSATZ", "Rede, besteche oder geh durch die Wache.")]),
            ("zeuge", "Ein Diener hat den Gesandten belauscht. #Gran|Rodian", None, None),
            ("spur", "Die Vertragsentwuerfe der Republik. Unterschrift fehlt noch. @", "sz_sithk2_vertrag", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Du | Freies Geleit fuer Republik-Konvois. Gegen Schutz vor den Separatisten. Wie ironisch.",
                titelz("EINSATZ", "Der Gesandte ist im Thronsaal.")]),
            ("patrouille", "Gamorreaner-Wachen schlurfen durch den Gang.", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera b_gesandt totale", "blende auf 0.8",
                   "sag b_gesandt als Varos Den | Ein Sith im Palast der Hutten. Dooku muss verzweifelt sein.",
                   "kamera b_gesandt nah",
                   "sag b_gesandt als Varos Den | Jabba sieht zu. Was du jetzt tust, entscheidet, wem er die Routen gibt.",
                   titelz("EINSATZ", "Sprich mit dem Gesandten.")],
        konfront=("Wir koennten das vor Jabba austragen. Oder wie zivilisierte Wesen reden.", ["(Rote Klinge zuenden.) Ich rede nicht mit Jedi.", "Jabba mag ein Schauspiel."]),
        entscheidung=("(Der Gesandte liegt geschlagen vor dem Thron. Jabba lacht dröhnend.) Jabba will ihn als Pfand. Oder tot. Oder du zahlst und er gehoert dir.", [
            ("(Toeten, vor Jabbas Augen.) So endet jeder Vertrag mit der Republik.", "wert sithk2_wahl =1; moral -4; stirbt b_gesandt; ruf hutten +5"),
            ("(Jabba bezahlen und den Jedi als Pfand lassen.) Ein lebender Jedi ist mehr wert.", "wert sithk2_wahl =2; moral -2; credits -500; ruf hutten +10; abgang"),
        ], "Jabba sieht zu. Entscheide ueber den Gesandten."),
        epilog=("Dooku meldet sich.", epi("sithk2", "dunkel", [
            "blende schwarz 0.6", f"holo {DOOKU}", "kamera holo nah", "blende auf 1",
            "nur wert sithk2_wahl 1 | sag holo als Graf Dooku | Jabba hat unterschrieben. Aus Angst. Angst haelt laenger als Gier.",
            "nur wert sithk2_wahl 2 | sag holo als Graf Dooku | Jabba hat unterschrieben. Und einen Jedi im Keller. Ein teures Pfand. Aber nuetzlich.",
            "sag holo als Graf Dooku | Mandalore als naechstes. Pre Vizsla will Verbuendete. Er respektiert nur Staerke.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Die Hutten-Routen gehoeren Dooku. Naechster Auftrag: Mandalore (ow_mission sithk3).")])

mission("sithk3", "duel_mandalore", "Die Todeswache", "b_champ", "md_mando_dw",
        "Champion der Todeswache", "md_mando_dw", "todeswache", kapitel=K, hp=1300,
        intro=("Mandalore: Beweise Pre Vizsla deine Staerke.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {DOOKU}", "kamera holo nah",
            "sag holo als Graf Dooku | Vizsla verachtet die Herzogin und die Jedi. Er braucht unsere Droiden. Wir brauchen seine Krieger.",
            "sag holo als Graf Dooku | Er wird dich pruefen. Mandalorianer pruefen immer. Und Ventress ist auf demselben Planeten. Bleib wachsam.",
            "holoweg", titelz("DIE TODESWACHE", "Finde das Lager der Todeswache.")]),
        stationen=[
            ("zeuge", "Ein Spaeher der Todeswache wartet. #md_mando_dw", "sz_sithk3_spaeher", [
                "wann sicht", "kamera fig nah",
                "sag fig als Spaeher | Der Bote des Grafen. Vizsla erwartet dich. Aber erst bestehst du den Weg.",
                titelz("EINSATZ", "Der Weg der Pruefung.")]),
            ("kampf", "Krieger der Todeswache pruefen dich. Ohne Gnade.", None, None),
            ("spur", "Ein Funkgeraet mit Separatisten-Kennung. Sabotiert. @", "sz_sithk3_funk", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Funkspruch | ...der Bote ist ein Spion der Jedi. Toetet ihn, bevor er Vizsla erreicht...",
                "sag spieler als Du | Ventress. Sie will, dass Vizsla mich fuer einen Jedi haelt.",
                titelz("EINSATZ", "Der Champion wartet am Ende des Weges.")]),
            ("hinterhalt", "Die Krieger hier glauben die Luege. Sie greifen an!", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera b_champ totale", "blende auf 0.8",
                   "sag b_champ als Champion | Man sagt, du dienst den Jedi. Man sagt auch, du dienst dem Grafen. Zeig mir, wem du wirklich dienst.",
                   titelz("EINSATZ", "Besiege den Champion.")],
        konfront=("Ein Mandalorianer kaempft fuer Ehre. Wofuer kaempfst du?", ["(Rote Klinge zuenden.) Fuer Macht.", "Fuer mich."]),
        entscheidung=("(Der Champion liegt im Staub. Vizsla sieht vom Felsen aus zu.) Vizsla wartet auf dein Wort. Ventress' Luege steht noch im Raum.", [
            ("(Vizsla die gefaelschte Funknachricht zeigen.) Deine Verbuendete hat euch belogen.", "wert sithk3_wahl =1; moral -1; abgang"),
            ("(Schweigen. Den Champion leben lassen und Vizsla die Hand reichen.)", "wert sithk3_wahl =2; abgang"),
        ], "Der Champion ist besiegt. Was sagst du Vizsla?"),
        epilog=("Dooku meldet sich.", epi("sithk3", "dunkel", [
            "blende schwarz 0.6", f"holo {DOOKU}", "kamera holo nah", "blende auf 1",
            "nur wert sithk3_wahl 1 | sag holo als Graf Dooku | Vizsla vertraut Ventress nicht mehr. Sie ist wuetend. Wuetende Diener machen Fehler.",
            "nur wert sithk3_wahl 2 | sag holo als Graf Dooku | Vizsla ist unser. Und Ventress glaubt, du haettest ihre Falle nicht bemerkt. Lass sie das glauben.",
            "sag holo als Graf Dooku | Unser Meister hat einen besonderen Auftrag. Ein Kopfgeldjaeger, ein Holocron, und der Jedi-Tempel.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Die Todeswache steht zu Dooku. Naechster Auftrag: der Jedi-Tempel (ow_mission sithk4).")])

mission("sithk4", "duel_jeditemple", "Der Holocron-Raub", "b_bane", "md_cadbane",
        "Cad Bane", "md_templeguard|md_jed9|md_jed4", "jedi", kapitel=K, hp=1300,
        intro=("Coruscant: Brich mit Cad Bane in das Holocron-Archiv des Tempels ein.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {SIDIOUS_TCW}", "kamera holo nah",
            "sag holo als Darth Sidious | Der Tempel bewahrt einen Holocron mit den Namen aller machtsensitiven Kinder der Galaxis.",
            "sag holo als Darth Sidious | Cad Bane wird ihn stehlen. Du sorgst dafuer, dass er ihn mir bringt. Und nicht seinem Preis.",
            "holoweg", titelz("DER HOLOCRON-RAUB", "Triff Cad Bane am Lueftungsschacht.")]),
        stationen=[
            ("spur", "Banes Signal am Lueftungsschacht.", "sz_sithk4_bane", [
                "wann sicht", "holo md_cadbane", "kamera holo nah",
                "sag holo als Cad Bane | Ein Sith als Babysitter. Der Kunde traut mir wohl nicht.",
                "kamera spieler nah", "sag spieler als Du | Der Kunde traut niemandem.",
                "kamera holo nah", "sag holo als Cad Bane | Kluger Mann. Du haeltst die Waechter auf. Ich hole den Kristall.", "holoweg",
                titelz("EINSATZ", "Lenk die Tempelwache ab.")]),
            ("patrouille", "Tempelwaechter auf Rundgang. Nicht gesehen werden.", None, None),
            ("kampf", "Jedi-Ritter vor dem Archiv. Sie spueren dich.", None, None),
            ("gefangener", "Ein Padawan, gefesselt von Bane. Er hat dich gesehen. #md_jed2|md_jed4|md_zett_jukassa", "sz_sithk4_pad", [
                "wann sicht", "kamera fig nah",
                "nur wert sithk1_wahl 2 | sag fig als Tal Rhenn | Du! Aus der Arena! Du hast mich laufen lassen... Warum?",
                "nur wert sithk1_wahl 2 | kamera spieler nah",
                "nur wert sithk1_wahl 2 | sag spieler als Du | Damit du mich hierher fuehrst. Danke.",
                "nur nicht wert sithk1_wahl 2 | sag fig als Padawan | Der Kopfgeldjaeger hat den Holocron! Er ist zur Plattform!",
                titelz("EINSATZ", "Bane ist mit dem Holocron auf dem Weg nach draussen.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera b_bane totale", "blende auf 0.8",
                   "sag b_bane als Cad Bane | Hier trennen sich unsere Wege, Partner. Dein Kunde zahlt gut. Andere zahlen besser.",
                   titelz("EINSATZ", "Bane will den Holocron selbst verkaufen.")],
        konfront=("Willst du ihn? Dann zieh.", ["(Rote Klinge zuenden.)", "Du verkaufst an niemanden."]),
        entscheidung=("(Bane liegt am Boden, die Haende vom Blaster weg.) Na schoen. Der Kristall gehoert dir. Aber ich vergesse nicht.", [
            ("(Holocron nehmen, Bane laufen lassen und bezahlen.) Fuer deine Muehe.", "wert sithk4_wahl =1; credits -300; abgang"),
            ("(Holocron nehmen, Bane nichts geben.) Sei froh, dass du lebst.", "wert sithk4_wahl =2; moral -2; abgang"),
        ], "Bane ist besiegt. Entscheide ueber ihn."),
        epilog=("Sidious meldet sich.", epi("sithk4", "dunkel", [
            "blende schwarz 0.6", f"holo {SIDIOUS_TCW}", "kamera holo nah", "blende auf 1",
            "sag holo als Darth Sidious | Der Holocron. Gut. Sehr gut.",
            "nur wert sithk4_wahl 2 | sag holo als Darth Sidious | Bane wird dich jagen. Ein Kopfgeldjaeger mit Groll. Betrachte es als Training.",
            "sag holo als Darth Sidious | Und nun ein letzter Dienst. Graf Dooku wird dich nach Mustafar rufen. Was er dir befiehlt, kommt von mir.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Der Holocron gehoert Sidious. Naechster Auftrag: Mustafar (ow_mission sithk5).")])

mission("sithk5", "duel_mustafar", "Der Befehl", "b_vent", VENTRESS,
        "Asajj Ventress", DROIDEN + "|md_magnaguard_tcw", "separatisten", kapitel=K, hp=2200,
        intro=("Mustafar: Dooku befiehlt dir, Ventress zu beseitigen.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {DOOKU}", "kamera holo nah",
            "sag holo als Graf Dooku | Unser Meister hat entschieden. Ventress ist zu maechtig geworden. Und zu unberechenbar.",
            "sag holo als Graf Dooku | Sie ist auf Mustafar und glaubt, ich haette sie gerufen. Sie wird kaempfen. Lass sie nicht entkommen.",
            "kamera spieler nah", "sag spieler als Du | Und danach bin ich Euer einziger Schueler.",
            "kamera holo nah", "sag holo als Graf Dooku | Danach... reden wir.",
            "holoweg", titelz("DER BEFEHL", "Finde Ventress in der Anlage.")]),
        stationen=[
            ("kampf", "Droiden. Dooku hat sie geschickt. Fuer sie oder fuer dich?", None, None),
            ("spur", "Eine Nachricht von Ventress, an dich gerichtet. @", "sz_sithk5_nachricht", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Asajj Ventress | Ich weiss, warum du hier bist. Er hat mich auch einmal geschickt, um jemanden wie mich zu toeten.",
                "sag spieler als Asajj Ventress | Denk daran, wenn du an der Reihe bist.",
                titelz("EINSATZ", "Folge ihr zum Lavastrom.")]),
            ("sabotage", "Ventress hat die Kuehlung sabotiert. Stabilisieren, Benutzen halten.", None, None),
            ("hinterhalt", "Magnawachen! Sie greifen dich an, nicht sie.", "sz_sithk5_magna", [
                "wann start", "kamera spieler nah",
                "sag spieler als Du | Dookus Wachen. Er will, dass keiner von uns zurueckkommt. Oder er prueft mich wieder.",
                titelz("EINSATZ", "Ventress am Lavastrom.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera b_vent totale", "blende auf 0.8",
                   "sag b_vent als Asajj Ventress | Da bist du. Sein neues Spielzeug.",
                   "kamera b_vent nah",
                   "nur wert sithk3_wahl 1 | sag b_vent als Asajj Ventress | Du hast mich vor Vizsla blossgestellt. Das hier ist persoenlich.",
                   "sag b_vent als Asajj Ventress | Er wird dich wegwerfen. Wie mich.",
                   titelz("EINSATZ", "Ventress.")],
        konfront=("Komm. Zeig mir, was er dir beigebracht hat. Ich zeig dir, was er mir angetan hat.", ["(Rote Klinge zuenden.)", "Er hat dich schon verraten. Ich bin nur der Bote."]),
        entscheidung=("(Ventress taumelt am Rand des Lavastroms, dann springt sie auf ein treibendes Wrack und verschwindet im Rauch.)", [
            ("(Dooku melden: Sie ist tot.)", "wert sithk5_wahl =1; moral -2; abgang"),
            ("(Dooku die Wahrheit sagen: Sie lebt.)", "wert sithk5_wahl =2; abgang"),
        ], "Ventress ist im Rauch verschwunden. Was meldest du?"),
        epilog=("Sidious meldet sich.", epi("sithk5", "dunkel", [
            "blende schwarz 0.6", f"holo {SIDIOUS_TCW}", "kamera holo nah", "blende auf 1",
            "nur wert sithk5_wahl 1 | sag holo als Darth Sidious | Du hast Dooku belogen. Ich weiss es. Er nicht. Behalte solche Geheimnisse. Sie sind Macht.",
            "nur wert sithk5_wahl 2 | sag holo als Darth Sidious | Ehrlichkeit. Selten unter uns. Dooku wird dir nun weniger trauen. Gut so.",
            "sag holo als Darth Sidious | Es gibt immer zwei. Einen Meister und einen Schueler. Merk dir das, wenn Dooku eines Tages faellt.",
            "holoweg", "kamera spieler fahrt 5"])),
        ende=[("dunkel", "Kampagne Sith (Klonkriege) abgeschlossen. Sidious hat dich bemerkt.")])

# =====================================================================================
# KAMPAGNE C: JEDI IM EXIL, IMPERIUM - "Die letzten Lichter"
# =====================================================================================
K = "Kampagne Jedi im Exil (Imperium)"
mission("exil1", "mos_eisley_trap_v1", "Kein Ort zum Verstecken", "c_sgt", KLONE_I,
        "Klon-Sergeant Kreel", KLONE_I, "imperium", kapitel=K, duell=False,
        intro=("Tatooine: Eine Klonstreife sucht ein machtsensitives Kind. Finde es zuerst.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5", "warte 1",
            "kamera spieler nah",
            "sag spieler als Du | Drei Monate seit dem Befehl. Drei Monate ohne Lichtschwert am Guertel.",
            "sag spieler als Du | Und jetzt sucht eine Klonstreife ein Kind in Mos Eisley. Ich spuere es. Es hat Angst.",
            "kamera spieler fahrt 4",
            titelz("KEIN ORT ZUM VERSTECKEN", "Finde das Kind, bevor die Klone es finden. Bleib unauffaellig.")]),
        stationen=[
            ("kontrolle", "Ein Klon-Kontrollpunkt. Papiere. Kein Lichtschwert ziehen. @", "sz_exil1_kontrolle", [
                "wann sicht", "kamera fig nah",
                "sag fig als Klon | Papiere. Woher kommst du? Wohin willst du?",
                "kamera spieler nah", "sag spieler als Du | Feuchtfarm. Ich verkaufe Wasser.",
                "kamera fig nah", "sag fig als Klon | Dann verkauf es schnell. Hier wird gleich gesucht.",
                titelz("EINSATZ", "Kein Aufsehen. Weiter.")]),
            ("zeuge", "Eine Haendlerin hat das Kind gesehen. #Merchant|Rodian", None, None),
            ("patrouille", "Eine Streife durchsucht die Gassen. Ausser Sicht bleiben.", None, None),
            ("gefangener", "Das Kind. In einem Hinterhof, hinter Kisten. #md_youngling|md_youngfem|md_youngling_afri", "sz_exil1_kind", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Ein Kind | Bist du einer von denen? Die mit den weissen Helmen?",
                "sag spieler als Du | Nein. Ich bin einer von denen, die sie suchen.",
                "sag spieler als Ein Kind | Dann sind wir gleich.",
                titelz("EINSATZ", "Der Sergeant der Streife steht am Ausgang.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera c_sgt totale", "blende auf 0.8",
                   "sag c_sgt als Sergeant Kreel | Da ist ja jemand. Mit einem Kind, das wir suchen. Zufall?",
                   titelz("EINSATZ", "Sprich mit dem Sergeant.")],
        konfront=("Gib mir das Kind, Buerger. Dann vergesse ich dein Gesicht.", []),
        entscheidung=("", [
            ("(Lichtschwert ziehen.) Das Kind kommt mit mir.", "wert exil1_wahl =1; moral 1; feind; fahndung +1"),
            ("(Machttrick.) Das ist nicht das Kind, das ihr sucht.", "wert exil1_wahl =2; moral 1; abgang"),
        ], ""),
        epilog=("Epilog.", epi("exil1", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert exil1_wahl 1 | sag spieler als Du | Sie haben die Klinge gesehen. Jetzt weiss das Imperium, dass ich lebe.",
            "nur wert exil1_wahl 2 | sag spieler als Du | Sie sind weitergegangen. Niemand hat etwas gesehen. Gut.",
            "sag spieler als Du | Das Kind heisst Lyra. Ich bringe sie zu einer Familie auf Dantooine. Dort steht auch noch die alte Enklave.",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Lyra ist in Sicherheit. Naechster Weg: Dantooine (ow_mission exil2).")])

mission("exil2", "duel_dantooine_enclave", "Das Leuchtfeuer", "c_purge", "purge_trooper_comm|purge_trooper",
        "Purge-Kommandant", PURGE, "imperium", kapitel=K, hp=1100,
        intro=("Dantooine: In der alten Enklave sendet ein Jedi-Leuchtfeuer. Purge Trooper suchen es.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Du | Die Enklave. Seit Jahrhunderten leer. Aber das Signal ist neu. Ein Code des Tempels.",
            "nur wert exil1_wahl 1 | sag spieler als Du | Und ich habe Purge Trooper im Orbit gesehen. Sie folgen mir seit Tatooine.",
            "kamera spieler fahrt 4",
            titelz("DAS LEUCHTFEUER", "Folge dem Signal in die Enklave.")]),
        stationen=[
            ("spur", "Eine Lichtschwertnarbe im Stein. Frisch. @", "sz_exil2_narbe", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Du | Hier hat jemand gekaempft. Vor Tagen. Und verloren.",
                titelz("EINSATZ", "Tiefer in die Enklave.")]),
            ("kampf", "Purge Trooper durchsuchen die Hallen.", None, None),
            ("terminal", "Das Leuchtfeuer. Benutzen halten, um die Nachricht zu hoeren. @", "sz_exil2_kenobi", [
                "wann fertig", f"holo {OBI}", "kamera holo nah",
                "sag holo als Obi-Wan Kenobi | ...an alle verbliebenen Jedi. Kehrt nicht zum Tempel zurueck. Vertraut keinem Ruf.",
                "sag holo als Obi-Wan Kenobi | Die Zeit der Jedi ist vorbei. Versteckt euch. Moege die Macht mit euch sein. Immer.",
                "holoweg", titelz("EINSATZ", "Der Purge-Kommandant hat das Signal geortet.")]),
            ("halten", "Sie kommen! Halte die Halle.", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera c_purge totale", "blende auf 0.8",
                   "sag c_purge als Purge-Kommandant | Ein Jedi beim Leuchtfeuer. Wir wussten, dass es Ratten anlockt.",
                   titelz("EINSATZ", "Besiege den Kommandanten.")],
        konfront=("Ergib dich. Die Inquisition hat Verwendung fuer dich.", ["(Lichtschwert zuenden.)", "Ich habe schon einmal einen Befehl ueberlebt."]),
        entscheidung=("(Der Kommandant ist geschlagen. Das Leuchtfeuer sendet weiter.) Was machst du mit dem Signal?", [
            ("(Weiter senden lassen.) Andere muessen die Warnung hoeren.", "wert exil2_wahl =1; moral 2; abgang"),
            ("(Leuchtfeuer zerstoeren.) Es lockt mehr Jaeger als Jedi.", "wert exil2_wahl =2; abgang"),
        ], "Das Leuchtfeuer sendet. Entscheide."),
        epilog=("Epilog.", epi("exil2", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert exil2_wahl 1 | sag spieler als Du | Es sendet weiter. Vielleicht rettet es jemanden. Vielleicht fuehrt es sie zu mir.",
            "nur wert exil2_wahl 2 | sag spieler als Du | Stille. Niemand wird hier mehr hereingelockt. Auch kein Jedi.",
            "sag spieler als Du | Ich muss weg von hier. Ein Schmuggler auf Bespin verkauft Passagen in den Outer Rim.",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Die Enklave liegt hinter dir. Naechster Weg: Bespin (ow_mission exil3).")])

mission("exil3", "ffa_bespin_city", "Passage nach Bespin", "c_schwester", "md_2ndsister|md_inquisitor_rebels",
        "Die Zweite Schwester", "stormtrooper|ImpOfficer|ST_Officer", "imperium", kapitel=K, hp=1800,
        intro=("Bespin: Kauf eine Passage beim Schmuggler Teck Vorrin. Trau niemandem.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Du | Wolkenstadt. Zu viele Augen, zu viele Kameras. Aber Teck verkauft Passagen ohne Fragen.",
            "kamera spieler fahrt 4",
            titelz("PASSAGE NACH BESPIN", "Triff Teck Vorrin in der Bar.")]),
        stationen=[
            ("zeuge", "Teck Vorrin, Schmuggler. Er wartet. #human_merc_key|Merchant", "sz_exil3_teck", [
                "wann sicht", "kamera fig nah",
                "sag fig als Teck Vorrin | Fuenftausend. Und keine Fragen, wohin. Du siehst aus wie jemand, der nicht gefragt werden will.",
                "kamera spieler nah", "sag spieler als Du | Abgemacht. Wann?",
                "kamera fig nah", "sag fig als Teck Vorrin | Jetzt. Die Plattform am Ende des Korridors. Schnell.",
                titelz("EINSATZ", "Zur Plattform.")]),
            ("kontrolle", "Ein ISB-Agent am Durchgang. Er laechelt zu freundlich.", None, None),
            ("hinterhalt", "Sturmtruppen! Der ISB wusste von der Passage.", "sz_exil3_falle", [
                "wann start", "kamera spieler nah",
                "sag spieler als Du | Teck hat mich verkauft. Oder jemand hat Teck verkauft.",
                titelz("EINSATZ", "Kaempf dich zur Plattform durch.")]),
            ("zeuge", "Teck, verletzt hinter einer Kiste. #human_merc_key|Merchant", "sz_exil3_teck2", [
                "wann sicht", "kamera fig nah",
                "sag fig als Teck Vorrin | Ich hab dich nicht verraten! Sie haben mein Schiff seit Tagen beobachtet!",
                "sag fig als Teck Vorrin | Da vorne... eine von denen. Rote Klinge. Lauf!",
                titelz("EINSATZ", "Die Zweite Schwester steht zwischen dir und dem Schiff.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera c_schwester totale", "blende auf 0.8",
                   "sag c_schwester als Die Zweite Schwester | Ein Jedi, der Passagen kauft. Wie ein gewoehnlicher Fluechtling.",
                   "kamera c_schwester nah",
                   "sag c_schwester als Die Zweite Schwester | Ich war auch einmal eine von euch. Bis ich verstanden habe, dass euer Orden luegt.",
                   titelz("EINSATZ", "Die Zweite Schwester.")],
        konfront=("Komm mit mir. Oder stirb hier, wie alle anderen.", ["(Lichtschwert zuenden.)", "Ich habe schon gewaehlt."]),
        entscheidung=("(Die Zweite Schwester stuerzt in den Schacht, ihr Sternjaeger faengt sie auf.) Sie ist weg. Teck liegt verletzt am Schiff. Sturmtruppen kommen.", [
            ("(Teck mitnehmen.) Er kommt mit uns.", "wert exil3_wahl =1; moral 2; abgang"),
            ("(Teck zuruecklassen, allein fliegen.) Er haelt sie auf.", "wert exil3_wahl =2; moral -2; abgang"),
        ], "Die Schwester ist geflohen. Was ist mit Teck?"),
        epilog=("Epilog.", epi("exil3", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert exil3_wahl 1 | sag spieler als Teck Vorrin | Ich schulde dir mein Leben. Und Hondo Ohnaka schulde ich Geld. Er hat einen Jedi gefangen. Will ihn verkaufen.",
            "nur wert exil3_wahl 2 | sag spieler als Du | Allein. Tecks Logbuch nennt einen Piraten. Hondo Ohnaka. Er hat einen Jedi gefangen.",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Du bist Bespin entkommen. Naechster Weg: Hondos Asteroid (ow_mission exil4).")])

mission("exil4", "cavrilhu", "Hondos Preis", "c_hondo", "md_hondo",
        "Hondo Ohnaka", "Weequay|Weequay2|dev_merc", "bande", kapitel=K, hp=1000,
        intro=("Hondos Piratenbasis: Ein gefangener Jedi soll verkauft werden. Hol ihn raus.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Du | Hondo Ohnaka. Pirat, Haendler, Ueberlebenskuenstler. Er verkauft alles. Auch Jedi.",
            "nur wert exil3_wahl 1 | sag spieler als Teck Vorrin | Ich rede zuerst. Hondo mag mich. Meistens.",
            "kamera spieler fahrt 4",
            titelz("HONDOS PREIS", "Finde den gefangenen Jedi.")]),
        stationen=[
            ("kontrolle", "Weequay-Piraten am Eingang. @", "sz_exil4_tor", [
                "wann sicht", "kamera fig nah",
                "sag fig als Pirat | Kaeufer oder Ware? Hondo hat heute beides.",
                "kamera spieler nah", "sag spieler als Du | Kaeufer.",
                titelz("EINSATZ", "Hinein zu Hondo.")]),
            ("gefangener", "Ein Jedi in einer Energiezelle. Jung. Erschoepft. #md_jed6|md_jed8", "sz_exil4_jedi", [
                "wann sicht", "kamera fig nah",
                "sag fig als Jedi Ren Talvo | Du bist... einer von uns? Ich dachte, es gibt keine mehr.",
                "kamera spieler nah", "sag spieler als Du | Ein paar. Wir verstecken uns gut.",
                titelz("EINSATZ", "Hondo will verhandeln.")]),
            ("patrouille", "Piraten patrouillieren. Unbemerkt bleiben.", None, None),
            ("hinterhalt", "Ein Kaeufer des Imperiums ist eingetroffen! Die Piraten werden nervoes.", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera c_hondo totale", "blende auf 0.8",
                   "sag c_hondo als Hondo Ohnaka | Ah! Ein Jedi, der einen Jedi kaufen will. Das ist neu. Das ist sehr neu!",
                   "kamera c_hondo nah",
                   "sag c_hondo als Hondo Ohnaka | Das Imperium bietet zwanzigtausend. Was bietest du, mein Freund?",
                   titelz("EINSATZ", "Sprich mit Hondo.")],
        konfront=("Hondo ist ein Geschaeftsmann. Aber auch ein sehr guter Schuetze. Was nun?", ["(Lichtschwert zuenden.) Ich nehme ihn. Ohne zu zahlen.", "Ich biete dir dein Leben."]),
        entscheidung=("(Hondo hebt die Haende, grinsend.) Schon gut, schon gut! Hondo weiss, wann ein Geschaeft vorbei ist. Aber das Imperium wird fragen, wo die Ware ist.", [
            ("(Hondo einen Kyberkristall geben.) Fuer deine Muehe. Und fuer dein Schweigen.", "wert exil4_wahl =1; moral 1; abgang"),
            ("(Nichts geben.) Sag dem Imperium, was du willst.", "wert exil4_wahl =2; abgang"),
        ], "Hondo gibt auf. Zahlen oder nicht?"),
        epilog=("Epilog.", epi("exil4", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "sag spieler als Jedi Ren Talvo | Danke. Sie haben noch mehr von uns. In einer imperialen Festung. Ich weiss, wo.",
            "nur wert exil4_wahl 2 | sag spieler als Du | Hondo wird dem Imperium alles erzaehlen. Wir muessen schnell sein.",
            "nur wert exil4_wahl 1 | sag spieler als Du | Hondo schweigt. Fuer eine Weile. Das verschafft uns Zeit.",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Ren Talvo ist frei. Naechster Weg: die imperiale Festung (ow_mission exil5).")])

mission("exil5", "ISF", "Die Festung", "c_gi", "md_inquisitor_rebels|inquisitor",
        "Der Grossinquisitor", PURGE + "|" + KLONE_I, "imperium", kapitel=K, hp=2200,
        intro=("Imperiale Festung: Befreie die gefangenen Jedi.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Jedi Ren Talvo | Drei Jedi in den unteren Zellen. Und ein Archiv der Inquisition. Mit allen Namen, die sie noch jagen.",
            "sag spieler als Du | Wir haben Zeit fuer eines von beiden. Nicht fuer beides.",
            "kamera spieler fahrt 4",
            titelz("DIE FESTUNG", "Dring in die Festung ein.")]),
        stationen=[
            ("patrouille", "Klon-Streifen in den Gaengen. Leise.", None, None),
            ("sabotage", "Die Energiezellen der Zellen. Benutzen halten.", None, None),
            ("kampf", "Purge Trooper bewachen den Zellenblock.", None, None),
            ("gefangener", "Die Jedi. Am Leben. Gerade so. #md_jed9|md_jed4|md_jed1", "sz_exil5_zellen", [
                "wann sicht", "kamera fig nah",
                "sag fig als Gefangene Jedi | Ihr seid gekommen... Der Grossinquisitor ist auf dem Weg. Und er ist nicht allein.",
                titelz("EINSATZ", "Der Grossinquisitor.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera c_gi totale", "blende auf 0.8",
                   "sag c_gi als Der Grossinquisitor | Ein Jedi, der in eine Festung einbricht. Wie ausserordentlich dumm.",
                   "kamera c_gi nah",
                   "sag c_gi als Der Grossinquisitor | Ich war einst Tempelwaechter. Ich weiss genau, wie ihr kaempft. Und wie ihr sterbt.",
                   titelz("EINSATZ", "Der Grossinquisitor.")],
        konfront=("Gib auf. Lord Vader ist bereits unterwegs.", ["(Lichtschwert zuenden.)", "Dann muss ich mich beeilen."]),
        entscheidung=("(Der Grossinquisitor flieht durch einen Schacht. Alarm heult. Ein schwerer, mechanischer Atem hallt durch die Gaenge. Vader.) Es bleibt Zeit fuer eines.", [
            ("(Die Gefangenen zum Schiff bringen.)", "wert exil5_wahl =1; moral 3; abgang"),
            ("(Das Archiv der Inquisition stehlen.)", "wert exil5_wahl =2; moral 1; abgang"),
        ], "Vader kommt. Rette die Gefangenen oder hol das Archiv."),
        epilog=("Epilog.", epi("exil5", "hell", [
            "blende schwarz 0.6", f"holo {VADER}", "kamera holo totale", "blende auf 1",
            "sag holo als Darth Vader | Der Jedi ist entkommen. Findet ihn.",
            "holoweg", "kamera spieler hoch",
            "nur wert exil5_wahl 1 | sag spieler als Du | Drei Jedi leben. Drei mehr als gestern.",
            "nur wert exil5_wahl 2 | sag spieler als Du | Das Archiv. Jeder Name darin ist jemand, den wir jetzt warnen koennen.",
            "nur wert exil1_wahl 2 | sag spieler als Lyra | (Funk) Bist du das? Ich hab dich in der Macht gespuert. Die Familie auf Dantooine sagt Danke.",
            "nur wert exil1_wahl 1 | sag spieler als Lyra | (Funk) Sie suchen dich ueberall. Aber ich hab gelernt, mich zu verstecken. Von dir.",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Kampagne Jedi im Exil abgeschlossen. Die letzten Lichter brennen noch.")])

# =====================================================================================
# KAMPAGNE D: KLON, KLONKRIEGE - "Nummer und Name"
# =====================================================================================
K = "Kampagne Klon (Klonkriege)"
mission("klon1", "the_citadel", "Die letzte Pruefung", "d_brille", "md_clo_212th|md_clo4_rt|md_clo1_jt",
        "Kadett Brille", "battledroid|md_sbd_am", "separatisten", kapitel=K, duell=False,
        freund="md_clo_212th|md_clo4_rt", fseite="republik",
        intro=("Kamino: Bestehe mit deinem Trupp die letzte Pruefung in der Zitadelle.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {SHAAK}", "kamera holo nah",
            "sag holo als Shaak Ti | Kadett CT-4410. Dein Trupp tritt heute zur letzten Pruefung an. Die Zitadelle.",
            "sag holo als Shaak Ti | Kein Trupp hat sie im ersten Versuch bestanden. Ihr seid ein Trupp. Vergesst das nicht.",
            "kamera spieler nah", "sag spieler als Du | Jawohl, Meisterin.",
            "holoweg", titelz("DIE LETZTE PRUEFUNG", "Bring deinen Trupp durch die Zitadelle.")]),
        stationen=[
            ("halten", "Uebungsdroiden stroemen heran. Haltet die Stellung!", None, None),
            ("sabotage", "Ein Tor mit Zeitschloss. Benutzen halten.", None, None),
            ("zeuge", "Bolt wartet. Brille fehlt. #md_clo1_jt|md_clo4_rt", "sz_klon1_trupp", [
                "wann sicht", "kamera fig nah",
                "sag fig als Bolt | Wick! Brille ist zurueckgefallen. Sein Bein. Der Simulator zaehlt ihn als verwundet.",
                "sag fig als Bolt | Wenn wir umkehren, laeuft die Zeit ab. Dann fallen wir alle durch.",
                titelz("EINSATZ", "Brille liegt am letzten Kontrollpunkt.")]),
            ("kampf", "Superkampfdroiden blockieren den Weg.", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera d_brille totale", "blende auf 0.8",
                   "sag d_brille als Kadett Brille | Lasst mich. Ehrlich. Geht. Einer von uns sollte es schaffen.",
                   titelz("EINSATZ", "Sprich mit Brille.")],
        konfront=("(Brille hockt an der Wand, die Ruestung rot markiert.) Die Uhr laeuft, Wick.", []),
        entscheidung=("", [
            ("(Brille stuetzen.) Niemand bleibt zurueck. Auch nicht im Simulator.", "wert klon1_wahl =1; moral 2"),
            ("(Weiterlaufen.) Wir sehen uns nach der Pruefung, Bruder.", "wert klon1_wahl =2; moral -1"),
        ], ""),
        epilog=("Shaak Ti meldet sich.", epi("klon1", "hell", [
            "blende schwarz 0.6", f"holo {SHAAK}", "kamera holo nah", "blende auf 1",
            "nur wert klon1_wahl 1 | sag holo als Shaak Ti | Ihr habt die Zeit ueberschritten. Und doch habt ihr bestanden. Die Pruefung war nie die Uhr.",
            "nur wert klon1_wahl 2 | sag holo als Shaak Ti | Bestanden. Kadett Brille wird der Wartung zugeteilt. Er wird nie kaempfen.",
            "sag holo als Shaak Ti | Euer Trupp wird nach Geonosis verlegt. Die zweite Schlacht beginnt.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("hell", "Dein Trupp ist einsatzbereit. Naechster Einsatz: Geonosis (ow_mission klon2).")])

mission("klon2", "duel_geonosis_battle", "Sand von Geonosis", "d_sarge", "md_clo_212th|md_clo4_rt|md_clonemarine",
        "Sergeant Sarge", DROIDEN, "separatisten", kapitel=K, duell=False,
        freund="md_clo_212th|md_clo4_rt", fseite="republik",
        intro=("Geonosis: Halte die Stellung, dann zurueck zum Landungsschiff.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "nur wert klon1_wahl 1 | sag spieler als Brille | (Funk) Brille hier, Wick! Ich fliege das Kanonenboot. Bringt euch nicht um da unten.",
            "sag spieler als Sergeant Sarge | Erste Schlacht, Jungs. Kopf runter, Augen auf. Wir halten den Grat, bis der General durch ist.",
            "kamera spieler fahrt 4",
            titelz("SAND VON GEONOSIS", "Haltet den Grat.")]),
        stationen=[
            ("halten", "Droidenwellen am Grat. Halten!", None, None),
            ("kampf", "Ein Droidentrupp hat die Flanke durchbrochen.", None, None),
            ("eskorte", "Ein verwundeter Bruder. Bring ihn zur Sammelstelle. #md_clo_212th|md_clo4_rt", None, None),
            ("spur", "Rueckzugsbefehl! Alle zum Landungsschiff!", "sz_klon2_befehl", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Funkspruch | An alle Einheiten: Sofortiger Rueckzug. Verwundete werden spaeter geborgen. Wiederhole: sofortiger Rueckzug.",
                "sag spieler als Du | Spaeter heisst nie. Sarge liegt noch draussen.",
                titelz("EINSATZ", "Sarge liegt verwundet im Graben.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera d_sarge totale", "blende auf 0.8",
                   "sag d_sarge als Sergeant Sarge | Wick? Was machst du hier? Du hast den Befehl gehoert!",
                   titelz("EINSATZ", "Sprich mit Sarge.")],
        konfront=("(Sarge presst die Hand auf die Seite.) Befehl ist Befehl, Junge. Geh.", []),
        entscheidung=("", [
            ("(Sarge tragen.) Dann melde mich. Aber erst, wenn du lebst.", "wert klon2_wahl =1; moral 2"),
            ("(Dem Befehl folgen.) Halt durch, Sarge. Sie holen dich.", "wert klon2_wahl =2; moral -1"),
        ], ""),
        epilog=("Epilog.", epi("klon2", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert klon2_wahl 1 | sag spieler als Sergeant Sarge | Eine Ruege in deiner Akte, Wick. Und mein Leben. Ich weiss, was mehr wiegt.",
            "nur wert klon2_wahl 2 | sag spieler als Du | Sie haben ihn nie geholt. Ein Name mehr an der Wand in der Kaserne.",
            "sag spieler als Bolt | Landurlaub auf Coruscant. Endlich. Das Zweiundsiebzig ist schon gebucht. Ich meine die Bar, Wick.",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Geonosis ist ueberstanden. Naechstes: Landurlaub auf Coruscant (ow_mission klon3).")])

mission("klon3", "2010_16a", "Landurlaub", "d_embo", "md_embo",
        "Embo", "Weequay|dev_merc|Trandoshan", "bande", kapitel=K, hp=1100,
        intro=("Coruscant-Unterwelt: Bolt ist verschwunden. Ein Kopfgeldjaeger hat ihn.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Barkeeperin | Dein Freund mit der Narbe? Ist mit einem Kerl mit grossem Hut raus. Freiwillig sah das nicht aus.",
            "sag spieler als Du | Embo. Kopfgeldjaeger. Wer zahlt fuer einen einfachen Klon?",
            "kamera spieler fahrt 4",
            titelz("LANDURLAUB", "Folge Embos Spur durch die Unterwelt.")]),
        stationen=[
            ("zeuge", "Ein Strassenhaendler hat etwas gesehen. #Rodian|Gran", None, None),
            ("spur", "Bolts Erkennungsmarke im Dreck. @", "sz_klon3_marke", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Du | CT-5512. Bolt. Er hat sie fallen lassen. Absichtlich. Er wusste, dass ich komme.",
                titelz("EINSATZ", "Tiefer in die Unterwelt.")]),
            ("kampf", "Embos angeheuerte Schlaeger versperren die Gasse.", None, None),
            ("gefangener", "Bolt, gefesselt. Er grinst. #md_clo1_jt|md_clo4_rt", "sz_klon3_bolt", [
                "wann sicht", "kamera fig nah",
                "sag fig als Bolt | Wusste es. Ein Wissenschaftler will Klone. Lebend. Fuer Tests. Embo ist noch hier.",
                titelz("EINSATZ", "Embo.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera d_embo totale", "blende auf 0.8",
                   "sag d_embo als Embo | (Embo zieht den Hut tiefer und spricht in kehligem Kyuzo.) Der Uebersetzer sagt: Ein Klon fuer den Preis von zwei. Heute ist ein guter Tag.",
                   titelz("EINSATZ", "Besiege Embo.")],
        konfront=("(Embo schnaubt und hebt seinen Hutschild.)", ["(Waffe ziehen.)", "Er gehoert nicht dir."]),
        entscheidung=("(Embo liegt am Boden. Die Unterwelt hat zugesehen. Polizeidroiden naehern sich.)", [
            ("(Embo laufen lassen, leise verschwinden.) Keine Akte, kein Aerger.", "wert klon3_wahl =1; abgang"),
            ("(Embo der Polizei uebergeben.) Soll er erklaeren, wer ihn bezahlt.", "wert klon3_wahl =2; moral 1; abgang"),
        ], "Embo ist besiegt. Was jetzt?"),
        epilog=("Epilog.", epi("klon3", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert klon3_wahl 2 | sag spieler als Bolt | Embo hat geredet. Der Auftraggeber war ein Kaminoaner. Wofuer wollte der lebende Klone?",
            "nur wert klon3_wahl 1 | sag spieler als Bolt | Wir wissen nicht, wer ihn bezahlt hat. Aber es klang nach Kamino.",
            "sag spieler als Du | Wir sind zurueckbeordert. Nach Kamino. Ausgerechnet.",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Bolt ist frei. Naechstes: zurueck nach Kamino (ow_mission klon4).")])

mission("klon4", "duel_kamino", "Was Fives wusste", "d_med", "md_clo_212th|md_clo4_rt|md_clo1_jt",
        "Klon-Sanitaeter Kix", "KAMTrooper|md_clo_shadow|bb_shadowclone", "republik", kapitel=K, duell=False,
        intro=("Kamino: Ein Sanitaeter hat eine Aufnahme von Fives. Er will sie dir zeigen.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Funkspruch | Hier Kix. Du kennst mich nicht. Aber du kanntest Fives. Er hat etwas hinterlassen. Fuer jeden Bruder, der fragt.",
            "sag spieler als Du | Fives ist tot. Sie sagen, er hat den Kanzler angegriffen.",
            "kamera spieler fahrt 4",
            titelz("WAS FIVES WUSSTE", "Triff Kix im medizinischen Trakt. Unauffaellig.")]),
        stationen=[
            ("patrouille", "Shock Trooper der Coruscant-Garde auf Kamino. Warum hier?", None, None),
            ("kontrolle", "Ein kaminoanischer Pruefpunkt. Routineuntersuchung, sagen sie. @", "sz_klon4_pruef", [
                "wann sicht", "kamera fig nah",
                "sag fig als Wache | Alle Klone dieser Einheit zur Untersuchung. Anordnung von oben. Name und Nummer.",
                "kamera spieler nah", "sag spieler als Du | CT-4410. Wick.",
                "kamera fig nah", "sag fig als Wache | Nur die Nummer, Soldat.",
                titelz("EINSATZ", "Weiter zu Kix.")]),
            ("spur", "Ein Medizinlog. Inhibitor-Chips. Aktiviert durch Befehl. @", "sz_klon4_chip", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Du | Ein Chip in jedem von uns. Er sollte uns ruhig machen. Steht hier. Wozu dann ein Befehlscode?",
                titelz("EINSATZ", "Kix wartet.")]),
            ("hinterhalt", "Shock Trooper. Sie suchen die Aufnahme.", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera d_med totale", "blende auf 0.8",
                   f"holo md_clo_fives|md_clo_rc", "kamera holo nah",
                   "sag holo als ARC-Soldat Fives | Wenn ihr das seht, haben sie mich erwischt. Der Chip ist kein Schutz. Er ist eine Leine.",
                   "sag holo als ARC-Soldat Fives | Ein Befehl, und ihr toetet die Jedi. Ohne zu wissen warum. Lasst ihn rausnehmen. Bitte, Brueder.",
                   "holoweg", "kamera d_med nah",
                   "sag d_med als Kix | Ich kann den Chip entfernen. Heute Nacht. Oder wir loeschen das hier, und vergessen.",
                   titelz("EINSATZ", "Sprich mit Kix.")],
        konfront=("Die Garde kommt. Entscheide dich, Wick.", []),
        entscheidung=("", [
            ("(Chip entfernen lassen und die Aufnahme behalten.)", "wert klon4_wahl =1; moral 2"),
            ("(Aufnahme loeschen.) Fives war krank. Das sagen alle.", "wert klon4_wahl =2; moral -1"),
        ], ""),
        epilog=("Epilog.", epi("klon4", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert klon4_wahl 1 | sag spieler als Du | Der Chip liegt in einer Schale. So klein. Kix sagt, ich darf es niemandem erzaehlen. Auch Bolt nicht.",
            "nur wert klon4_wahl 2 | sag spieler als Du | Geloescht. Alles. Es ist leichter, nicht zu wissen.",
            "sag spieler als Funkspruch | Einheit nach Utapau. Commander Cody. Ihr unterstuetzt General Kenobi gegen Grievous.",
            "kamera spieler fahrt 5"])),
        ende=[("hell", "Die Wahrheit ueber den Chip. Naechster Einsatz: Utapau (ow_mission klon5).")])

mission("klon5", "duel_utapau", "Befehl 66", "d_cody", "md_clo_cody|md_clo_212th",
        "Commander Cody", DROIDEN, "separatisten", kapitel=K, duell=False,
        freund="md_clo_212th|md_clo4_rt", fseite="republik",
        intro=("Utapau: Kaempfe mit der 212. unter Commander Cody.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Commander Cody | Kenobi ist an Grievous dran. Wir raeumen die Ebenen. Schnell und sauber, Jungs.",
            "nur wert klon2_wahl 1 | sag spieler als Sergeant Sarge | Wie in alten Zeiten, Wick. Bleib hinter mir.",
            "kamera spieler fahrt 4",
            titelz("BEFEHL 66", "Raeume die Ebenen von Droiden.")]),
        stationen=[
            ("kampf", "Droiden auf der Plattform. Vorruecken!", None, None),
            ("halten", "Superkampfdroiden kontern. Haltet die Linie!", None, None),
            ("zeuge", "Bolt winkt dich zu sich. #md_clo_212th|md_clo4_rt", "sz_klon5_bolt", [
                "wann sicht", "kamera fig nah",
                "sag fig als Bolt | Fast vorbei, Wick. Wenn der Krieg aus ist, eroeffnen wir eine Bar. Das Zweiundsiebzig Zwei.",
                titelz("EINSATZ", "Zu Commander Cody.")]),
            ("kampf", "Letzte Droiden vor dem Kommandoposten.", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera d_cody totale", "blende auf 0.8",
                   f"holo {SIDIOUS}", "kamera holo nah",
                   "sag holo als Darth Sidious | Commander Cody. Die Zeit ist gekommen. Fuehrt Befehl 66 aus.",
                   "holoweg", "kamera d_cody nah",
                   "sag d_cody als Commander Cody | Jawohl, Mylord. (Er dreht sich zu dir.) Du hast es gehoert. Kenobi ist am Grat. Feuer.",
                   "nur wert klon4_wahl 2 | sag spieler als Du | (Eine Stimme im Kopf. Ruhig. Klar.) Gute Soldaten befolgen Befehle.",
                   "nur wert klon4_wahl 1 | sag spieler als Du | (Nichts im Kopf. Nur Fives' Stimme.) Eine Leine.",
                   titelz("EINSATZ", "Commander Cody wartet.")],
        konfront=("Feuer, Soldat! Das ist ein Befehl!", []),
        entscheidung=("", [
            ("(Feuern.) Jawohl, Commander.", "wert klon5_wahl =1; moral -3"),
            ("(Waffe senken.) Nein. Er hat uns hundertmal das Leben gerettet.", "braucht wert klon4_wahl 1; wert klon5_wahl =2; moral 3; feind"),
        ], ""),
        epilog=("Epilog.", epi("klon5", "neutral", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert klon5_wahl 1 | sag spieler als Du | Kenobi stuerzt in die Tiefe. Wir haben ihn nie gefunden. Ich weiss nicht mehr, warum ich geschossen habe.",
            "nur wert klon5_wahl 2 | sag spieler als Du | Ein Deserteur. Das bin ich jetzt. Kenobi lebt. Und ich habe einen Namen, keine Nummer.",
            "nur wert klon5_wahl 2 | sag spieler als Bolt | (Funk) Wick? Wick, was hast du getan? ... Lauf. Ich hab dich nicht gesehen.",
            "nur wert klon5_wahl 1 | sag spieler als Bolt | Es ist vorbei, Wick. Die Jedi sind weg. Wir sind jetzt das Imperium.",
            "kamera spieler fahrt 5"])),
        ende=[("neutral", "Kampagne Klon abgeschlossen. Nummer und Name.")])

# =====================================================================================
# KAMPAGNE E: SITH, IMPERIUM - "Das Fluestern" (sith1 Korriban exists)
# =====================================================================================
K = "Kampagne Sith (Imperium)"
mission("sith2", "2010_16", "Der Pass-Schmied", "e_vell", "ImpOfficer|ImpCommander",
        "ISB-Agent Vell", "Weequay|dev_merc|Trandoshan", "bande", kapitel=K, hp=900,
        intro=("Coruscant-Unterwelt: Ein chiploser Klon faelscht Paesse fuer Jedi. Finde ihn.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {SIDIOUS}", "kamera holo nah",
            "sag holo als Darth Sidious | Jemand in den unteren Ebenen faelscht Identitaeten. Fuer Jedi. Und er ist ein Klon. Ohne Chip.",
            "sag holo als Darth Sidious | Ein ISB-Agent namens Vell hat die Spur. Arbeite mit ihm. Und trau ihm nicht.",
            "nur wert sith1_grau 2 | kamera spieler nah",
            "nur wert sith1_grau 2 | sag spieler als Der Fuenfte Bruder | (Leise, ueber Funk) Ich bin in der Naehe. Wie besprochen. Der Imperator weiss nichts.",
            "holoweg", titelz("DER PASS-SCHMIED", "Triff ISB-Agent Vell.")]),
        stationen=[
            ("spur", "Ein ISB-Signal in der Gasse.", "sz_sith2_vell", [
                "wann sicht", "holo ImpOfficer|ImpCommander", "kamera holo nah",
                "sag holo als Agent Vell | Der Faelscher heisst Kaddo. Frueher CT-sieben-irgendwas. Er hat sich den Chip selbst rausgeschnitten.",
                "sag holo als Agent Vell | Ein nervoeser Informant weiss, wo er arbeitet. Bring ihn zum Reden.", "holoweg",
                titelz("EINSATZ", "Der Informant.")]),
            ("zeuge", "Der Informant. Er zittert. #Rodian|Gran|human_merc_key", "sz_sith2_info", [
                "wann sicht", "kamera fig nah",
                "sag fig als Informant | Ich sag alles! Kaddo arbeitet hinter dem Kraftwerk. Aber... der Agent. Vell. Er war schon gestern dort. Allein.",
                titelz("EINSATZ", "Zur Werkstatt hinter dem Kraftwerk.")]),
            ("kampf", "Schlaeger bewachen die Werkstatt. Jemand hat sie bezahlt.", None, None),
            ("gefangener", "Kaddo, der Faelscher. Gefesselt. Von Vell. #human_merc_key|Merchant", "sz_sith2_kaddo", [
                "wann sicht", "kamera fig nah",
                "sag fig als Kaddo | Vell will meine Liste. Alle Jedi, denen ich Paesse gemacht habe. Er verkauft sie. An Crimson Dawn.",
                titelz("EINSATZ", "Vell.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera e_vell totale", "blende auf 0.8",
                   "sag e_vell als Agent Vell | Ah. Der Hund des Imperators. Die Liste ist mehr wert als mein Gehalt in zehn Jahren.",
                   titelz("EINSATZ", "Vell hat das Imperium verraten.")],
        konfront=("Ich teile mit dir. Halbe Liste, halbe Credits. Niemand muss es wissen.", ["(Klinge zuenden.)", "Der Imperator weiss es schon."]),
        entscheidung=("(Vell liegt am Boden. Kaddo, der Faelscher, sieht dich an.) Er hat die Liste. Und Kaddo kann noch hundert Paesse machen.", [
            ("(Vell und Kaddo dem ISB uebergeben.)", "wert sith2_wahl =1; moral -2; abgang"),
            ("(Kaddo fuer dich arbeiten lassen. Vell verschwindet.)", "wert sith2_wahl =2; moral -3; stirbt e_vell"),
        ], "Vell ist besiegt. Entscheide."),
        epilog=("Sidious meldet sich.", epi("sith2", "dunkel", [
            "blende schwarz 0.6", f"holo {SIDIOUS}", "kamera holo nah", "blende auf 1",
            "nur wert sith2_wahl 1 | sag holo als Darth Sidious | Der ISB hat seine Liste. Und einen Verraeter weniger. Ordnung ist eine Waffe.",
            "nur wert sith2_wahl 2 | sag holo als Darth Sidious | Ein eigener Faelscher. Du baust dir ein Netz. Ich sehe es. Noch erlaube ich es.",
            "sag holo als Darth Sidious | Auf Nar Shaddaa wird eine Jedi versteigert. Crimson Dawn bietet mit. Sie darf nicht in Mauls Haende fallen.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Der Pass-Schmied ist gefunden. Naechster Auftrag: Nar Shaddaa (ow_mission sith3).")])

# v2.47 (Joel 16.12.): Nar Shaddaa was too narrow (cliffs, NPCs fell). New map: the arena of Mos Eisley (flat pit).
# The Jedi can be turned to the dark side in a dialogue: then she is your apprentice (wert schueler 1, Sith Eradicator).
ILA_JEDI = "~kotor+jedi|~jedi+kotor|~oldrep+jedi|md_jed5|md_jed3|JediF|Jedi"
GEFALLENE = "md_jed4|md_jed9|md_jed1|Jedi|JediF"
GEFALLENE2 = "md_jed6|md_jed2|Jedi2|JediF"
mission("sith3", "JKG_Mos_Eisley_Arena", "Die Grube von Mos Eisley", "e_trand", "Trandoshan",
        "Sklavenhaendler Garsk", "Trandoshan|Weequay", "bande", kapitel=K, hp=1200,
        extra_quest=[f"figur j_ila {ILA_JEDI} JKG_Mos_Eisley_Arena wache keine ab 1 bis 3 einzig bei 1250 0 24 180 heisst Ila Shen"],
        entsch_fig="j_ila",
        intro=("Tatooine: In der Arena von Mos Eisley versteigert ein Trandoshaner eine Jedi. Sie darf nicht an Crimson Dawn gehen.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            f"holo {SIDIOUS}", "kamera holo nah",
            "sag holo als Darth Sidious | Eine Jedi. Ein Kind des Tempels, zehn Jahre auf der Flucht. Ein Trandoshaner hat sie gefangen und verkauft sie heute in Mos Eisley.",
            "kamera spieler nah", "sag spieler als Du | Soll ich sie toeten, Meister?",
            "kamera holo nah", "sag holo als Darth Sidious | Was du mit ihr tust, zeigt mir, was du bist. Nur eines nicht: Crimson Dawn darf sie nicht bekommen.",
            "holoweg",
            "nur wert sith2_wahl 2 | sag spieler als Kaddo | (Funk) Ich hab dir einen Bieterpass gemacht. Du heisst heute Dorran Vex. Waffenhaendler.",
            "kamera spieler fahrt 4",
            titelz("DIE GRUBE VON MOS EISLEY", "Komm an den Leuten von Garsk vorbei.")]),
        stationen=[
            ("kontrolle", "Garsks Leute am Eingang der Grube. Nur Bieter. #Trandoshan|Weequay @", "sz_sith3_tuer", [
                "wann sicht", "kamera fig nah",
                "sag fig als Tuersteher | Bieterpass? Ohne Pass bist du heute Ware, nicht Kaeufer.",
                "nur wert sith2_wahl 2 | sag fig als Tuersteher | Dorran Vex. Waffenhaendler. Gut. Rein mit dir.",
                titelz("EINSATZ", "Rein, so oder so.")]),
            ("spur", "Ein Hologramm-Projektor am Rand der Grube. Crimson Dawn. @", "sz_sith3_maul", [
                "wann sicht", "holo md_mando_maul3|md_mando_maul2", "kamera holo nah",
                "sag holo als Ein Bieter von Crimson Dawn | Hunderttausend fuer die Jedi. Und jeder, der hoeher bietet, wird nicht alt.",
                "kamera spieler nah", "sag spieler als Du | Diese Stimme. Maul. Er lebt. Der Imperator wird das wissen wollen.",
                "holoweg", titelz("EINSATZ", "Weiter zur Buehne.")]),
            ("zeuge", "Ein Bieter, der seinen Platz nicht verlassen will. #Rodian|Gran @", "sz_sith3_bieter", [
                "wann sicht", "kamera fig nah",
                "sag fig als Ein Bieter | Die Jedi? Sie hat sich nicht gewehrt, als sie sie reingebracht haben. Nur geschaut. Als ob sie auf etwas wartet.",
                "kamera spieler nah", "sag spieler als Du | Auf jemanden, der sie holt. Oder auf jemanden, der sie bricht.",
                titelz("EINSATZ", "Crimson Dawn will die Ware vor dem Ende der Auktion.")]),
            ("hinterhalt", "Crimson-Dawn-Agenten! Sie wollen die Jedi, bevor der Hammer faellt. #human_merc|dev_merc|Weequay", None, None),
            ("kampf", "Garsks Jaeger bewachen den Kaefig. #Trandoshan|Weequay", None, None),
            ("halten", "Die Menge tobt. Garsk laesst seine Leute los. #Weequay|Trandoshan|human_merc", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera e_trand totale", "blende auf 0.8",
                   "sag e_trand als Garsk | Hssss. Das Imperium bietet nicht. Das Imperium nimmt. Garsk mag das nicht.",
                   "kamera j_ila nah",
                   "sag j_ila als Ila Shen | (In Ketten, leise) Noch ein Kaeufer. Diesmal in Schwarz.",
                   titelz("EINSATZ", "Besiege Garsk.")],
        konfront=("Die Jedi bringt Garsk mehr als dein Kopf. Aber dein Kopf ist auch was wert.", ["(Klinge zuenden.)", "Die Auktion ist beendet."]),
        entscheidung=("", [], "Garsk ist besiegt. Sprich mit der Jedi."),
        extra_dialog=[
            "dialog figur j_ila",
            "knoten start",
            "text (Die Jedi sieht dich an und schweigt.)",
            "antwort ende | (Gehen.)",
            "",
            "knoten ziel3",
            "text (Ila Shen kniet in Ketten. Ihre Augen brennen.) Tu es, Sith. Mach es kurz. Oder bist du gekommen, um mich zu verkaufen wie er?",
            "antwort v1 | Ich bin gekommen, um dir etwas zu zeigen. Deinen Zorn.",
            "antwort ende | (Dem Imperium uebergeben.) Du gehoerst dem Imperator. | wert sith3_wahl =1; moral -3; abgang; quest rm_sith3 4",
            "antwort ende | (Gehen lassen.) Lauf. Bevor ich es mir anders ueberlege. | wert sith3_wahl =4; moral 3; abgang; quest rm_sith3 4",
            "",
            "knoten v1",
            "text Zorn? Ein Jedi kennt keinen Zorn. Es gibt... es gibt Frieden. (Ihre Stimme zittert.)",
            "antwort v2 | Frieden? Dein Meister ist im Tempel gestorben. Wo war dein Frieden in dieser Nacht?",
            "antwort v2 | Der Kodex hat dich in diese Ketten gebracht. Nicht ich.",
            "antwort fehl | (Zoegern.) Vielleicht hast du recht.",
            "",
            "knoten v2",
            "text (Ihre Stimme bricht.) Meister Toran hat gesagt, ich soll laufen. Ich bin gelaufen. Zehn Jahre lang. Und keiner ist gekommen. Keiner.",
            "antwort v3 | Und wohin hat dich das Laufen gebracht? Auf einen Auktionsblock.",
            "antwort v3 | Die Jedi haben dich verlassen. Ich bin gekommen.",
            "antwort fehl | (Mitleid.) Es war nicht deine Schuld. | moral 1",
            "",
            "knoten v3",
            "text (Hinter ihr stoehnt Garsk am Boden.) Was willst du von mir?",
            "antwort v4 | (Ihr dein Lichtschwert reichen.) Er hat dich verkauft wie Vieh. Nimm dir, was dir zusteht. | stirbt e_trand",
            "antwort fehl | Nichts. Komm einfach mit mir.",
            "",
            "knoten v4",
            "text (Sie nimmt die Klinge. Sie zittert. Dann ein Hieb, und Garsk ist still. Als sie aufsieht, ist kein Frieden mehr in ihren Augen.) ... Was bin ich jetzt?",
            "antwort ende | Meine Schuelerin. | wert sith3_wahl =3; moral -4; schueler weihe; quest rm_sith3 4",
            "antwort ende | Eine Waffe. Meine. | wert sith3_wahl =3; moral -5; schueler weihe; quest rm_sith3 4",
            "",
            "knoten fehl",
            "text (Etwas in ihr schliesst sich wieder.) Nein. Ich bin eine Jedi. Und du wirst mich nicht brechen.",
            "antwort ende | (Dem Imperium uebergeben.) Dann bricht dich das Imperium. | wert sith3_wahl =1; moral -3; abgang; quest rm_sith3 4",
            "antwort ende | (Gehen lassen.) Dann lauf weiter, Jedi. | wert sith3_wahl =4; moral 3; abgang; quest rm_sith3 4",
            "antwort ende | Dann stirbst du als Jedi. | wert sith3_wahl =5; moral -4; stirbt j_ila; quest rm_sith3 4",
        ],
        epilog=("Epilog.", epi("sith3", "dunkel", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "nur wert sith3_wahl 1 | sag spieler als Du | Die Jedi gehoert dem Imperium. Maul hat nichts bekommen.",
            "nur wert sith3_wahl 3 | sag spieler als Ila Shen | (Sie traegt jetzt schwarze Ruestung. Die Klinge brennt rot.) Meister. Wohin gehen wir?",
            "nur wert sith3_wahl 3 | kamera spieler nah",
            "nur wert sith3_wahl 3 | sag spieler als Du | Dahin, wo der Imperator nicht hinsieht.",
            "nur wert sith3_wahl 4 | sag spieler als Du | Sie ist fort. Niemand wird je erfahren, dass ich sie laufen liess. Hoffentlich.",
            "nur wert sith3_wahl 5 | sag spieler als Du | Eine Jedi weniger. Und Maul geht leer aus.",
            f"holo {VADER}", "kamera holo nah",
            "nur wert sith3_wahl 4 | sag holo als Darth Vader | Die Jedi ist entkommen. Erklaer mir das. Persoenlich.",
            "sag holo als Darth Vader | Melde dich an Bord der Devastator. Ich werde dich pruefen. Sofort.",
            "holoweg", "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Die Auktion ist vorbei. Vader ruft dich auf die Devastator (ow_mission sith4).")])

# v2.47 (Joel 16.12.): Vader tests you longer, wave after wave (security droids, purge troopers, stormtroopers,
# inquisitors, fallen Jedi), then himself. Not on Mustafar: aboard his Star Destroyer (map mp_Imp_Exec: hangar,
# long corridors, bridge). Lore: the Devastator was Vader's flagship in the age of the Empire.
mission("sith4", "mp_Imp_Exec", "Vaders Pruefung", "e_vader", VADER,
        "Darth Vader", PURGE, "imperium", kapitel=K, hp=3000,
        intro=("Die Devastator: Vader prueft dich persoenlich. Vom Hangar bis zur Bruecke.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "nur wert schueler 1 | befehl schueler nah",
            "kamera spieler nah",
            "sag spieler als Du | Die Devastator. Vaders Schiff. Wer hier ankommt, um zu dienen, geht selten wieder.",
            "nur wert schueler 1 | sag spieler als Ila Shen | Er wird mich spueren, Meister. Er wird wissen, was ich war.",
            "nur wert schueler 1 | sag spieler als Du | Dann soll er sehen, was du jetzt bist.",
            "sag spieler als Darth Vader | (Ueber Lautsprecher, ein schwerer Atem) Komm zur Bruecke. Wenn du kannst.",
            "kamera spieler fahrt 4",
            titelz("VADERS PRUEFUNG", "Der Weg zur Bruecke. Vader schickt dir alles entgegen, was er hat.")]),
        stationen=[
            ("kontrolle", "Sicherheitsdroiden am Hangartor. Sie scannen dich. #NRSD|NRSD_RED|stofficer|stormtrooper @", "sz_sith4_droide", [
                "wann sicht", "kamera fig nah",
                "sag fig als Sicherheitsdroide | Identitaet unbekannt. Lord Vader hat angeordnet: kein Durchgang. Mit Gewalt, wenn noetig. Ich hoffe, es ist noetig.",
                titelz("EINSATZ", "Die erste Pruefung.")]),
            ("kampf", "Purge Trooper. Vader sieht zu. Irgendwo. #purge_trooper|purge_trooper_hammer @", "sz_sith4_uebung", [
                "wann start", "kamera spieler nah",
                "sag spieler als Darth Vader | (Ueber Lautsprecher) Zeig mir, warum der Imperator dich bevorzugt.",
                titelz("EINSATZ", "Besiege die Purge Trooper.")]),
            ("halten", "Sturmtruppen stuermen den Hangar. #stormtrooper|ST_shock|ST_Officer", None, None),
            ("hinterhalt", "Inquisitoren im Gang. Sie wollen sehen, ob du es wert bist. #md_9thsister|md_8thbrother|Reborn @", "sz_sith4_inq", [
                "wann start", "kamera spieler nah",
                "sag spieler als Eine Inquisitorin | Vader schickt uns, um dich zu messen. Mach es uns nicht zu leicht.",
                titelz("EINSATZ", "Die Inquisitoren.")]),
            ("kampf", "Gebrochene Jedi. Vader hat sie zu Dienern gemacht. Ihre Klingen brennen rot. #!" + GEFALLENE + " @", "sz_sith4_gefallen", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Du | Jedi. Oder was von ihnen uebrig ist. Er hat sie gebrochen. Wie er mich brechen will.",
                "nur wert schueler 1 | sag spieler als Ila Shen | So waere ich geworden. Ohne Euch.",
                titelz("EINSATZ", "Die Gefallenen.")]),
            ("halten", "Verstaerkung im Hauptgang. Sie kommen von beiden Seiten. #stormtrooper|ST_shock|purge_trooper", None, None),
            ("hinterhalt", "Noch mehr Gefallene. Sie warten im Dunkeln. #!" + GEFALLENE2, None, None),
            ("kampf", "Der Grossinquisitor vor der Bruecke. #md_inquisitor_rebels|purge_trooper @", "sz_sith4_gi", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Der Grossinquisitor | Lord Vader hat mir aufgetragen, dich aufzuhalten. Ich gestehe, ich hoffe, dass ich es kann.",
                titelz("EINSATZ", "Der letzte Waechter vor der Bruecke.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera e_vader totale", "blende auf 0.8",
                   "sag e_vader als Darth Vader | Du hast Korriban ueberlebt. Tatooine ueberlebt. Mein Schiff ueberlebt. Ueberlebe mich.",
                   "nur wert schueler 1 | sag e_vader als Darth Vader | Und die Jedi an deiner Seite. Ich spuere ihren Fall. Frisch. Wie eine offene Wunde.",
                   titelz("EINSATZ", "Vader.")],
        konfront=("Zeig mir deine Wut.", ["(Klinge zuenden.)", "Wie Ihr wuenscht, Lord Vader."]),
        entscheidung=("(Vader senkt die Klinge, unberuehrt. Du kniest.) Genug. Der Fuenfte Bruder. Was ist mit ihm geschehen?", [
            ("(Wahrheit.)", "wert sith4_wahl =1"),
            ("(Luege.) Er ist auf Korriban gestorben.", "wert sith4_wahl =2; moral -1"),
        ], "Vader will wissen, was mit dem Fuenften Bruder geschah."),
        epilog=("Vader spricht.", epi("sith4", "dunkel", [
            "blende schwarz 0.6", "kamera e_vader nah", "blende auf 1",
            "nur wert sith1_grau 2 | nur wert sith4_wahl 1 | sag e_vader als Darth Vader | Er dient dir. Hinter dem Ruecken des Imperators. Mutig. Oder dumm.",
            "nur wert sith1_grau 2 | nur wert sith4_wahl 2 | sag e_vader als Darth Vader | Du luegst. Ich spuere ihn in deiner Naehe. Wir werden sehen, wem er dient.",
            "nur nicht wert sith1_grau 2 | sag e_vader als Darth Vader | Gut. Ein Verraeter weniger.",
            "nur wert schueler 1 | sag e_vader als Darth Vader | Deine Schuelerin. Der Imperator duldet nur zwei. Merk dir das, bevor du ihr zu viel beibringst.",
            "sag e_vader als Darth Vader | Der Holocron fluestert dir. Ich hoere es. Er will nach Malachor. Geh. Und bring dem Imperator, was dort liegt.",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Vader hat dich geprueft. Naechster Auftrag: Malachor (ow_mission sith5).")])

mission("sith5", "duel_malachor_trayus_academy", "Das Fluestern von Malachor", "e_riv", "md_7thsister|md_9thsister|md_inquisitor_rebels",
        "Die Siebte Schwester", "md_7thsister|purge_trooper|stormtrooper", "imperium", kapitel=K, hp=2200,
        intro=("Malachor: Folge dem Fluestern des Holocrons in den Sith-Tempel.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Ein Fluestern | Endlich. Du hast mich bis hierher getragen. Das Schloss ist nah.",
            "nur wert schueler 1 | befehl schueler nah",
            "sag spieler als Du | Malachor. Ein Friedhof von Jedi und Sith.",
            "nur wert schueler 1 | sag spieler als Ila Shen | Hier riecht die Macht nach Asche, Meister.",
            "nur wert sith1_grau 2 | sag spieler als Der Fuenfte Bruder | (Funk) Ich bin hier. Die Siebte Schwester auch. Sie hat Befehl, dich zu ueberwachen. Oder Schlimmeres.",
            "kamera spieler fahrt 4",
            titelz("DAS FLUESTERN VON MALACHOR", "Steig in den Tempel hinab.")]),
        stationen=[
            ("spur", "Versteinerte Krieger. Jedi und Sith, Seite an Seite erstarrt. @", "sz_sith5_stein", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Ein Fluestern | Sie kamen alle wegen mir. Keiner ist gegangen.",
                titelz("EINSATZ", "Tiefer.")]),
            ("kampf", "Purge Trooper der Siebten Schwester. Sie sollen dich aufhalten.", None, None),
            ("terminal", "Der Altar. Setze den Holocron ein. Benutzen halten. @", "sz_sith5_altar", [
                "wann fertig", "blende schwarz 0.3", "kamera spieler hoch", "blende auf 0.6",
                "sag spieler als Ein Fluestern | Ja. JA. Jetzt bin ich ganz. Und du... du kannst alles haben.",
                titelz("EINSATZ", "Jemand steht zwischen dir und dem Ausgang.")]),
            ("hinterhalt", "Spaeherdroiden der Inquisition. Sie haben alles gesehen.", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera e_riv totale", "blende auf 0.8",
                   "sag e_riv als Die Siebte Schwester | Der Imperator hat geahnt, dass du den Holocron behalten willst. Ich bringe ihn ihm. Mit oder ohne dich.",
                   "nur wert sith1_grau 2 | sag spieler als Der Fuenfte Bruder | (Er tritt neben dich, die Klinge gezogen.) Nicht heute, Schwester.",
                   titelz("EINSATZ", "Die Siebte Schwester.")],
        konfront=("Gib ihn mir. Er gehoert dem Imperator. Wie du.", ["(Klinge zuenden.)", "Niemand gehoert irgendwem."]),
        entscheidung=("(Die Siebte Schwester flieht. Der Holocron in deiner Hand gluet und fluestert, so laut wie noch nie.)", [
            ("(Dem Imperator bringen.) Mein Meister soll ihn haben.", "wert sith5_wahl =1; moral -3; abgang"),
            ("(Behalten.) Er hat zu mir gesprochen. Nur zu mir.", "wert sith5_wahl =2; moral -5; abgang"),
            ("(Zerstoeren.) Niemand soll so wieder verfuehrt werden.", "wert sith5_wahl =3; moral 3; abgang"),
        ], "Die Schwester ist geflohen. Was tust du mit dem Holocron?"),
        epilog=("Epilog.", epi("sith5", "dunkel", [
            "blende schwarz 0.6", f"holo {SIDIOUS}", "kamera holo nah", "blende auf 1",
            "nur wert sith5_wahl 1 | sag holo als Darth Sidious | Treue. Am Ende doch. Erhebe dich. Du bist mehr als ein Inquisitor. Du bist meine Hand.",
            "nur wert sith5_wahl 2 | sag holo als Darth Sidious | Du hast ihn behalten. Ich habe nichts anderes erwartet. Jeder Sith will mehr. Ich werde dich beobachten.",
            "nur wert sith5_wahl 3 | sag holo als Darth Sidious | Du hast... ihn zerstoert? Interessant. Vielleicht ist noch Licht in dir. Das laesst sich aendern.",
            "holoweg", "kamera spieler fahrt 5"])),
        ende=[("dunkel", "Kampagne Sith (Imperium) abgeschlossen. Das Fluestern ist verstummt. Oder nicht.")])

# =====================================================================================
# v2.48 (Joel 17.12.): DEINE SCHUELERIN - 3 Missionen ueber das Holonetz (Ila meldet Spuren)
# =====================================================================================
K = "Deine Schuelerin"
ROYAL = "~royal|md_royalguard|royalguard|ImpCommander|stormtrooper"
mission("schueler1", "jedhacity", "Der alte Meister", "s_toren", "~kotor+jedi|md_jedimaster3_jt|md_jedimaster5_jt|md_jed15|Jedi",
        "Meister Toren", PURGE, "imperium", kapitel=K, hp=1800,
        intro=("Jedha: Ilas alter Meister versteckt sich unter den Pilgern. Die Purge Trooper sind schon da.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "befehl schueler nah",
            "kamera spieler nah",
            "sag spieler als Ila Shen | Er ist hier, Meister. Toren. Ich spuere ihn, wie frueher, wenn er mich im Tempel gesucht hat.",
            "sag spieler als Du | Dann finden wir ihn. Vor den Purge Troopern.",
            "sag spieler als Ila Shen | Und dann?",
            "kamera spieler fahrt 4",
            titelz("DER ALTE MEISTER", "Finde Toren in der heiligen Stadt.")]),
        stationen=[
            ("spur", "Eine Pilgerin hat einen alten Mann gesehen, der Kinder segnet. Ohne Haende zu benutzen. @", "sz_schueler1_spur", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Ila Shen | Das ist er. Er konnte nie still sein, wenn jemand Hilfe brauchte.",
                titelz("EINSATZ", "Folge der Spur.")]),
            ("kampf", "Purge Trooper durchkaemmen die Gassen. #" + PURGE, None, None),
            ("hinterhalt", "Ein Purge-Kommando hat den Platz abgeriegelt. #purge_trooper_comm|purge_trooper", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_toren totale", "blende auf 0.8",
                   "sag s_toren als Meister Toren | Ila. Ich habe gespuert, dass du kommst. Und was aus dir geworden ist.",
                   "sag spieler als Ila Shen | Dann wisst Ihr auch, warum ich hier bin.",
                   titelz("EINSATZ", "Meister Toren.")],
        konfront=("Du hast sie mir genommen. Ich werde sie nicht kampflos hergeben.", ["(Klinge zuenden.)", "Sie hat gewaehlt, Jedi."]),
        entscheidung=("(Toren kniet. Ila steht neben dir, die rote Klinge gezogen, und sieht dich an.)", [
            ("(Zu Ila) Er gehoert dir.", "wert schueler1_wahl =1; schueler treueplus 3; schueler lichtplus -3; moral -3; stirbt s_toren"),
            ("(Verschonen.) Geh, alter Mann. Versteck dich gut.", "wert schueler1_wahl =2; schueler lichtplus 2; moral 2; abgang"),
            ("(Selbst toeten.)", "wert schueler1_wahl =3; schueler treueplus -1; moral -3; stirbt s_toren"),
        ], "Toren kniet besiegt. Entscheide, was mit ihm geschieht."),
        epilog=("Ila spricht.", epi("schueler1", "dunkel", [
            "blende schwarz 0.6", "kamera spieler nah", "blende auf 1",
            "nur wert schueler1_wahl 1 | sag spieler als Ila Shen | Er hat nicht einmal die Klinge gehoben. Er hat mich nur angesehen. (Pause.) Es ist still in mir. Endlich.",
            "nur wert schueler1_wahl 2 | sag spieler als Ila Shen | Ihr habt ihn gehen lassen. Warum? (Sie sieht ihm lange nach.)",
            "nur wert schueler1_wahl 3 | sag spieler als Ila Shen | Das war MEIN Meister. Meine Rechnung. (Sie wendet sich ab.)",
            "befehl wert schueler_missionen =1",
            "sag spieler als Du | Zurueck ins Versteck. Wir haben zu tun.",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Mission erledigt. Neu im Versteck: Lektion 2 (Wuergen). Ilas naechste Spur kommt ueber das Holonetz.")])

mission("schueler2", "mp/ffa_ilum", "Die blutende Ader", "s_rival", "md_8thbrother|md_inquisitor_rebels|inquisitor|Reborn",
        "Der Achte Bruder", STURM, "imperium", kapitel=K, hp=2000,
        intro=("Ilum: Ila braucht einen eigenen Kyber-Kristall, um ihn bluten zu lassen. Ein Inquisitor will ihn zuerst.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "befehl schueler nah",
            "kamera spieler nah",
            "sag spieler als Ila Shen | Mein Kristall ist noch blau, Meister. Unter der roten Farbe singt er immer noch. Ich will einen, der mir gehoert.",
            "sag spieler als Du | Dann holen wir dir einen. Und du laesst ihn bluten.",
            "kamera spieler fahrt 4",
            titelz("DIE BLUTENDE ADER", "Finde die Kristall-Ader im Eis.")]),
        stationen=[
            ("spur", "Frische Stiefelspuren im Schnee. Sturmtruppen. Sie sind vor euch hier. @", "sz_schueler2_spur", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Ila Shen | Das Imperium baut hier Kristalle ab. Fuer etwas Grosses. Ich spuere, wie sie schreien.",
                titelz("EINSATZ", "Folge den Spuren.")]),
            ("kampf", "Ein Bergbau-Trupp des Imperiums. #" + STURM, None, None),
            ("terminal", "Die Ader. Ila kniet davor. Benutzen halten, waehrend sie den Kristall loest. @", "sz_schueler2_ader", [
                "wann fertig", "kamera spieler nah",
                "sag spieler als Ila Shen | Da. Er ruft mich. (Sie schliesst die Hand.) Er ist meiner.",
                titelz("EINSATZ", "Jemand hat euch beobachtet.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_rival totale", "blende auf 0.8",
                   "sag s_rival als Der Achte Bruder | Ein Kristall, gestohlen aus kaiserlichem Besitz. Und eine Schuelerin, von der der Imperator nichts weiss. Interessant.",
                   titelz("EINSATZ", "Der Achte Bruder.")],
        konfront=("Gib mir den Kristall, und ich vergesse, was ich gesehen habe.", ["(Klinge zuenden.)", "Du vergisst es ohnehin. Fuer immer."]),
        entscheidung=("(Der Achte Bruder kniet. Ila haelt den Kristall in der Faust. Er glueht schon rot an den Raendern.)", [
            ("(Zu Ila) Er gehoert dir. Lass ihn bluten.", "wert schueler2_wahl =1; schueler treueplus 2; moral -1; stirbt s_rival"),
            ("Gib ihn mir. Du bekommst einen, wenn du ihn verdienst.", "wert schueler2_wahl =2; schueler treueplus -2; moral -1; stirbt s_rival"),
            ("(Den Bruder laufen lassen.) Erzaehl es dem Imperator. Ich warte.", "wert schueler2_wahl =3; wert schueler_verraten =1; moral -1; abgang"),
        ], "Der Achte Bruder ist besiegt. Wer bekommt den Kristall?"),
        epilog=("Ila spricht.", epi("schueler2", "dunkel", [
            "blende schwarz 0.6", "kamera spieler nah", "blende auf 1",
            "nur wert schueler2_wahl 1 | sag spieler als Ila Shen | (Ihre Klinge zuendet. Tiefrot.) Er singt nicht mehr. Er schreit. Wie ich.",
            "nur wert schueler2_wahl 2 | sag spieler als Ila Shen | (Sie gibt ihn dir. Langsam.) Wie Ihr wuenscht. Meister.",
            "nur wert schueler2_wahl 3 | sag spieler als Ila Shen | Er wird reden. Der Imperator wird es wissen. Warum habt Ihr das getan?",
            "befehl wert schueler_missionen =4",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Mission erledigt. Ilas Klinge blutet jetzt aus eigenem Kristall. Naechste Spur ueber das Holonetz: Murkhana.")])

# =====================================================================================
# v2.50 (Joel 17.12., Lore-Pruefung + Begleiter-Design): Ila Shen, etwa 9 BBY. Offiziell Kandidatin des Inquisitoriums
# (gefaelschte Akte), gerufen ueber einen verschluesselten Unterraumkanal des Inquisitoriums (das ISB hoert alles andere
# mit). Ihre Eradicator-Ruestung ist eine geborgene Sith-Reliquie mit Tarn-Abzeichen. Hoechstens 4 Gegner gleichzeitig,
# benannte Figuren hoechstens einmal. Reihenfolge (wert schueler_missionen danach):
# schueler1 (1) -> schueler4 Works (2) -> schuelere1 Echo (3) -> schueler2 Ilum (4) -> schueler5 Murkhana (5)
# -> schuelere2 Rivalitaet (6) -> schueler6 Firrhana (7) -> schueler7 Ziost (8) -> schueler8 Nur (9) -> schueler3 Blick (10)
# Karten: Ersatzkarten aus Joels Ordner, wo es den Ort nicht gibt (im Text ehrlich als Schauplatz benannt).
# =====================================================================================
K = "Deine Schuelerin"
SEKDROIDE = "NRSD|NRSD_RED|NRSD_blue"
SOELDNER = "human_merc|human_merc_key|Rodian|Weequay"
ISBTRUPP = "ST_Officer|stormtrooper|NRSD"
SITHDROIDE = "mark2|mark1|NRSD_RED"
ELITE = "ST_shock|stormtrooper"

mission("schueler4", "impfact", "Schatten in The Works", "s_archiv", "ImpWorker|Prisoner|human_merc",
        "Archivar Dolen Vesk", SOELDNER, "bande", kapitel=K, hp=500,
        intro=("Coruscant, The Works: Ein Archivar verkauft Inquisitoriums-Akten. Auch Ilas gefaelschte.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "befehl schueler nah",
            "kamera spieler nah",
            "sag spieler als Ila Shen | Meister. Ein Archivar namens Vesk handelt mit Akten des Inquisitoriums. Meine ist dabei. Die falsche.",
            "sag spieler als Du | Wer die falsche Akte kennt, kennt die echte. Er darf sie nicht weitergeben.",
            "sag spieler als Ila Shen | Er hat zwei Soeldner. Mehr kann er sich nicht leisten.",
            "kamera spieler fahrt 4",
            titelz("SCHATTEN IN THE WORKS", "Finde den Archivar in der Fabrik.")]),
        stationen=[
            ("spur", "Ein Datenstick im Kuehlwasser. Vesks Zeichen. @", "sz_schueler4_spur", [
                "wann sicht", "kamera spieler nah",
                "sag spieler als Ila Shen | Er war hier. Er hat Angst. Er laesst Dinge fallen.",
                titelz("EINSATZ", "Folge ihm tiefer in die Fabrik.")]),
            ("kampf", "Vesks Soeldner. Zwei Mann, gut bezahlt, schlecht gelaunt. #" + SOELDNER, None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_archiv totale", "blende auf 0.8",
                   "sag s_archiv als Archivar Dolen Vesk | Bitte! Ich habe nur kopiert, nicht gelesen! (Er sieht Ila.) ...Doch. Ich habe gelesen.",
                   titelz("EINSATZ", "Der Archivar.")],
        konfront=("Die Akten gehen an den Hoechstbietenden. Ihr koennt mitbieten.", ["(Klinge zuenden.)", "Wir bieten dein Leben."]),
        entscheidung=("(Vesk liegt am Boden. Die Akten blinken auf seinem Datapad. Ila wartet.)", [
            ("(Ihn hinrichten.) Niemand liest die Akte noch einmal.", "wert schueler4_wahl =1; schueler treueplus 2; moral -3; stirbt s_archiv"),
            ("(Ihn dem ISB uebergeben.) Soll das ISB sich mit ihm beschaeftigen. Die Akte loeschen wir vorher.", "wert schueler4_wahl =2; schueler lichtplus 1; moral -1; abgang"),
        ], "Vesk ist besiegt. Was geschieht mit ihm?"),
        epilog=("Ila spricht.", epi("schueler4", "dunkel", [
            "blende schwarz 0.6", "kamera spieler nah", "blende auf 1",
            "nur wert schueler4_wahl 1 | sag spieler als Ila Shen | Sauber. Keine Akte, kein Zeuge. So lehrt man es im Inquisitorium, oder?",
            "nur wert schueler4_wahl 2 | sag spieler als Ila Shen | Das ISB wird ihn ausquetschen. Er wird nichts Wahres mehr wissen. Klug, Meister.",
            "befehl wert schueler_missionen =2",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Ilas Tarnung haelt. Naechste Meldung ueber das Holonetz.")])

mission("schuelere1", "JKG_ImperialBase", "Echo der Umerziehung", "s_horch", "ST_Officer|ImpOfficer|stormtrooper",
        "Leutnant Varo Kess", SEKDROIDE, "imperium", kapitel=K + " (Treue 1)", duell=False,
        intro=("Ein Horchposten des Imperiums hat Ilas Signal aufgefangen. Sie hat heimlich alte Jedi gerufen.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Du | (Ein Holo-Mitschnitt, aufgefangen vom Horchposten.) \"...hier spricht Ila Shen. Wenn noch jemand vom Orden lebt...\"",
            "sag spieler als Du | Sie hat sie gerufen. Die Jedi. Ueber MEINEN Kanal.",
            "kamera spieler fahrt 4",
            titelz("ECHO DER UMERZIEHUNG", "Hol dir den Mitschnitt, bevor er das ISB erreicht.")]),
        stationen=[
            ("kampf", "Sicherheitsdroiden. Sie sind auf das Signal programmiert. #" + SEKDROIDE, None, None),
            ("terminal", "Die Aufzeichnung im Horchposten. Benutzen halten zum Loeschen. @", "sz_schuelere1_band", [
                "wann fertig", "befehl schueler nah", "kamera spieler nah",
                "sag spieler als Ila Shen | (Sie steht ploetzlich hinter dir.) Ihr habt es gehoert. (Pause.) Niemand hat geantwortet, Meister. Niemand.",
                titelz("EINSATZ", "Der Offizier hat eine Kopie.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_horch totale", "blende auf 0.8",
                   "sag s_horch als Leutnant Varo Kess | Eine Kandidatin des Inquisitoriums, die Jedi ruft. Das ISB wird mir einen Orden geben.",
                   titelz("EINSATZ", "Leutnant Kess.")],
        konfront=("Die Kopie geht in einer Stunde raus. Es sei denn, ihr macht mir ein Angebot.", []),
        entscheidung=("", [
            ("(Kess toeten. Dann zu Ila.) Du hast dich verraten. Noch einmal, und du stirbst.", "wert schuelere1_wahl =1; schueler treueplus -1; schueler lichtplus -2; moral -3; stirbt s_horch"),
            ("(Kess toeten. Dann zu Ila.) Ich verstehe es. Aber sie haben nicht geantwortet. Ich schon.", "wert schuelere1_wahl =2; schueler treueplus 3; schueler lichtplus 1; moral -2; stirbt s_horch"),
            ("(Kess laufen lassen.) Sende die Kopie an die Jedi statt ans ISB. Mal sehen, wer kommt.", "wert schuelere1_wahl =3; schueler treueplus 1; wert schueler_koeder =1; moral -1; abgang"),
        ], "Leutnant Kess hat eine Kopie."),
        epilog=("Ila spricht.", epi("schuelere1", "dunkel", [
            "blende schwarz 0.6", "befehl schueler nah", "kamera spieler nah", "blende auf 1",
            "nur wert schuelere1_wahl 1 | sag spieler als Ila Shen | (Sie senkt den Kopf.) Ja, Meister. Es wird nicht wieder geschehen.",
            "nur wert schuelere1_wahl 2 | sag spieler als Ila Shen | (Lange Stille.) Ihr habt geantwortet. (Leise.) Danke.",
            "nur wert schuelere1_wahl 3 | sag spieler als Ila Shen | Ein Koeder. Mit meiner Stimme. (Sie lacht freudlos.) Dann sollen sie kommen.",
            "befehl wert schueler_missionen =3",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Treue, Stufe 1: Ila weiss jetzt, wem sie gehoert. Neu im Versteck: Lektion 3 (Klingenform).")])

mission("schueler5", "byss_outpost", "Funkstille auf Murkhana", "s_isb", "ST_Officer|ImpOfficer|ImpCommander",
        "ISB-Agentin Maran Tyce", ISBTRUPP, "imperium", kapitel=K, hp=700,
        intro=("Murkhana (Schauplatz: ein Aussenposten im Regen): Eine ISB-Agentin wertet Inquisitoriums-Funk aus.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "befehl schueler nah", "kamera spieler nah",
            "sag spieler als Ila Shen | Agentin Tyce hat unseren Kanal entschluesselt. Halb. Noch eine Woche, und sie hat alles.",
            "sag spieler als Du | Dann bekommt sie keine Woche.",
            "kamera spieler fahrt 4",
            titelz("FUNKSTILLE AUF MURKHANA", "Finde die Funkstation der Agentin.")]),
        stationen=[
            ("kampf", "Ein ISB-Trupp mit Sicherheitsdroide. #" + ISBTRUPP, None, None),
            ("terminal", "Die Funkprotokolle. Benutzen halten, Ila kopiert sie. @", "sz_schueler5_log", [
                "wann fertig", "kamera spieler nah",
                "sag spieler als Ila Shen | Alles da. Unsere Rufe, ihre Notizen. (Sie zoegert.) Und Namen von Rebellenzellen. Sehr viele Namen.",
                titelz("EINSATZ", "Die Agentin.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_isb totale", "blende auf 0.8",
                   "sag s_isb als ISB-Agentin Maran Tyce | Inquisitoren, die ihren eigenen Kanal verstecken. Ich wusste, dass da etwas faul ist.",
                   titelz("EINSATZ", "Agentin Tyce.")],
        konfront=("Ihr toetet mich, und das ISB schickt zehn wie mich.", ["(Klinge zuenden.)", "Dann toeten wir zehn."]),
        entscheidung=("(Tyce kniet. Ila haelt die Protokolle. Sie sieht dich an.)", [
            ("(Tyce eliminieren und alles loeschen.)", "wert schueler5_wahl =1; schueler treueplus 1; moral -3; stirbt s_isb"),
            ("(Tyce eliminieren. Die Rebellen-Namen an die Rebellen schicken, als Warnung.)", "wert schueler5_wahl =2; schueler lichtplus 2; schueler treueplus 1; moral 1; stirbt s_isb"),
        ], "Agentin Tyce ist besiegt."),
        epilog=("Ila spricht.", epi("schueler5", "dunkel", [
            "blende schwarz 0.6", "kamera spieler nah", "blende auf 1",
            "nur wert schueler5_wahl 1 | sag spieler als Ila Shen | Funkstille. Wie es sein soll.",
            "nur wert schueler5_wahl 2 | sag spieler als Ila Shen | Ihr habt die Rebellen gewarnt. (Sie mustert dich.) Ich werde nicht fragen, warum.",
            "befehl wert schueler_missionen =5",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Der Kanal ist wieder sicher.")])

mission("schuelere2", "duel_coruscantlp", "Rivalitaet im Orden", "s_fuenf", "md_5thbrother|md_inquisitor_rebels|inquisitor",
        "Der Fuenfte Bruder", PURGE, "imperium", kapitel=K + " (Treue 2)", hp=2000,
        intro=("Ila sendet einen Notruf von einer Landeplattform. Der Fuenfte Bruder hat sie gestellt.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Ila Shen | (Notruf, verrauscht) Meister! Der Fuenfte Bruder. Er sagt, meine Akte riecht falsch. Er hat Purge Trooper dabei. Bitte.",
            "sag spieler als Du | Halt durch. Ich komme.",
            "befehl schueler nah",
            "kamera spieler fahrt 4",
            titelz("RIVALITAET IM ORDEN", "Erreiche die Landeplattform.")]),
        stationen=[
            ("kampf", "Purge Trooper riegeln die Plattform ab. #" + PURGE, None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_fuenf totale", "blende auf 0.8",
                   "sag s_fuenf als Der Fuenfte Bruder | Eine Kandidatin, die nirgends ausgebildet wurde. Ein Meister, der sie versteckt. Der Grossinquisitor wird das hoeren wollen.",
                   titelz("EINSATZ", "Der Fuenfte Bruder.")],
        konfront=("Tritt zur Seite. Sie gehoert dem Orden.", ["(Klinge zuenden.)", "Sie gehoert mir."]),
        entscheidung=("(Der Fuenfte Bruder kniet. Er wird leben, er ist zu wichtig. Aber wie verlaesst er diese Plattform?)", [
            ("(Ila) Gib ihm eine Narbe, die er nie vergisst.", "wert schuelere2_wahl =1; schueler treueplus 3; moral -2; abgang"),
            ("(Selbst) Sag deinem Grossinquisitor: Die Akte ist echt. Und jetzt geh.", "wert schuelere2_wahl =2; schueler treueplus 2; moral -1; abgang"),
            ("(Ihn demuetigen.) Knie, bis wir weg sind.", "wert schuelere2_wahl =3; schueler treueplus 1; moral -2; abgang"),
        ], "Der Fuenfte Bruder ist besiegt. Er muss leben."),
        epilog=("Ila spricht.", epi("schuelere2", "dunkel", [
            "blende schwarz 0.6", "befehl schueler nah", "kamera spieler nah", "blende auf 1",
            "sag spieler als Ila Shen | Ihr seid gekommen. Fuer mich. Gegen einen von ihnen.",
            "nur wert schuelere2_wahl 1 | sag spieler als Ila Shen | Er wird mich hassen. Gut. Dann weiss er, wer ich bin.",
            "nur wert schuelere2_wahl 2 | sag spieler als Ila Shen | Ihr luegt fuer mich. (Sie nickt langsam.) Das merke ich mir.",
            "befehl wert schueler_missionen =6",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Treue, Stufe 2: Ila weiss jetzt, dass du fuer sie kaempfst.")])

mission("schueler6", "duel_dantooine_enclave", "Asche von Firrhana", "s_jedi", "~kotor+jedi|md_jed15|md_jed9|Jedi",
        "Jedi-Ritter Aren Solus", SITHDROIDE, "bande", kapitel=K, hp=1800,
        intro=("Firrhana (Schauplatz: eine verfallene Jedi-Enklave): Ein Jedi-Ritter versteckt sich. Ein Kopfgeldjaeger hat ihn gesehen.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "befehl schueler nah", "kamera spieler nah",
            "sag spieler als Du | Diesmal nicht ich. Du. Dein erster Jedi. Allein.",
            "sag spieler als Ila Shen | (Ihre Hand an der Klinge zittert nicht.) Ich bin bereit.",
            "kamera spieler fahrt 4",
            titelz("ASCHE VON FIRRHANA", "Finde den Jedi in den Ruinen.")]),
        stationen=[
            ("gefangener", "Der Kopfgeldjaeger, der den Jedi verraten hat. Er will sein Geld. #Trandoshan|human_merc_key @", "sz_schueler6_zeuge", [
                "wann sicht", "kamera fig nah",
                "sag fig als Kopfgeldjaeger | Da drin. Der Jedi. Ich hab ihn zuerst gefunden, also krieg ich die Praemie, klar?",
                titelz("EINSATZ", "Der Zeuge hat alles gesehen.")]),
            ("kampf", "Alte Wachdroiden der Enklave. Sie schuetzen ihn noch. #" + SITHDROIDE, None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_jedi totale", "blende auf 0.8",
                   "sag s_jedi als Jedi-Ritter Aren Solus | Ila Shen. Ich habe dich im Tempel gesehen. Als Kind. Du hast Steine schweben lassen.",
                   "sag spieler als Ila Shen | Das Kind ist tot.",
                   titelz("EINSATZ", "Ila gegen den Jedi. Du greifst nur ein, wenn sie faellt.")],
        konfront=("Dann bring es zu Ende, wenn du kannst.", ["(Zuruecktreten. Ila kaempft, du sicherst.)", "(Gemeinsam angreifen.)"]),
        entscheidung=("(Der Jedi liegt sterbend im Staub. Er will noch etwas sagen. Der Kopfgeldjaeger sieht von der Tuer aus zu.)", [
            ("(Ihn sprechen lassen.)", "wert schueler6_wahl =1; schueler lichtplus 2; schueler treueplus -1; moral 1; stirbt s_jedi"),
            ("(Zu Ila) Beende es. Und dann den Zeugen.", "wert schueler6_wahl =2; schueler treueplus 3; schueler lichtplus -2; moral -4; stirbt s_jedi"),
        ], "Der Jedi ist besiegt."),
        epilog=("Ila spricht.", epi("schueler6", "dunkel", [
            "blende schwarz 0.6", "befehl schueler nah", "kamera spieler nah", "blende auf 1",
            "nur wert schueler6_wahl 1 | sag spieler als Ila Shen | Er sagte: \"Es ist nie zu spaet.\" (Pause.) Er hat sich geirrt. Oder?",
            "nur wert schueler6_wahl 2 | sag spieler als Ila Shen | Zwei. Der Jedi und der Zeuge. (Sie steckt die Klinge weg.) Es war leichter, als ich dachte.",
            "befehl wert schueler_missionen =7",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Ila hat ihren ersten Jedi besiegt.")])

mission("schueler7", "(x-sith)TEMPLE_v4", "Schrein von Ziost", "s_raeuber", "human_merc_key|Rodian|human_merc",
        "Grabraeuberin Sel Mardo", SITHDROIDE, "bande", kapitel=K, hp=800,
        intro=("Ziost (Schauplatz: ein Sith-Tempel): Eine Grabraeuberin hat einen Schrein geoeffnet. Etwas Altes ist wach.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "befehl schueler nah", "kamera spieler nah",
            "sag spieler als Ila Shen | Hier ist die Macht kalt, Meister. Kalt und hungrig. Die Ruestung, die ich trage, stammt aus so einem Ort.",
            "kamera spieler fahrt 4",
            titelz("SCHREIN VON ZIOST", "Finde den geoeffneten Schrein.")]),
        stationen=[
            ("kampf", "Sith-Waechterdroiden, aus tausendjaehrigem Schlaf geweckt. #" + SITHDROIDE, None, None),
            ("terminal", "Eine Inschrift im Schrein. Verbotenes Wissen. Benutzen halten. @", "sz_schueler7_schrift", [
                "wann fertig", "kamera spieler nah",
                "sag spieler als Ila Shen | Das ist eine Technik. Wie man einem Gegner die Kraft aus dem Leib zieht. (Sie sieht dich an.) Lasst Ihr mich lesen?",
                titelz("EINSATZ", "Die Grabraeuberin hat den Rest.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_raeuber totale", "blende auf 0.8",
                   "sag s_raeuber als Grabraeuberin Sel Mardo | Ich war zuerst hier! Das Holocron gehoert mir! ...Ihr seid keine Haendler, oder?",
                   titelz("EINSATZ", "Sel Mardo.")],
        konfront=("Bleibt weg! Ich weiss, wie man diese Droiden aufweckt!", ["(Klinge zuenden.)", "Zu spaet."]),
        entscheidung=("(Mardo flieht ohne das Holocron. Ila haelt es in den Haenden. Es fluestert.)", [
            ("(Das Wissen mit ihr teilen.) Lies. Wir lernen es zusammen.", "wert schueler7_wahl =1; schueler treueplus 3; schueler lichtplus -2; moral -2; abgang"),
            ("(Es behalten.) Das ist nichts fuer dich. Noch nicht.", "wert schueler7_wahl =2; schueler treueplus -1; moral -1; abgang"),
        ], "Das Holocron gehoert euch."),
        epilog=("Ila spricht.", epi("schueler7", "dunkel", [
            "blende schwarz 0.6", "befehl schueler nah", "kamera spieler nah", "blende auf 1",
            "nur wert schueler7_wahl 1 | sag spieler als Ila Shen | (Sie liest, lange.) Die Jedi haben das verbrannt, wo sie es fanden. Jetzt weiss ich, warum.",
            "nur wert schueler7_wahl 2 | sag spieler als Ila Shen | Noch nicht. (Sie wiederholt es leise.) Dann warte ich. Aber nicht ewig.",
            "befehl wert schueler_missionen =8",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Das Holocron von Ziost ist in deinem Besitz.")])

mission("schueler8", "mp_Imp_Exec", "Inspektion im Zentralhangar", "s_kurier", "rebel2|Prisoner|human_merc",
        "Kurierin des Verborgenen Pfads", "stormtrooper|ST_Officer", "bande", kapitel=K, hp=600,
        intro=("Nur (Schauplatz: ein Hangar der Flotte): Der Grossinquisitor inspiziert Ila. Eine Kurierin des Verborgenen Pfads ist an Bord.", [
            "blende schwarz 0.5", "holo md_inquisitor_rebels|inquisitor", "kamera holo nah", "blende auf 1.5",
            "sag holo als Der Grossinquisitor | Die Kandidatin Shen. Ich habe viel ueber sie gehoert. Heute will ich sie sehen. Bei der Arbeit.",
            "holoweg",
            "befehl schueler nah", "kamera spieler nah",
            "sag spieler als Ila Shen | Er beobachtet jeden Schritt. Wenn ich zoegere, sind wir beide tot.",
            "kamera spieler fahrt 4",
            titelz("INSPEKTION IM ZENTRALHANGAR", "Finde die Kurierin.")]),
        stationen=[
            ("kampf", "Die Begleiter der Kurierin, in Uniformen der Flotte. #stormtrooper|ST_Officer", None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_kurier totale", "blende auf 0.8",
                   "sag s_kurier als Kurierin | Keinen Schritt naeher! (Sie zieht einen Techniker vor sich, den Blaster an seiner Schlaefe.) Ich nehme ihn mit!",
                   "sag spieler als Ila Shen | (Leise) Meister... der Techniker...",
                   titelz("EINSATZ", "Die Kurierin hat eine Geisel.")],
        konfront=("Ein Schritt, und er stirbt!", ["(Angreifen.)", "(Ila ansehen.)"]),
        entscheidung=("(Die Kurierin ist besiegt. Die Geisel lebt noch. Ila hat einen Moment gezoegert. Der Grossinquisitor hat es gesehen.)", [
            ("(Den gnadenlosen Schlag befehlen.) Ila. Beide. Jetzt.", "wert schueler8_wahl =1; schueler treueplus -1; schueler lichtplus -2; wert gi_respekt =1; moral -4; stirbt s_kurier"),
            ("(Ihr Zoegern decken.) Ich habe ihr befohlen zu warten. Die Kurierin lebt, fuer das Verhoer.", "wert schueler8_wahl =2; schueler treueplus 3; schueler lichtplus 1; moral -1; abgang"),
        ], "Die Kurierin ist besiegt."),
        epilog=("Der Grossinquisitor.", epi("schueler8", "dunkel", [
            "blende schwarz 0.6", "holo md_inquisitor_rebels|inquisitor", "kamera holo nah", "blende auf 1",
            "nur wert schueler8_wahl 1 | sag holo als Der Grossinquisitor | Effizient. Die Kandidatin wird im Orden aufgenommen. Lord Vader wird zufrieden sein.",
            "nur wert schueler8_wahl 2 | sag holo als Der Grossinquisitor | Ein Verhoer. Wie umsichtig. (Er laechelt.) Ich werde es mir merken. Und sie auch.",
            "holoweg",
            "befehl schueler nah", "kamera spieler nah",
            "nur wert schueler8_wahl 2 | sag spieler als Ila Shen | Ihr habt fuer mich gelogen. Vor IHM. (Leise.) Ich gehe mit Euch, wohin Ihr wollt.",
            "nur wert schueler8_wahl 1 | sag spieler als Ila Shen | (Sie wischt sich das Blut von der Ruestung.) Bestanden. Meister.",
            "befehl wert schueler_missionen =9",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Die Inspektion ist vorbei. Bald ruft der Imperator.")])

mission("schueler3", "mp_ImpClass1_SD", "Blick des Imperators", "s_garde", ROYAL,
        "Rotgardist", ELITE, "imperium", kapitel=K + " (Treue 3)", hp=1600,
        intro=("An Bord der Devastator, kurz vor Lord Vaders Pruefung: Der Imperator meldet sich. Er weiss von Ila.", [
            "blende schwarz 0.5", f"holo {SIDIOUS}", "kamera holo nah", "blende auf 1.5",
            "sag holo als Darth Sidious | Eine Kandidatin des Inquisitoriums, die nie im Inquisitorium war. Wie ungewoehnlich.",
            "sag holo als Darth Sidious | Mein Gardist ist bei dir an Bord. Er wird mir berichten, was er sieht. Zeig ihm, wem sie gehoert.",
            "holoweg",
            "befehl schueler nah", "kamera spieler nah",
            "sag spieler als Ila Shen | Er weiss es. Natuerlich weiss er es. (Leise.) Meister. Was wird er sehen?",
            "kamera spieler fahrt 4",
            titelz("BLICK DES IMPERATORS", "Der Gardist wartet auf der Bruecke.")]),
        stationen=[
            ("kampf", "Elite-Sturmtruppen des Imperators. Zeugen. #" + ELITE, None, None),
        ],
        zielszene=["blende schwarz 0.4", "kamera s_garde totale", "blende auf 0.8",
                   "sag s_garde als Rotgardist | (Schweigt. Dann hebt er die Lanze.) Der Imperator sieht durch meine Augen.",
                   titelz("EINSATZ", "Der Rotgardist.")],
        konfront=("(Der Gardist sagt nichts mehr. Er greift an.)", ["(Kaempfen.)"]),
        entscheidung=("(Der Gardist kniet. Sein Komlink ist noch offen. Ila steht neben dir. Was sieht der Imperator?)", [
            ("(Inszenierter Schlag: Ila verstossen, vor dem Komlink.) Du bist nichts. Verschwinde. (Leise: Versteck. Warte auf mich.)", "wert schueler3_wahl =1; schueler treueplus 2; wert schueler_tarnung =1; moral -2; abgang"),
            ("(Gemeinsam die Zeugen toeten.) Dann soll er nichts sehen. Und wir zwei stuerzen die Sith.", "braucht wert schueler_treue 3; wert schueler3_wahl =2; wert schueler_pakt =1; schueler treueplus 4; moral -4; stirbt s_garde"),
            ("(Gemeinsam die Zeugen toeten.) Dann soll er nichts sehen. Und wir zwei stuerzen die Sith.", "braucht nicht wert schueler_treue 3; wert schueler3_wahl =4; moral -3; stirbt s_garde"),
            ("(Ila toeten.) Wie der Imperator es will.", "wert schueler3_wahl =3; moral -5; stirbt s_garde"),
        ], "Der Gardist ist besiegt."),
        epilog=("Der Imperator.", epi("schueler3", "dunkel", [
            "blende schwarz 0.6", "befehl schueler nah", "kamera spieler nah", "blende auf 1",
            "nur wert schueler3_wahl 1 | sag spieler als Ila Shen | (Ueber den verschluesselten Kanal, Stunden spaeter) Ich bin im Versteck. Er hat es geglaubt, Meister. Ich fast auch.",
            "nur wert schueler3_wahl 1 | befehl schueler versteck",
            "nur wert schueler3_wahl 2 | sag spieler als Ila Shen | (Sie nimmt deine Hand. Kurz. Fest.) Zwei. Wie es die Regel will. Nur nicht die zwei, die er meint.",
            "nur wert schueler3_wahl 4 | sag spieler als Ila Shen | Stuerzen? Mit Euch? (Sie tritt zurueck.) Nein. Ich gehe zu dem, der ohnehin gewinnt.",
            "nur wert schueler3_wahl 4 | befehl schueler weg; wert schueler =0; wert schueler_sidious =1",
            "nur wert schueler3_wahl 3 | sag spieler als Ila Shen | (Sie sieht dich an. Sie versteht.) Meister... nein...",
            "nur wert schueler3_wahl 3 | blende schwarz 1",
            "nur wert schueler3_wahl 3 | befehl schueler toeten",
            "nur wert schueler3_wahl 3 | blende auf 1",
            f"nur wert schueler3_wahl 3 | holo {SIDIOUS}",
            "nur wert schueler3_wahl 3 | sag holo als Darth Sidious | Gut. Sehr gut. Jetzt bist du wirklich mein.",
            "nur wert schueler3_wahl 3 | holoweg",
            "befehl wert schueler_missionen =10",
            "kamera spieler fahrt 4"])),
        ende=[("dunkel", "Treue, Stufe 3: Der Blick des Imperators ist vorbei. Lord Vaders Pruefung wartet (Sith-Kampagne).")])

# =====================================================================================
# v2.50 (P2 #13, Set-Piece mit Uhr): "Der Traktorstrahl" - Jedi im Exil, Todesstern. 5 Minuten, dann ist es zu spaet.
# =====================================================================================
K = "Kampagne Jedi im Exil"
mission("exil6", "ffa_deathstar", "Der Traktorstrahl", "e_neun", "md_9thsister|md_inquisitor_rebels|inquisitor",
        "Die Neunte Schwester", STURM, "imperium", kapitel=K, hp=2000,
        intro=("Todesstern: Dein Schiff haengt im Traktorstrahl. Fuenf Minuten, bis die Garnison den Hangar stuermt.", [
            "blende schwarz 0.5", "kamera spieler hoch", "blende auf 1.5",
            "kamera spieler nah",
            "sag spieler als Du | Der Strahl haelt uns fest. Die Steuerung ist irgendwo ueber dem Schacht.",
            "befehl film uhr 300",
            "kamera spieler fahrt 4",
            titelz("DER TRAKTORSTRAHL", "Schalte den Traktorstrahl ab, bevor die Uhr ablaeuft.")]),
        stationen=[
            ("kampf", "Sturmtruppen im Korridor. #" + STURM, None, None),
            ("sabotage", "Die Strahlsteuerung ueber dem Abgrund. Benutzen halten. @", "sz_exil6_strahl", [
                "wann fertig", "befehl film uhr aus", "kamera spieler nah",
                "sag spieler als Du | Strahl aus. Jetzt nur noch zurueck zum Schiff.",
                "befehl film uhr 180",
                titelz("EINSATZ", "Drei Minuten bis zum Start. Jemand steht im Weg.")]),
        ],
        zielszene=["blende schwarz 0.4", "kamera e_neun totale", "blende auf 0.8", "befehl film uhr aus",
                   "sag e_neun als Die Neunte Schwester | Ein Jedi, der sich selbst in den Todesstern zieht. Das erspart mir die Reise.",
                   titelz("EINSATZ", "Die Neunte Schwester.")],
        konfront=("Dein Schiff bleibt hier. Und du auch.", ["(Klinge zuenden.)", "Wir werden sehen."]),
        entscheidung=("(Die Neunte Schwester kniet. Hinter ihr heulen die Alarme. Das Schiff wartet.)", [
            ("(Sie liegen lassen und zum Schiff rennen.)", "wert exil6_wahl =1; moral 2; abgang"),
            ("(Ihre Klinge mitnehmen. Sie soll nie wieder jagen.)", "wert exil6_wahl =2; moral 1; abgang"),
        ], "Die Neunte Schwester ist besiegt."),
        epilog=("Flucht.", epi("exil6", "hell", [
            "blende schwarz 0.6", "kamera spieler hoch", "blende auf 1",
            "sag spieler als Du | Los, los, los! (Das Schiff reisst sich los, Turbolaser streifen die Huelle.)",
            "nur wert exil6_wahl 2 | sag spieler als Du | (Die Inquisitoren-Klinge liegt auf dem Sitz neben dir. Sie ist kalt.)",
            "kamera spieler fahrt 4"])),
        ende=[("hell", "Entkommen. Der Todesstern ist kein Gefaengnis fuer dich.")])

import os
os.makedirs(OUT, exist_ok=True)
open(f"{OUT}/quests_kampagnen.txt", "w").write("\n".join(Q) + "\n")
open(f"{OUT}/szenen_kampagnen.txt", "w").write("\n".join(S) + "\n")
open(f"{OUT}/dialog_kampagnen.txt", "w").write("\n".join(D) + "\n")
print(len(Q), len(S), len(D))
