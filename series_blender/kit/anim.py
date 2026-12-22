import sys;sys.path.insert(0,'/home/claude/bl');from sky import *
import sky
reset();sky._c.clear();city()
# landmark : an airliner standing on its tail, turned into a tower, with the great siren on top
jet((3,112,46),(0,0,.35),1.0);[horn((3+sin(a)*5,112-7+abs(a)*1.5,96),a*.6,2.3) for a in(-1.,0.,1.)]
jet((-52,175,34),(0,0,-.2),.8,'#dfe3e6','#1f7a86');crane((-16,74,20),.9,.95);crane((24,96,6),-.7,1.05)
for i in range(16):
    x=R.choice([-1,1])*R.uniform(20,70);y=R.uniform(75,190);
    for lv in range(R.randint(2,6)):container((x+R.uniform(-2,2),y,lv*8.12-22+R.uniform(0,2)),R.choice([0,pi/2,.2]),18.4,CC[(i+lv*2)%9],i*7+lv,face=True)
for i in range(74):
    y=62+(i/74)**1.7*900;x=R.uniform(-1,1)*(60+y*.75);s=R.uniform(.8,1.5)*(1+y/420);cloud((x,y,-44-R.uniform(0,10)+y*.012),s,i,R.uniform(0,6))
for i in range(90):
    a=R.uniform(0,6.28);q=30+R.random()**.7*330;x=q*cos(a);y=25+q*sin(a);cloud((x,y,-50-R.uniform(0,14)),R.uniform(1.0,1.9),i,R.uniform(0,6),.6)
for x,y,z,s in((-120,430,70,1.5),(150,520,120,1.9),(20,700,190,2.1)):cloud((x,y,z),s,int(s*7),.4,.45)
face('/home/claude/bl/k1.png',eye='wide',mouth='open',look=(.5,.45),brow=-.35,iris='#3a6a4a');k=Kid((-1.7,-3.6,0),.14,1.,'/home/claude/bl/k1.png').pose(al=(-.25,.22,-.35),ar=(-.25,-1.9,-.3),ll=.12,lr=-.12,h=(-.10,0,.12),b=(0,.03,.06))
# siren post, foreground
g=E((2.9,-3.2,0),(0,0,-.25));box((0,0,.3),(1.5,1.5,.6),Dk(),.1,par=g);cyl((0,0,3.2),.24,.20,5.8,paint('#e9e2d2'),par=g,n=24);box((0,-.35,3.1),(1.15,.7,1.5),paint('#d8482f'),.14,par=g,seg=4);cyl((0,-.75,3.3),.32,.32,.2,Yl(),(pi/2,0,0),g);cyl((0,-.9,3.3),.24,.24,.16,mat('#ff3020','emit',s=3),(pi/2,0,0),g);text('ALARM',(0,-.73,2.62),.30,paint('#f4efe2'),(pi/2,0,0),g,.02);[horn((e*.25,-.1,6.2+(e>0)*.9),e*.75,.62,g) for e in(-1,1)];sph((0,0,7.9),.34,mat('#ff5a28','emit',s=9),par=g);cyl((0,0,7.5),.4,.4,.2,Dk(),par=g)
for p,s,c in(((5.0,-1.6,.8),1.6,'#1f7a86'),((5.2,.4,.65),1.3,'#e8a321'),((5.0,-1.5,2.15),1.1,'#d8482f')):box(p,(s,s,s),paint(c),.10,(0,0,.2));[box((p[0],p[1],p[2]+q*s*.36),(s*1.03,s*1.03,.1),Dk(),.02,(0,0,.2)) for q in(-1,1)]
for q in range(3):cyl((-5.3+q*.2,-1.2+q*2.2,1.15),.85,.85,2.3,paint(['#e06a2a','#3b5b8c','#e9e2d2'][q]),n=32,b=.08);[tor((-5.3+q*.2,-1.2+q*2.2,z),.87,.05,Dk()) for z in(.5,1.2,1.9)]
world(elev=24,rot=-128,strength=1.05,sune=5.4,ang=1.6,sunc='#ffbe8c',top='#3a3fa8',mid='#e07a9a',low='#ffc078')
haze((60,110,170),'#ffb49a',.06)
area((-7,-13,9),(-1.6,-3.6,4),5,230,'#ffd0b0');area((7,-9,7),(-1,-3.6,4),3,220,'#4fe0e8');area((1,4,9),(-1.7,-3.6,4.6),3,330,'#ff7ab0')

import time
def ss(x,a=0,b=1):k=max(0,min(1,(x-a)/(b-a)));return k*k*(3-2*k)
def back(x,a=0,b=1,q=1.7):k=max(0,min(1,(x-a)/(b-a)))-1;return 1+(q+1)*k**3+q*k*k
def lerp(a,b,k):return a+(b-a)*k
FC={}
for n,kw in dict(calm=dict(eye='calm',mouth='smirk',look=(0,.1),brow=.1),blink=dict(eye='closed',mouth='flat'),side=dict(eye='wide',mouth='flat',look=(1.,.5),brow=-.3),shout=dict(eye='scared',mouth='shout',look=(.9,.5),brow=-.6),o=dict(eye='wide',mouth='o',look=(.8,.4),brow=-.5)).items():FC[n]=facemat(face(f'/home/claude/bl/k_{n}.png',iris='#3a6a4a',**kw))
bulb=mat('#ff5a28','emit',s=9).node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];red=bpy.data.lights.new('rd','POINT');red.color=(1,.12,.05);red.shadow_soft_size=.3;rl=link(bpy.data.objects.new('rd',red));rl.location=(2.9,-4.2,8.2)
hw=g.matrix_world;bpy.context.view_layer.update();H0=g.matrix_world@V((.25,-.1,7.1));Hd=(g.matrix_world.to_3x3()@V((sin(.75),-cos(.75),0))).normalized();T0=V((3,105,96))
s_=bpy.context.scene;cd=bpy.data.cameras.new('cam');co=link(bpy.data.objects.new('cam',cd));cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.dof.use_dof=True;cd.clip_end=4000;cd.clip_start=.05;s_.camera=co
def cam(p,q,lens,foc,fst,roll=0):
    co.location=p;e=(V(q)-V(p)).to_track_quat('-Z','Y');co.rotation_mode='QUATERNION';co.rotation_quaternion=e@Euler((0,0,roll)).to_quaternion();cd.lens=lens;cd.dof.focus_distance=max(.2,foc);cd.dof.aperture_fstop=fst
