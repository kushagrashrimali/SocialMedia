import numpy as np,wave,glob
SR=48000;D=20.0;N=int(SR*D);bus=np.zeros((N,2));rng=np.random.default_rng(4)
def rd(f):
    w=wave.open('rec/'+f+'.wav');a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels())/32768
    return (a if a.shape[1]==2 else np.repeat(a,2,1)).astype(float)
def filt(a,lo=0,hi=0,o=2):
    n=len(a);F=np.fft.rfft(a,2*n,axis=0);f=np.fft.rfftfreq(2*n,1/SR);g=np.ones_like(f)
    if lo:g*=1/np.sqrt(1+(lo/np.maximum(f,1))**(2*o))
    if hi:g*=1/np.sqrt(1+(f/hi)**(2*o))
    return np.fft.irfft(F*g[:,None],axis=0)[:n]
def seg(a,t0,d,fi=.004,fo=.08):
    s=a[int(t0*SR):int((t0+d)*SR)].copy();i=max(1,int(fi*SR));o=max(1,int(fo*SR));s[:i]*=np.linspace(0,1,i)[:,None];s[-o:]*=(np.linspace(1,0,o)**1.5)[:,None];return s
def rate(a,r):
    n=int(len(a)/r);x=np.arange(n)*r;i=np.arange(len(a));return np.stack([np.interp(x,i,a[:,c]) for c in(0,1)],1)
def pk(a,db):return a/np.abs(a).max()*10**(db/20)
def rms(a,db):return a/np.sqrt((a**2).mean())*10**(db/20)
def add(a,t,pan=0.):
    i=int(t*SR);
    if i<0:a=a[-i:];i=0
    n=min(len(a),N-i);l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414;bus[i:i+n]+=a[:n]*[l,r]
def env(a,pts):
    t=np.arange(len(a))/SR;return a*np.interp(t,[p[0] for p in pts],[p[1] for p in pts])[:,None]
rain,cups,fw,ny,bell,meow=[rd(x) for x in('rain','cups','fw','ny','bell','meow')];st=[rd(f'default_snow_footstep_{i}') for i in range(1,6)];ch=[rd(f'default_dig_choppy_{i}') for i in(1,2,3)]
fi=[0]
def step(t,db=-17,pan=0.,r=.72):
    fi[0]+=1;s=rate(st[fi[0]%5],r*rng.uniform(.95,1.06));thud=np.sin(2*np.pi*np.cumsum(np.linspace(105,62,int(.13*SR)))/SR)*np.exp(-np.arange(int(.13*SR))/SR*34)
    q=pk(filt(s,90,3200),0)*.55;m=min(len(q),len(thud));q[:m]+=thud[:m,None]*.75;add(pk(q,db),t,pan)
def cloth(t,d=.35,db=-27,pan=0.,hi=4200):   # felt / wool rubbing, from the real crunch recordings, slowed and smoothed
    q=np.concatenate([rate(st[(k+fi[0])%5],.55) for k in range(4)]);q=filt(q,350,hi)[:int(d*SR)];e=np.sin(np.linspace(0,np.pi,len(q)))**.8;add(pk(q*e[:,None],db),t,pan);fi[0]+=1
