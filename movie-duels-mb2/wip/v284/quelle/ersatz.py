# M93: alte Alltagssaetze ohne Regieanweisung, je eine Information oder eine Frage im Kopf
ERSATZ = [
('zufall Hm? Ich warte nur auf jemanden.', 'zufall Sie wollte um drei hier sein. Es ist noch nicht drei. Sagen Sie bitte, dass es noch nicht drei ist.'),
('zufall Kein guter Moment.', 'zufall Wenn Sie nach dem Weg fragen: Ich wohne hier seit zwanzig Jahren und frage auch.'),
('zufall (nickt dir kurz zu und schaut wieder weg)', 'zufall Der Mann hinter Ihnen geht schon zum dritten Mal vorbei. Ich dachte, Sie moechten das wissen.'),
('anrede sith,inquisitor | (senkt den Blick) Ich... stehe hier nur.', 'anrede sith,inquisitor | Ich gehe schon. Ich war gar nicht hier. Nein, die Tasche gehoert auch nicht mir.'),
('zufall (lallt) Ich hab ihm gesagt... hab ihm gesagt... was hab ich ihm gesagt?', 'zufall Ich habe ihr heute die Wahrheit gesagt. Jetzt habe ich viel Zeit.'),
('zufall (schnarcht, oeffnet ein Auge und schliesst es wieder)', 'zufall Nicht das Licht anmachen. Solange es dunkel ist, habe ich die Miete noch.'),
('text (blinzelt) Du bist... du bist ein Guter. Oder zwei Gute. Ich sehe zwei.', 'text Zehn. Ich gebe sie dir zurueck. Das habe ich noch nie zu jemandem gesagt, der es geglaubt hat.'),
('zufall (fluestert) Nichts gesehen.', 'zufall Ich stand mit dem Ruecken dazu. Ich stehe immer mit dem Ruecken dazu.'),
('zufall (fluestert) Geh weiter. Bitte.', 'zufall Bitte nicht hier stehen bleiben. Sie schauen, bei wem man stehen bleibt.'),
('anrede sith,inquisitor | (fluestert) Wir haben nichts gesehen, Mylord. Wir sehen nie etwas.', 'anrede sith,inquisitor | Wir haben nichts gesehen. Wir haben extra frueh damit angefangen.'),
('anrede klon,imperium | (fluestert) Nichts gesehen, Soldat. Wirklich nichts.', 'anrede klon,imperium | Einer von euch hat schon gefragt. Dem habe ich auch nichts gesagt. Er hat mitgeschrieben.'),
('text (Ein paar Credits und eine Energiezelle. Seine Dienstmarke fehlt.)', 'text Ein paar Credits, eine Energiezelle. Wer das Geld liegen laesst, wollte etwas anderes. Die Dienstmarke fehlt.'),
('text (Hinter dir hoert das Fluestern fuer einen Moment auf.)', 'text Der Helm sitzt wieder gerade. Hinter dir hat das Gerede aufgehoert.'),
('zufall Ein paar Credits, Fremder? Ich habe seit gestern nichts gegessen.', 'zufall Ich bettle nicht. Ich verkaufe Ihnen das Gefuehl, heute etwas Gutes getan zu haben.'),
('zufall Frueher habe ich Frachter geflogen. Frueher.', 'zufall Vierzehn Jahre Frachter, nie ein Kratzer. Dann einer. Es war der Gleiter vom Chef.'),
('zufall Moegen die Sterne gut zu dir sein.', 'zufall Danke. Der Herr mit der Aktentasche geht jeden Tag vorbei und sagt morgen. Sie haben nicht morgen gesagt.'),
('zufall Weitergehen, bitte.\n', 'zufall Weitergehen. Ich muss melden, wer stehen bleibt, und meine Hand tut schon weh.\n'),
('zufall Alles ruhig. So soll es bleiben.', 'zufall Alles ruhig. Zu ruhig waere mir lieber als das, was gestern war.'),
('zufall Hier ist kein Zutritt fuer Schaulustige.', 'zufall Es gibt hier nichts zu sehen. Fragen Sie mich nicht, warum wir dann zu viert sind.'),
('anrede sith,inquisitor | (steht sofort gerader) Mylord. Alles unter Kontrolle.', 'anrede sith,inquisitor | Alles unter Kontrolle, Mylord. Der Mann, der das zuletzt gesagt hat, wurde versetzt.'),
('zufall Taschendiebe, Betrunkene, falsche Papiere. Ein ganz normaler Tag.', 'zufall Ein falscher Ausweis, sehr gut gemacht. Aufgefallen ist er nur, weil der Name darauf meiner war.'),
('text (lacht) Das? Das haben wir selbst erzaehlt.', 'text Das haben wir selbst in Umlauf gebracht.'),
('anrede sith,inquisitor | (rueckt ein Stueck weg)', 'anrede sith,inquisitor | Nehmen Sie den Platz. Ich nehme das naechste Schiff. Oder das danach.'),
('zufall (geht einen Schritt schneller)', 'zufall Wir sind fertig. Fuer heute.'),
('text (Sie sagt nichts. Ihre Augen sagen alles.)', 'text Er war nicht immer so. Das sage ich seit sechs Jahren.'),
('zufall (schuettelt nur den Kopf)', 'zufall Er wollte nur Brot holen. Das Brot liegt noch da drueben.'),
]
ENS_ERSATZ = [
('dank (starrt auf den Boden) Ich wollte nur, dass er aufhoert.', 'dank Ich wollte nur, dass er aufhoert. Nicht so. Aber das hat er jetzt.'),
('ruf (dreht das Gesicht weg)', 'ruf Nicht herschauen. Bitte. Es ist besser, wenn niemand herschaut.'),
('dank (starrt auf den Tisch) So wollte ich sie auch nicht zurueck.', 'dank So wollte ich sie auch nicht zurueck.'),
('dank (starrt dich an und rennt)', 'dank Ich wollte doch nur eine Frucht!'),
('dank (sieht den Toten an, dann ihr eigenes Schwert) Das wollte ich tun. Irgendwann.', 'dank Das wollte ich tun. Irgendwann. Selbst.'),
('dank Er hatte den Schluessel an der Kette. Jetzt habe ich ihn. Ich vergesse dich nicht!', 'dank Der Schluessel hing die ganze Zeit an seiner Kette. Vor meiner Nase. Elf Monate.'),
]
_e = open(alt + '/ensembles_welt.txt', encoding='latin-1', newline='').read()
for a, b in ENS_ERSATZ:
    assert a in _e, a
    _e = _e.replace(a, b)
schreib('ensembles_welt.txt', _e)
