import struct,subprocess
B=.36;TPQ=480;us=int(B*1e6)
ev=[]
def n(ch,p,b,d,v):ev.append((int(b*TPQ),1,ch,p,v));ev.append((int((b+d)*TPQ),0,ch,p,0))
# last line of Auld Lang Syne (traditional), key of F: G. F G A | F. D D C | F
mel=[(79,0,1.5),(77,1.5,.5),(79,2,1),(81,3,1),(77,4,1.5),(74,5.5,.5),(74,6,1),(72,7,1),(77,8,5)]
for p,b,d in mel:
    v=[88,70,78,86,86,66,74,72,96][[m[1] for m in mel].index(b)];n(0,p,b,d,v);n(1,p+12 if b==8 else p,b,d,46)
ch={0:(48,[64,67,70]),2:(48,[64,67,70]),4:(46,[62,65,70]),6:(48,[64,67,70]),8:(41,[57,60,65])}
for b,(ba,tr) in ch.items():
    n(2,ba,b,1.8 if b<8 else 4.5,58)
    if b<8:
        for k,t in enumerate(tr):n(3,t,b+1+k*.03,.9,40)
    else:
        for k,t in enumerate([53,57,60,65,69]):n(3,t,b+k*.09,4.5,50-k*2)
for k,p in enumerate([84,89,93]):n(0,p,10+k*.5,3,[54,58,50][k])
for b in (8,):n(1,96,b+.5,3,30)
ev.sort(key=lambda e:(e[0],e[1]))
def vl(x):
    o=[x&127];x>>=7
    while x:o.insert(0,(x&127)|128);x>>=7
    return bytes(o)
t=b'\x00\xff\x51\x03'+struct.pack('>I',us)[1:]
for c,p,vol in((0,10,112),(1,8,92),(2,32,80),(3,24,84)):t+=b'\x00'+bytes([0xC0|c,p])+b'\x00'+bytes([0xB0|c,7,vol])+b'\x00'+bytes([0xB0|c,91,62])+b'\x00'+bytes([0xB0|c,10,[70,52,64,48][c]])
q=0
for tk,on,c,p,v in ev:t+=vl(tk-q)+bytes([(0x90 if on else 0x80)|c,p,v]);q=tk
t+=b'\x83\x00\xff\x2f\x00'
open('jingle.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPQ)+b'MTrk'+struct.pack('>I',len(t))+t)
subprocess.run('fluidsynth -ni -g 0.6 -r 48000 -F rec/jingle_raw.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 jingle.mid >/dev/null 2>&1; ffmpeg -v error -y -i rec/jingle_raw.wav -ac 2 -ar 48000 -c:a pcm_s16le rec/jingle.wav',shell=True)
