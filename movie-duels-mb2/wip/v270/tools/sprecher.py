for d, k, s, w in (
 ('streit_1', 'start', 'Bestand gestern', 'BX-41'), ('streit_1', 'bx', 'Fuer die Muehe.', 'Jarek'), ('streit_1', 'bx', 'Es ist zu viel. Ich', 'BX-41'),
 ('streit_1', 'jarek', 'Ich fuehre die Liste', 'BX-41'), ('streit_1', 'witz', 'Der Fall ist geloest.', 'BX-41'), ('streit_1', 'witz', 'Siehst du? Teamarbeit.', 'Jarek'),
 ('streit_2', 'start', 'Es tickt. Es', 'Schuss'), ('streit_2', 'schuss', 'Danke. (Zamba, leise', 'Schuss'), ('streit_2', 'beide', 'Damit es nicht', 'Zamba'),
 ('streit_2', 'beide', 'Ich kann auch pfeifen', 'Zamba'), ('streit_2', 'beide', 'Pfeifen geht', 'Schuss'),
 ('streit_3', 'start', 'Sie sind gezinkt.', 'Ila'), ('streit_3', 'ila', 'Gegen Freunde.', 'Jarek'), ('streit_3', 'jarek', 'Gut. (Sie', 'Ila'), ('streit_3', 'beide', 'Hm. (Jarek', 'Ila'),
 ('streit_4', 'start', 'Ich habe die Nachtwache.', 'Schuss'), ('streit_4', 'schuss', 'Verstanden. Ich stelle', 'BX-41'),
 ('streit_5', 'start', 'Ich wollte nur helfen!', 'Zamba'), ('streit_5', 'zamba', 'Gut gemeint. Ich habe dazu', 'BX-41'), ('streit_5', 'bx', 'Fertig! Darf', 'Zamba'),
 ('streit_5', 'bx', 'Sie haben gefragt.', 'BX-41'), ('streit_6', 'start', 'Er schlaeft darin. ER', 'Ila'),
 ('streit_7', 'start', 'ICH WOLLTE NUR EINE', 'Nima'), ('streit_7', 'nima', 'Kein Pulver in Lampen. Das', 'Zamba'), ('streit_7', 'zamba', 'Ja. (Sie holt', 'Nima'),
 ('streit_7', 'zamba', 'Kein Problem, Kleine', 'Zamba'), ('streit_7', 'beide', 'EINE SEKUNDE LANG!', 'Beide'),
 ('streit_8', 'start', 'Abkuerzung! Spart', 'Jarek'), ('streit_8', 'jarek', 'Siehst du? Nichts passiert.', 'Jarek'), ('streit_8', 'beide', 'Sie wuerde sagen: warte.', 'Jarek'),
 ('m_tessik', None, 'Nehme ich es', 'Ordan'), ('m_issar', None, 'Er wird ihn dir nicht geben.', 'Ordan'), ('m_issar', None, 'Steh nicht so da.', 'Venn Issar'),
 ('m_issar', None, 'Wer? (', 'Dooku'), ('m_issar', None, 'Frueher haettest', 'Ordan'), ('c_dorn', None, 'Zwoelf Minuten, Dorn.', 'Zamba')):
    spr(d, k, s, w)
for satz, w in (('Ich habe auch so gesessen.', 'Schuss'), ('Verkaufen bringt Geld, laufen', 'Jarek'), ('Fluchtversuche: keine. Gespraeche', 'BX-41'), ('DER? Der ist in Ordnung!', 'Zamba'),
                ('Er hat heute Nacht geweint. Leise', 'Ila'), ('Der ist fuer Kaldes. Er kommt nicht.', 'Orrik')):
    i = [i for i, x in enumerate(z) if satz in x]; assert len(i) == 1, satz; z[i[0]] = z[i[0]].replace(satz, f'({w}) {satz}')
