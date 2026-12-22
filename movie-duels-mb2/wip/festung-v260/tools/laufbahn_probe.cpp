#include <map>
#include <string>
#include <cstdio>
#include <cstring>
#include <strings.h>
std::map<std::string,int> W; int OWS_Wert(const char*n){return W[n];} void OWS_SetWert(const char*n,int v){W[n]=v;}
#define Q_stricmp strcasecmp
bool OWLB_Aktiv(){return true;} constexpr int OWLB_RIV_TOT=8; const int owlb_schwelle[5]={0,2,5,9,14};
int spur; void OWLB_HaftSpur(int n){spur+=n;} std::string satz; void OWLB_Satz(const char*w){satz=w;}
	int OWLB_Rang()
	{
		const int r = OWS_Wert("lauf_rang");
		return r < 0 ? 0 : r > 4 ? 4 : r;
	}

	// orders and missions he came back from (+1, so 0 stays "never"): what waits until "after the next mission" compares this
	int OWLB_Einsatz()
	{
		return OWS_Wert("frang_6") + OWS_Wert("festung_einsaetze") + 1;
	}

	int OWLB_Punkte()
	{
		return OWS_Wert("frang_6") + OWS_Wert("festung_erfolge") + 2 * OWS_Wert("lauf_jagden") + OWS_Wert("lauf_bonus");
	}

	// the rank he can be given now, 0 = none
	int OWLB_Naechster()
	{
		const int n = OWLB_Rang() + 1;
		if (!OWLB_Aktiv() || n > 4 || OWLB_Punkte() < owlb_schwelle[n] || OWS_Wert("lauf_rang_wann") == OWLB_Einsatz())
		{
			return 0;
		}
		if ((n == 2 && OWS_Wert("lauf_jagden") < 1) || (n == 4 && OWS_Wert("lauf_riv") < OWLB_RIV_TOT))
		{
			return 0;
		}
		return n;
	}

	int OWLB_Zuege()
	{
		return OWS_Wert("haft_letzt") == OWLB_Einsatz() ? OWS_Wert("haft_zuege") : 2;
	}

	// ergebnis: 1 he talked, 2 broken, 3 he closed himself for good
	void OWLB_HaftSchritt(const char* was)
	{
		if (!OWS_Wert("haft_wer") || OWS_Wert("haft_ergebnis") || OWLB_Zuege() <= 0)
		{
			return;
		}
		int wille = OWS_Wert("haft_wille");
		int band = OWS_Wert("haft_band");
		int erg = 0;
		const char* wort = was;
		OWS_SetWert("haft_zuege", OWLB_Zuege() - 1);
		OWS_SetWert("haft_letzt", OWLB_Einsatz());
		if (!Q_stricmp(was, "schmerz"))
		{
			wille -= 40;
			band = 0;
			if (wille <= 0)
			{
				erg = 2;
				wort = "gebrochen";
				OWLB_HaftSpur(60);
			}
		}
		else if (!Q_stricmp(was, "macht"))
		{
			wille -= 25;
			if (wille <= 0)
			{
				erg = 3;
				wort = "leer";
			}
			else
			{
				OWLB_HaftSpur(20);
			}
		}
		else if (!Q_stricmp(was, "reden"))
		{
			band++;
			wort = band == 1 ? "reden1" : band == 2 ? "reden2" : "reden3";
			if (band >= 3)
			{
				erg = 1;
				OWLB_HaftSpur(100);
			}
		}
		else
		{
			// the lie only works on somebody who has begun to trust him, and only once
			const bool glaubt = band >= 1;
			wort = glaubt ? "luege_ja" : "luege_nein";
			band = 0;
			if (glaubt)
			{
				erg = 1;
				OWLB_HaftSpur(70);
			}
			else
			{
				wille += 15;
			}
		}
		OWS_SetWert("haft_wille", wille);
		OWS_SetWert("haft_band", band);
		OWS_SetWert("haft_ergebnis", erg);
		OWLB_Satz(wort);
	}


int main(){ 
 for(int e=1;e<=16;e++){ if(e%4==0)W["lauf_jagden"]++; W["frang_6"]++; if(e==13)W["lauf_riv"]=8;
  int n=OWLB_Naechster(); if(n){W["lauf_rang"]=n;W["lauf_rang_wann"]=OWLB_Einsatz();} printf("einsatz %d punkte %d rang %d noch %d\n",e,OWLB_Punkte(),OWLB_Rang(),OWLB_Naechster());}
 for(const char* m:{"schmerz","macht","reden","luege"}) for(int start:{60,70,80}){ W["haft_wer"]=1;W["haft_wille"]=start;W["haft_band"]=W["haft_ergebnis"]=W["haft_letzt"]=0;spur=0;printf("%s %d:",m,start);
  for(int v=0;v<6&&!W["haft_ergebnis"];v++){W["frang_6"]++; for(int k=0;k<3;k++){satz="-";OWLB_HaftSchritt(m);printf(" %s",satz.c_str());} printf(" |");} printf(" erg %d spur %d\n",W["haft_ergebnis"],spur);}
}