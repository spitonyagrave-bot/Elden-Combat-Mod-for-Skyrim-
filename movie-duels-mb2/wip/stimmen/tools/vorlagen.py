# Klon-Vorlagen: je Sprecher drei kurze deutsche Clips mit kuenstlichen Gemini-Stimmen.  python3 vorlagen.py Ziel-Ordner
# Der Schluessel kommt vom Proxy, darum der Platzhalter. Vorhandene Clips werden uebersprungen.
import base64,json,os,subprocess,sys,time,urllib.error,urllib.request
MODELLE=['gemini-3.8-flash-tts','gemini-3.1-flash-tts-preview','gemini-2.5-pro-preview-tts','gemini-2.5-flash-preview-tts']   # flash-lite spricht die Regieanweisung mit, nicht nehmen
V={
'1-HART_A':('Algenib','sehr tief, rau und kratzig, streng, langsam, wie ein alter Feldwebel mit Reibeisenstimme','Stehen bleiben. Ich sage das genau einmal, und danach rede ich nicht mehr.'),
'1-HART_B':('Alnilam','tief, hart, kalt, bedrohlich leise, aus der Brust, Mann um die fünfzig','Du hast zwei Möglichkeiten. Die eine gefällt dir nicht. Die andere überlebst du nicht.'),
'1-HART_C':('Orus','sehr tief, heiser, abgekämpft, streng, knurrend, Soldat nach einer langen Schlacht, nicht schreien','Der ganze Trupp zu mir. Wir halten diese Linie, und keiner geht einen Schritt zurück.'),
'2-NORMAL_A':('Iapetus','erwachsener Mann um die vierzig, kräftige normale Alltagsstimme, trocken, etwas müde','Die Miete steigt, das Bier wird dünner, und alle tun so, als wäre das ganz normal.'),
'2-NORMAL_B':('Rasalgethi','Mann um die vierzig, tiefer Bariton, charmant, verschmitzt, ein Schmuggler, der eine Geschichte erzählt','Hör zu, das Schiff war offen, der Schlüssel steckte. Das nennt man doch eine Einladung.'),
'2-NORMAL_C':('Algieba','Mann um die vierzig, tief, männlich, rau, wachsam, mit voller Bruststimme, nicht flüstern','Dreh dich nicht um. Der Kerl an der Bar schaut schon die ganze Zeit zu uns rüber.'),
'3-FEIN_A':('Charon','Mann um die fünfundfünfzig, tief, gebildet, präzise, eiskalt beherrscht, ein hoher Offizier','Ihr Bericht ist lückenhaft. Ich gebe Ihnen eine Stunde, dann schreibe ich ihn selbst.'),
'3-FEIN_B':('Sadaltager','Mann um die siebzig, tief, warm, langsam, weise, trockener Humor','Geduld, mein Junge. Wer zuerst zieht, hat meistens schon vorher verloren.'),
'3-FEIN_C':('Schedar','Mann um die fünfzig, glatt, reich, überlegen, herablassend, tiefe Stimme','Selbstverständlich zahle ich bar. Die Frage ist nur, ob Sie das Geld auch behalten.'),
'4-FRAU_A':('Gacrux','Frau um die fünfzig, dunkel, tief, streng, befehlsgewohnt','Setzen Sie sich. Ich habe heute drei Schiffe verloren und keine Zeit für Ausreden.'),
'4-FRAU_B':('Kore','Frau um die vierzig, fest, klar, trocken, selbstbewusst','Früher war hier ein Markt. Jetzt stehen hier Wachen, und keiner fragt mehr, warum.'),
'4-FRAU_C':('Sulafat','Frau um die vierzig, dunkel, ruhig, warm, leicht rau','Komm rein und mach die Tür zu. Draußen haben die Wände heute Abend Ohren.'),
'5-JUNG_A':('Leda','junge Frau um die zwanzig, leise, wach, leicht rau, vorsichtig','Ich habe es gehört, bevor es passiert ist. Bitte sag jetzt nicht, dass das Zufall war.'),
'5-JUNG_B':('Erinome','junge Frau um die zwanzig, klar, eigensinnig, trocken, ehrlich','Du hast gesagt, wir gehen da nur kurz rein. Das war vor drei Stunden.'),
'5-JUNG_C':('Zephyr','junge Frau, hell, neugierig, schnell, mutig','Warte, da drüben hat sich was bewegt! Ich schaue nach, du passt auf die Tür auf.'),
'6-DROIDE_A':('Alnilam','völlig sachlich, gleichmässig, ohne Gefühl, tief, jedes Wort gleich betont, wie eine Maschine','Ich zähle vierzehn Personen. Elf davon sind bewaffnet. Drei davon sind höflich.'),
'6-DROIDE_B':('Charon','sehr höflich, gleichmässig, emotionslos, deutlich, wie ein Computer','Ihre Anfrage wurde geprüft. Das Ergebnis ist bedauerlich, aber vollständig korrekt.'),
'6-DROIDE_C':('Schedar','monoton, abgehackt, einfältig, mechanisch, keine Satzmelodie','Halt. Dieser Bereich ist gesperrt. Ich weiß nicht, warum. Es steht in der Vorschrift.'),
}
def ruf(modell,stimme,art,text):
    d={'contents':[{'parts':[{'text':f'Sprich diesen Satz auf Deutsch. Sprechweise: {art}. Satz: {text}'}]}],
       'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':stimme}}}}}
    r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{modell}:generateContent',json.dumps(d).encode(),{'Content-Type':'application/json','x-goog-api-key':'platzhalter'})
    return base64.b64decode(json.load(urllib.request.urlopen(r,timeout=90))['candidates'][0]['content']['parts'][0]['inlineData']['data'])
if __name__=='__main__':
    Z=sys.argv[1]; os.makedirs(Z,exist_ok=True); offen=[k for k in V if not os.path.exists(f'{Z}/{k}.wav')]; leer=set()
    for k in offen:
        for m in MODELLE:
            if m in leer: continue
            try: pcm=ruf(m,*V[k])
            except urllib.error.HTTPError as e:
                t=e.read().decode(errors='ignore'); print(k,m,e.code,'TAG' if 'PerDay' in t else 'MINUTE',t[t.find('retryDelay'):][:24],flush=True)
                if e.code in(429,403,404): leer.add(m)
                continue
            except Exception as e: print(k,m,repr(e)[:120],flush=True); continue
            subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar','24000','-ac','1','-i','-','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-18:TP=-2,aresample=24000',f'{Z}/{k}.wav'],input=pcm,check=True)
            print(k,m,round(len(pcm)/48000,1),'s',flush=True); break
        time.sleep(1)
