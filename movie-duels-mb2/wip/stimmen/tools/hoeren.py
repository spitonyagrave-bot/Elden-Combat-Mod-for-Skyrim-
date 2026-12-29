import sys,glob,os,subprocess,numpy as np,time,sherpa_onnx as so
d=glob.glob('modell/*'+__import__('os').environ.get('M','turbo')+'*')[0]; g=lambda p: glob.glob(d+'/*'+p)[0]
r=so.OfflineRecognizer.from_whisper(encoder=g('encoder.int8.onnx'),decoder=g('decoder.int8.onnx'),tokens=g('tokens.txt'),language='de',num_threads=int(__import__("os").environ.get("TH","4")))
def text(x):
    s=r.create_stream(); s.accept_waveform(16000,x); r.decode_stream(s); return s.result.text.strip()
def laden(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'<f4')
if __name__=='__main__':
    for p in sys.argv[1:]:
        t=time.time(); x=laden(p); print(os.path.basename(p),'|',text(x),'|',round(len(x)/16000,1),round(time.time()-t,1),flush=True)
