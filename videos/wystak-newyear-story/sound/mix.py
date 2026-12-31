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
rain,cups,fw,bell=[rd(x) for x in('rain','cups','fw','bell')];ch=[rd(f'default_dig_choppy_{i}') for i in(1,2,3)]
def clink(t,at,db,pan=0.,d=.45,r=1.,lo=500):add(pk(filt(rate(seg(cups,at-.012,d,.003,.25),r),lo,9000),db),t-.012,pan)
def knock(t,db,r=.8,pan=0.,k=0):add(pk(filt(seg(rate(ch[k],r),0,.28,.001,.12),110,3000),db),t,pan)
# v2: only the sounds that carry the story, with silence between them. No beds, steps, cloth or crowd.
pop=rd('m2357')
def ding(t,db,pan=0.):add(pk(filt(seg(bell,.5,1.6,.003,1.3),250,5200),db),t,pan)
def boom(t,at,db,hi,pan=0.,d=1.1):add(pk(filt(seg(fw,at-.03,d,.01,.85),45,hi),db),t-.03,pan)
ding(.12,-19,-.35)                                   # January: the shop bell
knock(1.66,-19,1.1,.2,1);add(pk(filt(pop[:int(.35*SR)],200,4500),-17),1.83,.25)   # the tap, first points
clink(4.42,9.16,-18,-.2,.4)                          # March: the cup goes down
r=filt(seg(rain,20,2.6,.5,.9),200,2600);add(rms(r,-41),5.05)                       # July: faint rain, a few drops
for a,t,p in((48.7,5.45,-.3),(8.22,6.2,.2),(68.52,7.0,-.2)):add(pk(filt(seg(rain,a-.01,.16,.002,.12),250,3200),-25),t,p)
knock(8.66,-18,1.1,.15,1);add(pk(filt(rate(pop[:int(.35*SR)],1.12),200,4500),-19),8.85,-.1)   # August: coffee sent
ding(10.0,-19,-.35)                                  # October: the bell again
add(pk(filt(pop[:int(.55*SR)],180,4500),-17),12.93)  # midnight: the phone alert
boom(12.55,90.0,-19,700,-.4);boom(15.02,.78,-18,1500,-.35,1.3);boom(15.95,77.54,-17,1300,.35,1.2);boom(16.75,10.68,-20,1100,-.1,1.2)  # fireworks, far away
knock(17.86,-15,.6,0,0)                              # the sign lands
clink(18.7,6.32,-17,-.1,.8,1.0,700)                  # cheers
bus=filt(bus,45,0);bus[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
bus*=10**(-10/20)/np.abs(bus).max()   # soft on purpose: peaks at -10 dB
w=wave.open('final.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((bus*32767).astype('<i2').tobytes())
