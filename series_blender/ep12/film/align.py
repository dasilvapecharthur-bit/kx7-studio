import subprocess,json,re,sys,numpy as np
from pocketsphinx import Decoder
T={'max':"""In my town, beautiful things hang from the sky. And we never, ever touch them.
They come down at night, on silver strings. A golden clock. A music box. A birthday cake, with the candles still burning. They stop just above the grass. And they wait.
Every child knows the rule. If it shines, walk away. Because the people who touch them go up. And nobody has ever come back down.
My sister June was four. And what came down that night... was the teddy bear she lost when she was two.
She hugged it. Something clicked. And the string went tight.
She was gone so fast, her boots stayed in the grass.
I didn't think. There was another one, ten steps away. A red bicycle. I grabbed it with both hands.
Past the roofs. Past the tower. Past the clouds. The air got thick. It got cold. I was holding my breath, and I didn't know why.
And then... I broke the surface.
It was a sea. Our whole sky... was only the water above our heads.
There was a boat, as long as my street. And in the boat, there was a boy as tall as a mountain, holding my sister between two fingers.
He put me next to her, in the palm of his hand. His eye was bigger than our house. And for the first time, he really looked at us.
He lowered us back into the water, as gently as he could. And we fell for a long, long time. Like two leaves.
The next morning, I went down to the pond with my fishing rod. I looked at the water for a while. And I broke it over my knee.
But there's one thing I never told June. When I was up there, in that giant hand... I looked up. Above the boat. Above the boy.
And something beautiful... was hanging from his sky.""",
'boy':"June! Don't touch it! June! Don't look down. I've got you. Grandpa! Grandpa, look! I caught one! It's making little noises! But Grandpa... they're so pretty.",
'old':"Oh... look at that. It's shaking. Put them back, son. They're too small. Somebody down there is missing them.",
'june':"Barnaby? You came back! Help me! Bye bye, big boy!"}
def run(f):
    k=f.split('_')[0];raw=subprocess.run(f'ffmpeg -v error -i snd/{f}.mp3 -ac 1 -ar 16000 -f s16le -'.split(),capture_output=True).stdout
    W=T[k].split();cl=[re.sub(r"[^a-z']",' ',w.lower()).split() for w in W];flat=[x for c in cl for x in c]
    d=Decoder(lm=None,loglevel='FATAL',beam=1e-80,wbeam=1e-60,pbeam=1e-80)
    miss=[x for x in set(flat) if d.lookup_word(x) is None];print('manque',miss)
    for x in miss:d.add_word(x,{'ninety-nine':'N AY N T IY N AY N'}.get(x,{'barnaby':'B AA R N AH B IY'}.get(x,'AH')),True)
    d.set_align_text(' '.join(flat));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
    S=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[')]
    S=[(re.sub(r'\(\d+\)','',a),b,c) for a,b,c in S];assert [s[0] for s in S]==flat,(len(S),len(flat))
    o=[];i=0
    for w,c in zip(W,cl):o.append(dict(text=w,start=S[i][1],end=S[i+len(c)-1][2]));i+=len(c)
    json.dump(o,open(f'snd/{f}_w.json','w'));print(f,' '.join(f"{x['text']}[{x['start']:.2f}-{x['end']:.2f}]" for x in o))
if __name__=="__main__":
  for f in sys.argv[1:]:run(f)