def clink(t,at,db,pan=0.,d=.45,r=1.,lo=500):add(pk(filt(rate(seg(cups,at-.012,d,.003,.25),r),lo,9000),db),t-.012,pan)
def knock(t,db,r=.8,pan=0.,k=0):add(pk(filt(seg(rate(ch[k],r),0,.28,.001,.12),110,3000),db),t,pan)
# --- places
tone=filt(np.concatenate([seg(cups,110,9,.5,.5),seg(cups,118,9,.5,.5),seg(cups,126,4,.5,.5)]),120,2600)[:N];tone=np.pad(tone,((0,N-len(tone)),(0,0)))
add(env(rms(tone,-34),[(0,0),(.1,1),(4.9,1),(5.1,.5),(9.9,.5),(10.1,1.2),(12,1),(20,.8)]),0)
R=filt(seg(rain,20,6.6,.02,.3),140,8500);add(env(rms(R,-20),[(0,0),(.3,.9),(.55,1),(2.6,1),(2.9,.62),(5.1,.55),(5.35,0),(6.6,0)]),4.72)
for a,t,p in((48.7,5.5,-.3),(8.22,6.3,.2),(68.52,7.2,-.2)):add(pk(filt(seg(rain,a-.01,.25,.002,.15),300,7000),-21),t,p)
# --- January
add(pk(filt(seg(bell,.2,2.2,.01,1.2),250,8000),-15),.02,-.5)
for i,t in enumerate((.31,.625,.94,1.25)):step(t,-15,[-.7,-.45,-.25,-.1][i])
cloth(1.27,.3,-25,.05);knock(1.66,-17,1.25,.25,1);add(pk(filt(rate(rd('m2357')[:int(.35*SR)],1.),200,6000),-19),1.83,.35);cloth(1.85,.75,-26,.4,3200);step(2.25,-24,.4)
# --- March
clink(3.08,39.16,-17,-.25);cloth(3.42,.3,-27,-.3);clink(4.42,9.16,-15,-.2);step(4.55,-22,-.4);step(4.85,-23,-.4);clink(3.75,18.28,-27,.6)
# --- July: thread drops, cat jumps down
cloth(5.4,.6,-19,-.05,3600);step(5.95,-19,-.2,.6);cloth(6.12,.25,-25,-.2);step(6.58,-15,-.5,.95);cloth(6.6,.25,-24,-.5)
add(pk(filt(seg(meow,.08,.98,.01,.1),200,8000),-19),6.86,-.45)
# --- August
cloth(7.5,.35,-21,.2);step(7.72,-20,.25,.8);knock(8.66,-16,1.25,.2,1);clink(8.83,39.16,-20,.15,.35,1.12);w=rd('m1461');add(pk(filt(w,200,5000)[:int(1.2*SR)],-24),8.8,-.2);step(9.1,-23,.2);step(9.55,-24,.2)
# --- October
add(pk(filt(seg(bell,.2,1.7,.01,1.),250,8000),-15),9.98,-.5)
for t,p in((10.2,-.7),(10.45,-.45),(10.53,-.7),(10.77,-.4),(11.0,-.15)):step(t,-15,p)
clink(11.2,9.16,-16,-.2);clink(11.5,42.54,-20,-.3)
# --- midnight
cloth(12.0,.3,-21,0);step(12.25,-21,0,.8)
def buzz(t,d,db):
    x=np.arange(int(d*SR))/SR;f=158+2.5*np.sin(2*np.pi*3*x);p=2*np.pi*np.cumsum(f)/SR;s=np.sin(p)+.45*np.sin(2*p+.4)+.22*np.sin(3*p)+.12*np.sin(5*p);s=np.tanh(1.6*s)*(1+.12*rng.standard_normal(len(x)));e=np.minimum(1,x/.02)*np.minimum(1,(d-x)/.05);a=np.repeat((s*e)[:,None],2,1);add(pk(filt(a,110,2200),db),t)
buzz(12.93,.2,-17);buzz(13.2,.26,-17);add(pk(filt(rd('m2357')[:int(.55*SR)],180,7000),-14),12.95)
# fireworks outside: muffled by the window at midnight, open and near at the party
F=seg(fw,76.95,8,.15,1.4);add(env(rms(filt(F[:int(2.75*SR)],60,1500),-19),[(0,0),(.08,1),(2.3,1),(2.75,0)]),12.42)
add(env(rms(filt(F,60,6500),-15),[(0,0),(.25,1),(2.4,1),(2.9,.62),(4.3,.55),(5.0,0),(8,0)])[:int(5.1*SR)],14.93)
C=seg(ny,186.6,5.2,.3,1.2);add(env(rms(filt(C,350,6000),-22),[(0,0),(.4,1),(2.6,1),(3.2,.7),(4.6,.5),(5.1,0)]),14.95)
for i in range(5):step(15.0+i*.5,-20,[-.5,.4,-.1][i%3])
# --- the sign
cloth(17.5,.35,-20,0);knock(17.86,-11,.62,0,0);knock(18.2,-19,.7,.15,2);knock(18.55,-25,.75,-.1,1)
clink(18.75,6.32,-15,-.15,.8,1.0,700)
bus=filt(bus,45,0);bus[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
def comp(b,th=-24,ra=2.6):
    p=np.sqrt(np.convolve((b**2).mean(1),np.ones(960)/960,'same')+1e-10);d=20*np.log10(p);g=np.where(d>th,(th-d)*(1-1/ra),0);g=np.convolve(g,np.ones(1440)/1440,'same');return b*10**(g/20)[:,None]
bus=comp(bus);bus/=np.abs(bus).max()/.8
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((bus*32767).astype('<i2').tobytes())
m=meow.mean(1);n=SR//10;print('meow env',[round(20*np.log10(np.sqrt((m[i:i+n]**2).mean())+1e-9)) for i in range(0,len(m)-n,n)])
