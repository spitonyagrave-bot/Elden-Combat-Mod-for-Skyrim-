import json, base64, subprocess, sys, urllib.request, time
sys.path.insert(0,'/tmp/h2'); from news import K, I
STYLE=""
flt="highpass=f=250,lowpass=f=5000,flanger=delay=2:depth=2:speed=0.5,aecho=0.8:0.6:12:0.25,volume=1.6"
items=[(n,tts) for n,_,_,tts in K+I]
items.append(("start","Holonetz-Verbindung steht. Ich habe die neuesten Meldungen aus der Galaxis und ein paar Aufträge. Womit darf ich dienen?"))
for name,text in items:
    body={"contents":[{"parts":[{"text":STYLE+text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Puck"}}}}}
    d=None
    for attempt in range(5):
        for model in ["gemini-3.8-flash-tts","gemini-2.5-flash-preview-tts"]:
            req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
            try: d=json.load(urllib.request.urlopen(req,timeout=180)); break
            except Exception as e: print("retry",name,model,e,flush=True)
        if d: break
        time.sleep(20)
    pcm=base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    raw=f"/tmp/tts/out/{name}.pcm"; open(raw,"wb").write(pcm)
    out=f"/tmp/tts/out/holo_droide_{name}.mp3"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar","24000","-ac","1","-i",raw,"-af",flt+",silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-1.5","-ar","22050","-ac","1","-b:a","64k",out],check=True)
    print(name,len(pcm)/48000,"s",flush=True)
