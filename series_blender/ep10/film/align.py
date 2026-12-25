import subprocess,json,re,sys,numpy as np
from pocketsphinx import Decoder
T={'max':"""In my town, when you get a black letter... you have one day left. And this morning, everyone got one.
The postman is as tall as a lamppost. Nobody has ever seen his face. He comes before dawn. One letter. One door. And he has never been wrong.
But today, there was one under every door. The baker. The school. Even the mayor. A thousand doors. A thousand letters. One day.
First, people screamed. Then, they cried. And then, around noon... the town went quiet.
The baker opened his doors, and gave all the bread away. Two brothers who hadn't spoken in twenty years sat on the same bench, sharing one apple. The mayor took off his golden chain, and played football with us in the snow.
Nobody locked a door. Nobody looked at a clock. It was the most beautiful day my town has ever had.
And at midnight, a thousand people stood in the square, holding hands. Waiting.
The clock struck twelve. And... nothing. Nobody fell.
They looked at each other. They started to laugh. And that's when they saw my hands. My fingers were black. With ink.
I wrote them. All night long. Nine hundred and ninety-nine letters.
Because the night before, there had only been one. And it was under my door.
Nobody laughed anymore. And at the end of the street... the postman was coming.
He walked through the whole crowd. He bent down. And down. And down. Until his hat touched the snow. And in his hand, there was a letter. Already open.
I had written one for him, too. It said, "Thank you for walking so far. You must be cold."
He read it again. And again. And then he took my black letter... and he tore it in half.
That was a long time ago. He still comes before dawn. And every single morning, there's a letter under my door. A white one. It always says the same thing.
"One more day." """,
'boy':"I didn't want you to be sad for me. I just wanted to see one good day. Is it... is it time?",
'post':"In a thousand years... nobody ever wrote to me. Go home, little one. It's late."}
def run(f):
    k=f.split('_')[0];raw=subprocess.run(f'ffmpeg -v error -i snd/{f}.mp3 -ac 1 -ar 16000 -f s16le -'.split(),capture_output=True).stdout
    W=T[k].split();cl=[re.sub(r"[^a-z']",' ',w.lower()).split() for w in W];flat=[x for c in cl for x in c]
    d=Decoder(lm=None,loglevel='FATAL',beam=1e-80,wbeam=1e-60,pbeam=1e-80)
    miss=[x for x in set(flat) if d.lookup_word(x) is None];print('manque',miss)
    for x in miss:d.add_word(x,{'ninety-nine':'N AY N T IY N AY N'}.get(x,'L AE M P P OW S T'),True)
    d.set_align_text(' '.join(flat));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
    S=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[')]
    S=[(re.sub(r'\(\d+\)','',a),b,c) for a,b,c in S];assert [s[0] for s in S]==flat,(len(S),len(flat))
    o=[];i=0
    for w,c in zip(W,cl):o.append(dict(text=w,start=S[i][1],end=S[i+len(c)-1][2]));i+=len(c)
    json.dump(o,open(f'snd/{f}_w.json','w'));print(f,' '.join(f"{x['text']}[{x['start']:.2f}-{x['end']:.2f}]" for x in o))
if __name__=="__main__":
  for f in sys.argv[1:]:run(f)
