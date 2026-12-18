# -*- coding: utf-8 -*-
import numpy as np, json
from scipy.signal import lfilter, fftconvolve
SR=44100; DUR=75.0; N=int(SR*DUR)
rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def mtof(m): return 440*2**((m-69)/12)
def add(sig,t0,pan=0.0,amp=1.0):
    i=int(t0*SR); 
    if i>=N: return
    sig=sig[:N-i]*amp
    l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    L[i:i+len(sig)]+=sig*l; R[i:i+len(sig)]+=sig*r
def env(n,a,d,s,r,sus_lvl=.7):
    e=np.ones(n)*sus_lvl
    na=int(a*SR); nd=int(d*SR); nr=int(r*SR)
    na=min(na,n); e[:na]=np.linspace(0,1,na,endpoint=False) if na>0 else 1
    if nd>0 and na+nd<=n: e[na:na+nd]=np.linspace(1,sus_lvl,nd)
    if nr>0: e[-nr:]*=np.linspace(1,0,nr)
    return e
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); return lfilter([1-a],[1,-a],x)
def pad(midis,dur,amp=.1,bright=1800,att=1.8,rel=2.0):
    n=int(dur*SR); t=np.arange(n)/SR; out=np.zeros(n)
    for m in midis:
        f=mtof(m)
        for det in (-6,0,5):
            ff=f*2**(det/1200)
            ph=rng.uniform(0,6.28)
            out+=(np.sin(2*np.pi*ff*t+ph)+.35*np.sin(4*np.pi*ff*t+ph)+.15*np.sin(6*np.pi*ff*t))/3
    out=lp(out,bright)*env(n,att,0,0,rel,1.0)
    return out*amp/len(midis)**.5
def pluck(m,dur=1.6,amp=.2,tone=.5):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    x=np.sin(2*np.pi*f*t)*np.exp(-t*3.2)+.4*np.sin(2*np.pi*f*2.0*t)*np.exp(-t*6)+tone*.25*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*14)
    x*=np.minimum(1,t*400)
    return x*amp
def piano(m,dur=3.2,amp=.2):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    x=sum((1/(k**1.3))*np.sin(2*np.pi*f*k*t*(1+.0003*k*k))*np.exp(-t*(1.2+.9*k)) for k in range(1,7))
    x*=np.minimum(1,t*300)
    return lp(x,3500)*amp
def kick(amp=.35):
    n=int(.45*SR); t=np.arange(n)/SR; f=45+80*np.exp(-t*28)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)*amp
def shaker(amp=.05,dur=.09):
    n=int(dur*SR); x=rng.normal(0,1,n)
    x=x-lp(x,5000)  # hp
    return x*np.exp(-np.arange(n)/SR*45)*amp
def tick(amp=.05):
    n=int(.03*SR); x=rng.normal(0,1,n); x=x-lp(x,3000)
    return x*np.exp(-np.arange(n)/SR*140)*amp
def bass(m,dur,amp=.2):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    x=np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t)
    return lp(x,400)*env(n,.05,0,0,.5,1.0)*amp

BPM=72; BEAT=60/BPM
# --- escenas (segundos) ---
S=[0,5.0,19.0,31.0,49.2,65.4,75.0]
# progresiones (midi): C, Am, F, G
C=[48,55,60,64,67]; Am=[45,57,60,64]; F=[41,57,60,65]; G=[43,55,59,62]; Cm9=[48,55,59,62,64]
def tri(ch): return ch[1:]
# S1: intro — pad cálido, campana suave
add(pad([48,55,62,64,67],6.5,.16,1500,att=2.2,rel=2.5),0)
add(bass(36,6,.16),0.2)
for i,m in enumerate([76,79,83]): add(pluck(m,2.5,.09,.8),0.8+i*.5,pan=.3*(i-1))
# S2: tensión — pad menor con nota disonante, pulso grave, ticks crecientes
t0=S[1]
chords=[[45,52,57,60,64],[41,48,57,60,65],[43,50,55,59,62],[45,52,57,59,62]]
d=(S[2]-S[1])/4
for i,ch in enumerate(chords):
    add(pad(ch,d+2.2,.13,1100+i*120,att=1.6,rel=2.2),t0+i*d)
    add(bass(ch[0]-12,d+.6,.17),t0+i*d)
add(pad([71,72],14,.035,900,att=3,rel=2.5),t0+1,pan=-.3)  # roce disonante (B-C)
for k in range(int((S[2]-S[1]-.5)/BEAT)):                    # pulso de corazón
    tt=t0+.5+k*BEAT*2
    add(kick(.16),tt); add(kick(.1),tt+.28)
for k in range(int((S[2]-S[1]-6)/(BEAT/2))):                  # relojito (ticks) que se acelera
    tt=t0+6+k*(BEAT/2)
    if tt<S[2]-.2: add(tick(.025+.03*(tt-t0)/14),tt,pan=.4 if k%2 else -.4)
