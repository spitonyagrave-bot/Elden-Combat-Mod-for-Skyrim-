import json, base64, subprocess, sys, urllib.request, time, os
sys.path.insert(0,'/tmp/k1'); from szenen_k import S
F={"holo":"highpass=f=300,lowpass=f=3800,acrusher=bits=10:mix=0.25,aecho=0.8:0.5:20:0.2,volume=1.6",
   "plain":"highpass=f=80",
   "whisper":"highpass=f=200,aecho=0.8:0.7:60|120:0.4|0.25,volume=1.4"}
def tts(text,voice):
    body={"contents":[{"parts":[{"text":text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
    for attempt in range(6):
        for model in ["gemini-3.8-flash-tts","gemini-2.5-flash-preview-tts"]:
            req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
            try: return base64.b64decode(json.load(urllib.request.urlopen(req,timeout=180))["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            except Exception as e: print("retry",model,e,flush=True)
        time.sleep(20)
    raise SystemExit("tts failed")
lines=[]; dur={}
for name,seq in S.items():
    lines.append(f"szene {name}")
    n=0
    for x in seq:
        if isinstance(x,str): lines.append(x); continue
        _,wer,als,disp,tt,(voice,flt)=x; n+=1
        d=0
        if wer!="spieler" or als!="Du":
            out=f"/tmp/k1/snd/sz_{name}_{n}.mp3"
            if not os.path.exists(out) and os.environ.get("TTS"):
                pcm=tts(tt,voice); raw=out+".pcm"; open(raw,"wb").write(pcm)
                subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar","24000","-ac","1","-i",raw,"-af",F[flt]+",silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-1.5","-ar","22050","-ac","1","-b:a","64k",out],check=True)
                os.remove(raw)
            if os.path.exists(out): d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout)
            print(name,n,round(d,1),flush=True)
        lines.append(f"sag {wer} als {als}"+(f" dauer {d:.1f}" if d else "")+f" | {disp}")
    lines.append("ende"); lines.append("")
open("/tmp/k1/szenen_korriban.txt","w").write("\n".join(lines))
