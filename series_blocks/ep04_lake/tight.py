# voix.mp3 + mots.json -> voice.wav + words.json/w2.json : trims dead air (keeps written pauses), light tempo
import json,sys,subprocess,numpy as np,wave
SR=48000;TP=float(sys.argv[1]) if len(sys.argv)>1 else 1.06;GAP=.62;KEEP=.27
R='/home/claude/kx7-studio/relais/town/2026-12-23-lake/';W=json.load(open(R+'mots.json'));W=W if isinstance(W,list) else W.get('words') or W['transcripts'][0]['words']
W=[w for w in W if w.get('type','word')=='word' and not w['text'].strip().startswith('[')]
rd=lambda f:np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac 1 -ar 48000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
a=rd(R+'voix.mp3');h=480;pk=np.abs(a).max();e=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same'))[::h];q=e<.012*pk;keep=np.ones(len(a),bool);i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        if (j-i)*.01>GAP:keep[int((i*.01+KEEP)*SR):int((j*.01-KEEP)*SR)]=False
        i=j
    else:i+=1
lead=np.argmax(np.abs(a)>.02*pk);keep[:max(0,lead-1200)]=False
cum=np.cumsum(keep)/SR/TP;f=lambda t:float(cum[min(len(cum)-1,int(t*SR))])
def wr(n,b):
    with wave.open(n,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(b,-1,1)*32767).astype(np.int16).tobytes())
wr('t.wav',a[keep]*.70);subprocess.run(f'ffmpeg -v error -y -i t.wav -af rubberband=tempo={TP}:formant=preserved voice.wav || ffmpeg -v error -y -i t.wav -af atempo={TP} voice.wav',shell=True,check=True)
o=[dict(text=w['text'].strip(),start=f(w['start']),end=f(w['end'])) for w in W];json.dump(o,open('words.json','w'));json.dump(o,open('w2.json','w'));print('brut',len(a)/SR,'final',len(rd('voice.wav'))/SR,len(o),o[-1])
