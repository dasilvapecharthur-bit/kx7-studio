from blox import *
def crew():
    C={}
    b=Blox('boy','#e8a87c',dict(iris='#7a4a1c',brow='#8a3c18',frk=16,ew=.112,eh=.132),top='#cf8f26',leg='#5a4632',coat=.62,trim='#e6b455',tall=.86,wt=.92);b.hair('#b5491a','messy',3);b.scarf('#b3201c',1.9,'#e8c9a0');b.patch(1,'#1f8a86')
    S=mat('#f3e6cc','stone',None,.55,1.2);b.b.add(rbox(2.5,.52,1.35,.07,3),S,'chest',(0,1.02,3.55));RO=mat('#b8935a','weave',None,2.);b.b.add(tube([(.42*cos(a)*(1+.4*(k%2)),.0,.42*sin(a)*(1+.4*(k%2))) for k,a in enumerate(np.linspace(0,2*pi,13))],[.03]*13,6,res=1),mat('#c8a468','stone',None,.6),'chest',(0,1.29,3.55))
    for e in(-1,1):b.b.add(tube([(e*.60,1.30,4.25),(e*.60,1.02,4.30),(e*.58,.45,4.50),(e*.56,-.20,4.47),(e*.55,-.60,4.0),(e*.60,-.60,3.2),(e*.72,.0,2.86),(e*.70,.8,2.88),(e*.60,1.30,2.88),(e*.60,1.31,3.6),(e*.60,1.30,4.25)],[.055]*11,8),RO,'chest')
    C['boy']=b.done()
    m=Blox('mason','#c98a5e',dict(iris='#3a6a5a',brow='#ece6da',age=1,lash=1,ew=.10,eh=.115),top='#e8e0d0',leg='#3a3450',coat=1.2,trim='#8a9cc0',btn=None,wt=1.05,tall=1.08);m.hair('#f0eadd','bun');m.glasses();m.apron('#2c3a78','leather');m.b.add(tube([(.62*cos(a),-.05+.62*sin(a)*.9-.12*(sin(a)<0),4.40-.30*max(0,-sin(a))) for a in np.linspace(0,2*pi,21)],[.045]*21,6,res=2),mat('#d8a640','metal',None,1.),'chest');C['mason']=m.done()
    o=Blox('old','#d89a78',dict(iris='#4a5a7a',brow='#f0ece4',age=1),top='#3f7a52',leg='#6a5a48',belly=.7,wt=1.08,trim='#d8b868',tall=.95);o.hat('#dcbc7c','straw','#a83a28');o.hair('#e8e4dc','messy',5,.25,.4);o.stache('#f2eee6',1.3);C['old']=o.done()
    a=Blox('baker','#b8754a',dict(iris='#4a2c14',brow='#241612',bt=.036),top='#f0e6d6',leg='#7a5a3a',belly=1.,wt=1.22,trim='#d06a3a',btn=None,tall=1.10);a.hat('#c8402e','turban','#f0d8a0');a.beard('#2a1a14',.62);a.apron('#c46a38');C['baker']=a.done()
    g=Blox('curl','#8a5434',dict(iris='#3a2010',brow='#1c100c',lash=1,ew=.115,eh=.135),top='#e0567a',topx='knit',leg='#f0d8b8',coat=1.35,trim='#f6c8a0',belt=None,wt=.86,tall=.74,shoe='#2a7f8a');g.hair('#241410','curly',2);C['curl']=g.done()
    t=Blox('teen','#f0b890',dict(iris='#2a6a9a',brow='#4a3018',bt=.034),top='#2a6f8a',topx='knit',leg='#3a3a44',trim='#e8c060',btn=None,tall=.98,wt=.94);t.hat('#4a5a6a','cap','#e8a030');t.hair('#6a4424','swept',8,.3);C['teen']=t.done()
    v=Blox('veil','#d8a07a',dict(iris='#5a7a3a',brow='#5a3420',lash=1),top='#7a3a8a',leg='#4a2a54',coat=1.75,trim='#e8b84a',btn='#e8b84a',wt=.96,tall=1.02);v.hair('#4a2818','swept',4,.4);v.hat('#2a9a94','veil','#e8b84a');C['veil']=v.done()
    f=Blox('fez','#caa07e',dict(iris='#6a5030',brow='#8a8078',age=1,bt=.04),top='#8a2430',leg='#2c2c3a',coat=.9,trim='#d8a640',wt=1.04,tall=1.12);f.hat('#a02828','fez','#e8b040');f.beard('#9a948c',.95);f.hair('#9a948c','messy',6,.2,.35);C['fez']=f.done()
    l=Blox('bob','#f4c8a4',dict(iris='#8a5a2a',brow='#a8782a',lash=1),top='#f2b43a',leg='#8a4a2a',coat=1.3,trim='#fff0d0',wt=.94,tall=.97);l.hair('#e0a83c','long',9,.5);C['bob']=l.done()
    w=Blox('twin','#5f3a26',dict(iris='#2a180c',brow='#140c0a',ew=.115,eh=.135),top='#58a04a',topx='knit',leg='#c8803a',trim='#f0e0b0',belt=None,wt=.86,tall=.70);w.hair('#1a100e','bob',12,.35);C['twin']=w.done()
    r=Blox('red','#f2c0a0',dict(iris='#4a7a4a',brow='#c8602a',frk=12,bt=.04),top='#4a5a9a',leg='#8a7a5a',belly=.5,wt=1.14,trim='#c8d0e0',tall=1.16);r.hair('#cf6a2a','messy',14,.35);r.beard('#cf6a2a',.8);C['red']=r.done()
    h=Blox('nan','#e6b090',dict(iris='#6a6a7a',brow='#d8d0c8',age=1,lash=1),top='#4f8a8a',leg='#5a4a5a',coat=1.7,trim='#e8a0a8',belly=.5,wt=1.02,tall=.86);h.hair('#c8c2ba','bun',21);h.scarf('#e8788a',1.0);h.glasses('#8a5a3a',.18);C['nan']=h.done()
    return C