# S3: resolución — Do mayor, arpegio brillante
t0=S[2]; dd=(S[3]-S[2])/3
for i,ch in enumerate([C,G,[48,55,60,64,67]]):
    add(pad(ch+[72],dd+2.4,.14,2600,att=1.2,rel=2.4),t0+i*dd)
    add(bass(ch[0]-12 if ch[0]>40 else ch[0],dd+.4,.17),t0+i*dd)
arp=[72,76,79,84,79,76]
k=0; tt=t0+.2
while tt<S[3]-.3:
    base=[0,7,0][min(2,int((tt-t0)//dd)) ]
    add(pluck(arp[k%6]+base,1.3,.11,.7),tt,pan=((k%4)-1.5)*.25)
    tt+=BEAT/2; k+=1
# S4: impulso — percusión suave y progresión C G Am F
t0=S[3]; span=S[4]-S[3]; dd=span/4
for i,ch in enumerate([C,G,Am,F]):
    add(pad(ch+[ch[0]+24],dd+2.4,.14,3000,att=.9,rel=2.4),t0+i*dd)
    add(bass(ch[0]-12,dd+.3,.2),t0+i*dd)
tt=t0+1.2;k=0
while tt<S[4]-.3:
    add(kick(.26 if k%4==0 else .2),tt) if k%2==0 else None
    add(shaker(.045+.015*(k%2)),tt+BEAT/2); 
    tt+=BEAT;k+=1
k=0; tt=t0
prog=[[72,76,79,84],[71,74,79,83],[69,72,76,81],[69,72,77,81]]
while tt<S[4]-.3:
    i=min(3,int((tt-t0)//dd)); p=prog[i]
    add(pluck(p[[0,1,2,3,2,1,2,3][k%8]],1.2,.1,.8),tt,pan=((k%4)-1.5)*.3)
    tt+=BEAT/2;k+=1
# S5: emoción — piano suave, pad de cuerdas, sin percusión
t0=S[5-1]; span=S[5]-S[4]; dd=span/4
for i,ch in enumerate([F,C,G,Am]):
    add(pad(ch+[ch[0]+12],dd+3,.13,1800,att=2.2,rel=3),t0+i*dd)
    add(bass(ch[0]-12,dd+.5,.13),t0+i*dd)
notes=[(0,77),(1.6,72),(3.2,69),(4.8,72),(6.5,67),(8.0,71),(9.6,74),(11.2,79),(13.2,72),(14.8,76)]
for dt,m in notes: add(piano(m,3.6,.17),t0+dt+.4,pan=.15)
# S6: cierre — acorde brillante, campanas, cola larga
t0=S[5]
add(pad([48,55,60,64,67,72,76],11.5,.2,3800,att=1.0,rel=3.2),t0-.2)
add(bass(36,8,.18),t0)
for i,m in enumerate([84,88,91,96,91,88,84,79]):
    add(pluck(m,2.4,.1,1.0),t0+.4+i*.55,pan=((i%3)-1)*.35)
add(piano(72,5,.2),t0+.3)
# --- reverb ---
def reverb(x,wet=.32,sec=2.6):
    n=int(sec*SR); t=np.arange(n)/SR
    ir=rng.normal(0,1,n)*np.exp(-t*2.4); ir=lp(ir,4500)
    ir/=np.sqrt((ir**2).sum())
    y=fftconvolve(x,ir)[:N]
    return x*(1-wet)+y*wet*1.4
L=reverb(L); R=reverb(R)
# --- master ---
def smooth_gain(x):
    return x
fade=np.ones(N); fi=int(1.5*SR); fo=int(4.0*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)**1.6
# automatización de nivel por escena (bajo, para convivir con la voz)
g=np.ones(N)*.8
def seg(a,b,v):
    g[int(a*SR):int(b*SR)]=v
seg(S[0],S[1],.75); seg(S[1],S[2],.85); seg(S[2],S[3],.9); seg(S[3],S[4],1.0); seg(S[4],S[5],.85); seg(S[5],S[6],.95)
from scipy.ndimage import uniform_filter1d
g=uniform_filter1d(g,int(1.0*SR))
L*=fade*g; R*=fade*g
pk=max(np.abs(L).max(),np.abs(R).max()); L/=pk; R/=pk
rms=np.sqrt((L**2+R**2).mean()/2)
tgt=10**(-23/20)  # ~ -23 dBFS RMS: cama musical
k=tgt/rms; L*=k; R*=k
print('peak',max(np.abs(L).max(),np.abs(R).max()),'rms dB',20*np.log10(np.sqrt((L**2+R**2).mean()/2)))
import wave
st=np.stack([L,R],1); st=np.clip(st,-1,1)
w=wave.open('musica-manifiesto.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
