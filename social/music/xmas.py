"""Original festive arrangement (synthesized) of the 'Jingle Bells' chorus (J. L. Pierpont, 1857, public domain):
sleigh bells, celesta melody, warm chords, bass, soft kick. usage: xmas.py out.wav seconds [bpm] [transpose semitones]"""
import numpy as np, sys, wave
SR=44100; dur=float(sys.argv[2]); BPM=float(sys.argv[3]) if len(sys.argv)>3 else 126.3158
b=60/BPM; n=int(SR*dur); out=np.zeros((n,2)); rng=np.random.default_rng(25+(int(sys.argv[4]) if len(sys.argv)>4 else 0))
TR=int(sys.argv[4]) if len(sys.argv)>4 else 0
hz=lambda m:440*2**((m+TR-69)/12)
E,F,G,C,D,G4=76,77,79,72,74,67
# (note, beats) per phrase; chorus twice
A=[(E,1),(E,1),(E,2),(E,1),(E,1),(E,2),(E,1),(G,1),(C,1.5),(D,.5),(E,4),
   (F,1),(F,1),(F,1.5),(F,.5),(F,1),(E,1),(E,1),(E,.5),(E,.5)]
mel=A+[(E,1),(D,1),(D,1),(E,1),(D,2),(G,2)]+A+[(G,1),(G,1),(F,1),(D,1),(C,4)]
REP=3
chords=[[60,64,67]]*4+[[53,57,60],[60,64,67],[62,66,69],[55,59,62]]+[[60,64,67]]*4+[[53,57,60],[60,64,67],[55,59,62],[60,64,67]]
def add(st,sig,l=1.0,r=1.0):
    st=int(st);L=min(len(sig),n-st)
    if L>0: out[st:st+L,0]+=sig[:L]*l; out[st:st+L,1]+=sig[:L]*r
mel=mel*REP; chords=chords*REP
t0=0
for m,d in mel:  # celesta-like melody
    L=int(min(d*b,1.2)*SR); t=np.arange(L)/SR
    s=(np.sin(2*np.pi*hz(m)*t)+.35*np.sin(2*np.pi*hz(m)*4*t)*np.exp(-t/.08))*np.minimum(1,t/.005)*np.exp(-t/.45)
    add(t0*SR,.16*s); t0+=d*b
for i,ch in enumerate(chords):  # pads + bass
    s0=i*4*b*SR; L=int(4*b*SR); t=np.arange(L)/SR
    pad=sum(np.sin(2*np.pi*hz(m)*t)+.25*np.sin(2*np.pi*hz(m)*2.004*t) for m in ch)*np.minimum(1,t/.3)*np.minimum(1,(4*b-t)/.3)
    add(s0,.035*pad)
    for k in range(4):
        Lb=int(b*SR); tb=np.arange(Lb)/SR; bm=ch[0]-24 if k%2==0 else ch[2]-24
        add(s0+k*b*SR,.16*np.sin(2*np.pi*hz(bm)*tb)*np.exp(-tb/.35))
for k in range(int(dur/b)*2):  # sleigh bells on eighths, accent on beats
    Lh=int(.09*SR); h=rng.standard_normal(Lh); h=np.diff(np.diff(h,prepend=0),prepend=0)
    h*=np.exp(-np.arange(Lh)/SR/(.03 if k%2 else .05))
    add(k*b/2*SR,(.05 if k%2 else .08)*h,.7,1.0)
for k in range(8,int(dur/b)):  # soft kick from bar 3
    Lk=int(.3*SR); tt=np.arange(Lk)/SR; f=50+90*np.exp(-tt/.03)
    add(k*b*SR,.3*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.12))
fade=int(2.5*SR); out[-fade:]*=np.linspace(1,0,fade)[:,None]
out/=np.max(np.abs(out))*1.12
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