def state(f):
    # acting : hold, blink, anticipation, take, hold
    hy=.12+(-.10*ss(f,33,37)+.62*back(f,37,42,2.2));bz=.0;fn='calm'
    if 28<=f<30:fn='blink'
    if f>=35:fn='side'
    if 37<=f<39:fn='blink'
    if f>=39:fn='o'
    if f>=44:fn='shout'
    k.fm.material_slots[0].material=FC[fn];up=back(f,39,45,1.8);dn=.05*ss(f,35,38)
    k.pose(al=(-.12-.35*up,.16+.35*up,-.3-.5*up),ar=(-.12-1.1*up,.16+.35*up,-.3-1.3*up),ll=.10,lr=-.10,h=(-.04-.12*up,.05*up,hy),b=(.05*ss(f,35,38)-.12*up,0,.14*up));k.g.scale=(1+.03*dn*8,)*2+(1-.35*dn+.03*up*(1-ss(f,45,49)),)
    on=1 if f>=34 and ((f-34)//5)%2==0 else .06;bulb.default_value=60*on;red.energy=1500*on
    if f<=33:
        u=1-(1-f/33)**2.6;p=V((lerp(16,-.75,ss(u)),lerp(-82,-10.6,u),lerp(40,5.0,u**.9)));q=V((lerp(0,-1.6,u),lerp(20,-3.6,u),lerp(20,4.6,u)));cam(p,q,lerp(20,34,ss(u,.4,1)),lerp(80,7.0,u),lerp(8,1.5,u),.16*sin(u*pi))
    elif f<50:
        w=ss(f,33,50);o=.10*math.exp(-(f-33)*.55)*sin((f-33)*1.6);cam((-.75+.12*w,-10.6+.5*w+o*3,5.0-.1*w+o),(-1.6+.15*w,-3.6,4.6+o*.5),34+2*w,7.0-.5*w,1.4)
    elif f<59:
        w=(f-49.5)/9.5;a=ss(w,0,.42);P0=V((-.63,-10.1,4.9));P1=H0+Hd*4.4;P2=H0+Hd*-1.2;p=P0.lerp(P1,a) if w<.42 else P1.lerp(P2,((w-.42)/.58)**1.7);q=V((-1.45,-3.6,4.6)).lerp(H0-Hd*3,a);cam(p,q,lerp(36,26,a),max(.5,(p-H0).length),2.2,-.5*sin(a*pi))
    else:
        w=min(1,(f-58)/22);u=1-(1-w)**2.4;p=T0+V((0,1.5-10*u,.0+7*u**4));cam(p,p+V((-.16*u,-1,-.05-.36*ss(w,.1,.8))),22,60,8,.10*(1-u))
c=s_.cycles;s_.render.engine='CYCLES';c.samples=int(sys.argv[3]);c.use_adaptive_sampling=True;c.adaptive_threshold=.08;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=5;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4;s_.render.use_persistent_data=True;s_.render.resolution_x=int(sys.argv[1]);s_.render.resolution_y=int(sys.argv[2]);s_.render.image_settings.file_format='JPEG';s_.render.image_settings.quality=96;s_.view_settings.view_transform='AgX';s_.view_settings.look='AgX - High Contrast';s_.view_settings.exposure=.30
bpy.types.Scene;L=[float(x) for x in sys.argv[5].split(',')] if ',' in sys.argv[5] else range(*map(int,sys.argv[5].split('-')));os.makedirs(sys.argv[4],exist_ok=True)
MB=len(sys.argv)>6
if MB:s_.render.use_motion_blur=True;s_.render.motion_blur_shutter=.5
def keys(f):
    for x in(co,k.head,k.body,k.g)+tuple(q for p in k.arm for q in p):
        x.keyframe_insert('location',frame=f);x.keyframe_insert('rotation_quaternion' if x is co else 'rotation_euler',frame=f);x.keyframe_insert('scale',frame=f)
    cd.keyframe_insert('lens',frame=f)
if MB:
    for f in range(0,82):state(f);keys(f)
    for ac in bpy.data.actions:
        try:
            for ly in ac.layers:
                for st in ly.strips:
                    for cb in st.channelbags:
                        for fc in cb.fcurves:
                            for kp in fc.keyframe_points:kp.interpolation='LINEAR'
        except Exception as e:print(e)
for f in L:
    o=f'{sys.argv[4]}/{int(f):04d}.jpg'
    if os.path.exists(o):continue
    t0=time.time();state(f)
    if MB:s_.frame_set(int(f))
    s_.render.filepath='//x' and os.path.abspath(o);bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-t0,1),flush=True)
