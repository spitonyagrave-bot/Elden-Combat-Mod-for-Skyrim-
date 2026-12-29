# Einmalig (v2.74b): Aufnahmen bekommen ihren Sprecher in den Namen.  python3 -I umziehen.py alt-Ordner(sound/ow_stimme/t) neu-Ordner  -> schreibt auch zuordnung.csv neu
#   KEY_SPRECHER.mp3 = nur wer so besetzt ist, KEY_x-SPRECHER.mp3 = Satz, den nur eine Figur im Spiel sagt (Bruecke, Jabbas Palast)
import csv,os,shutil,sys
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../stimmen/')
def tag(v,art=''):
    t=v.lower().replace('-',''); t='purge' if t.startswith('purge') else t
    return ('x-' if art.startswith(('Brücke,','Jabbas Palast')) else '')+t
if __name__=='__main__':
    alt,neu=sys.argv[1:3]; os.makedirs(neu,exist_ok=True)
    for z in ('zuordnung.csv','zuordnung2.csv'):
        R=list(csv.DictReader(open(S+z,encoding='utf-8'),delimiter=';')); n=0
        for r in R:
            v=r['id'].rsplit('_',1)[0]; ks=[]
            for k in r['spieldatei'].split(','):
                assert len(k.split('_')[0])==8
                if len(k.split('_'))>1 and k.split('_')[1] not in 'mw': raise SystemExit('schon umgezogen')
                m=k[:8]+'_'+tag(v,r['art']); ks.append(m); q=f'{alt}/{k}.mp3'
                if os.path.exists(q): assert not os.path.exists(f'{neu}/{m}.mp3'),m; shutil.copy(q,f'{neu}/{m}.mp3'); n+=1
            r['spieldatei']=','.join(ks)
        with open(S+z,'w',encoding='utf-8',newline='') as f: w=csv.DictWriter(f,R[0].keys(),delimiter=';'); w.writeheader(); w.writerows(R)
        print(z,len(R),'Zeilen,',n,'Dateien umbenannt')
