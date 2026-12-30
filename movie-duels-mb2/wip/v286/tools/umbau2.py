import sys
G=sys.argv[1]+'/'
def e(f,a,b,n=1):
    s=open(G+f,encoding='latin-1',newline='').read(); assert s.count(a)==n,(f,a[:70],s.count(a)); open(G+f,'w',encoding='latin-1',newline='').write(s.replace(a,b))
R='g_openworld_reise.inc'
e(R,'		int letzter = -1;    // the last one of the last wave\n','''		int letzter = -1;    // the last one of the last wave
		char wer[32] = "", ende[200] = ""; // v2.83: not pirates (a stowaway, IG-88's exercise)
		int lohn = 0;
		bool brand = false;  // v2.83: a fire on board, not leaks
''')
e(R,'owrb.gesetz ? "Enterkommando" : "Pirat", owrb','owrb.wer[0] ? owrb.wer : owrb.gesetz ? "Enterkommando" : "Pirat", owrb')
e(R,'''	void OWRB_Fertig(const char* text)
	{''','''	// v2.83: a fight on the parked ship with other people and other words
	void OWRB_EnternAls(const char* typen, const int wellen, const int je, const char* wer, const char* text, const char* ende, const int lohn)
	{
		owrb = owrb_t();
		Q_strncpyz(owrb.typen, typen, sizeof owrb.typen);
		Q_strncpyz(owrb.wer, wer, sizeof owrb.wer);
		Q_strncpyz(owrb.ende, ende, sizeof owrb.ende);
		owrb.wellen = wellen;
		owrb.je = je;
		owrb.lohn = lohn;
		OWRB_Phase(RB_KAMPF, 3500);
		G_SoundOnEnt(&g_entities[0], CHAN_AUTO, "sound/movers/camera_on.mp3");
		OW_Holonetz(text);
	}

	void OWRB_LecksLos(const gentity_t* pl);
	void OWRB_Brand(const gentity_t* pl)
	{
		owrb = owrb_t();
		owrb.brand = true;
		OWRB_LecksLos(pl);
	}

	void OWRB_Fertig(const char* text)
	{''')
e(R,'''			OWRB_Fertig("^3ASTEROIDENFELD:^7 Jarek haette geflucht, R5 pfeift nur. Ihr seid durch.");''','''			OWRB_Fertig(owrb.brand ? "^3SCHIFF:^7 Rauch aus der Kombuese. Nur der Kaf." : "^3ASTEROIDENFELD:^7 Jarek haette geflucht, R5 pfeift nur. Ihr seid durch.");''')
e(R,'''		OW_Holonetz("^1ASTEROIDENFELD:''','''		OW_Holonetz(owrb.brand ? "^1FEUER AN BORD:^7 Drei Brandherde! Folge der Markierung und halte Benutzen gedrueckt. 75 Sekunden." : "^1ASTEROIDENFELD:''')
e(R,'lebend == 1 && !owrb.gesetz && g_ent','lebend == 1 && !owrb.gesetz && !owrb.wer[0] && g_ent')
e(R,'''		if (owrb.gesetz)
		{
			OW_FahndungDialog(100);''','''		if (owrb.wer[0])
		{
			gi.cvar_set("ow_credits", va("%d", ow_credits_wert() + owrb.lohn));
			OWRB_Fertig(owrb.ende);
		}
		else if (owrb.gesetz)
		{
			OW_FahndungDialog(100);''')
e(R,'''			G_PlayEffect(Q_irand(0, 3) ? "sparks/spark" : "sparks/spark_explosion", o);''','''			G_PlayEffect(owrb.brand ? "env/small_fire" : Q_irand(0, 3) ? "sparks/spark" : "sparks/spark_explosion", o);''')
e(R,'OWRB_Fertig("^3HUELLE DICHT:','OWRB_Fertig(owrb.brand ? "^3FEUER AUS:^7 Alle drei Brandherde sind geloescht. Die Kombuese riecht noch eine Woche nach dir." : "^3HUELLE DICHT:')
e(R,'OW_Holonetz(va("^3HUELLE:^7 Leck %d von 3 ist dicht.", owrb.leck));','OW_Holonetz(va(owrb.brand ? "^3FEUER:^7 %d von 3 geloescht." : "^3HUELLE:^7 Leck %d von 3 ist dicht.", owrb.leck));')
e(R,'OWRB_Fertig(va("^1HUELLENBRUCH:^7 Die Notschotten schliessen. Die Reparatur kostet %d Credits.", weg));','OWRB_Fertig(va(owrb.brand ? "^1SCHIFF:^7 Die Loeschanlage springt an und ruiniert alles, was das Feuer uebrig liess. %d Credits." : "^1HUELLENBRUCH:^7 Die Notschotten schliessen. Die Reparatur kostet %d Credits.", weg));')
e(R,'''			OWRB_Phase(RB_DA, 90000);''','''			if (!OWRB_Ziel()[0]) // v2.83: the ship is parked, it was only a bad evening
			{
				owrb = owrb_t();
				break;
			}
			OWRB_Phase(RB_DA, 90000);''')
e(R,'owrb.leck_seit ? "Leck %d von 3: halten ..." : "Leck','owrb.brand ? owrb.leck_seit ? "Feuer %d von 3: halten ..." : "Feuer %d von 3 loeschen (%d s)" : owrb.leck_seit ? "Leck %d von 3: halten ..." : "Leck')
C='g_openworld_crew.inc'
e(C,'OWCR_Setz(k, "_wund", 1);','OWCR_Setz(k, "_wund", OWLA_Tag() + 1);')
B='g_openworld_begleiter.inc'
s=open(G+B,encoding='latin-1').read(); i=s.index('	const char* OWBG_Rang(const int i)\n	{\n')+len('	const char* OWBG_Rang(const int i)\n	{\n')
s=s[:i]+'		if (OWBG_IstLegende(i) && OWS_GetWert(va("mentor_%s", OWBG_Id(i))))\n		{\n			return "Mentor";\n		}\n'+s[i:]
open(G+B,'w',encoding='latin-1').write(s)
