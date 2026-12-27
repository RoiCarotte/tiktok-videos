"""Voix, ambiance et bruitages, tous synthétisés. Les instants OUV, NOIR, ETEINT, FERME, FINALE sont les mêmes que dans scene.html."""
import json, pickle, numpy as np, soundfile as sf
SR=44100; T=json.load(open('temps.json')); L=T['lignes']; P=pickle.load(open('voix.pkl','rb')); D=T['duree']; N=int(D*SR); r=np.random.default_rng(4)
l={q['id']:q for q in L}; dt=lambda i,d=0:l[i]['debut']+d; fn=lambda i,d=0:l[i]['fin']+d
OUV=(fn('r6',.45),fn('r6',1.55)); NOIR=(fn('c3',.1),fn('c3',1.75)); ETEINT=(fn('e3',.35),fn('e4',.1)); FERME=(dt('f1',-.15),dt('f4',.3)); FINALE=fn('f4',1.35)
v=np.zeros(N+SR*4); b=np.zeros(N+SR*4); X=lambda d: np.arange(int(d*SR))/SR
def met(p,t,s,g): k=int(t*SR); s=s[:max(0,len(p)-k)]; p[k:k+len(s)]+=g*s
def bruit(d,c): n=r.standard_normal(int(d*SR)); f=np.fft.rfft(n); q=np.fft.rfftfreq(len(n),1/SR); f*=np.exp(-((q-c[0])/c[1])**2); n=np.fft.irfft(f,len(n)); return n/np.abs(n).max()
for x,k in zip(P,L):
    x=x*(.17/np.sqrt(np.mean(x[np.abs(x)>.02]**2)))
    if k['qui']=='C':                                  # la copie : écho de couloir et ombre grave
        g=np.interp(np.arange(0,len(x),.84),np.arange(len(x)),x); met(v,k['debut']+.012,g[:int(len(x)*1.15)],.28)
        for i,d in enumerate((.13,.26,.4)): met(v,k['debut']+d,x,.26*.55**i)
    met(v,k['debut'],x,1)
x=X(D); b[:len(x)]+=.05*np.sin(2*np.pi*43*x)*(1+.4*np.sin(2*np.pi*.7*x))+.035*np.sin(2*np.pi*64.7*x)
met(b,0,bruit(1.1,(90,130))*np.exp(-X(1.1)*3.5),.75); met(b,0,sum(np.sin(2*np.pi*f*X(1.3))*np.exp(-X(1.3)*d) for f,d in((311,5),(523,7),(847,9))),.1)
for t in np.arange(.5,OUV[0],.43): met(b,t+.1*r.random(),bruit(.09,(3200,1500))*np.exp(-X(.09)*30),.06)
for k in range(int((fn('p3')-dt('p3'))/(2*np.pi/13))): met(b,dt('p3',.1)+k*2*np.pi/13,bruit(.04,(1900,1000))*np.exp(-X(.04)*90),.3)
met(b,dt('p4',.45),bruit(.5,(160,120))*np.exp(-X(.5)*9),.5)
# nappe : trois couleurs selon le moment, volume qui monte
def nappe(a,z,notes,g): y=X(z-a); e=np.minimum(np.minimum(y/1.2,(z-a-y)/.6),1).clip(0); met(b,a,sum(np.sin(2*np.pi*f*y+2*np.sin(2*np.pi*.3*y+f)) for f in notes)*e,g)
nappe(dt('r1'),OUV[0],(110,130.8,164.8),.02); nappe(OUV[0],dt('d1'),(103.8,130.8,155.6,220),.026); nappe(dt('d1'),dt('e1'),(110,116.5,164.8),.028); nappe(dt('e1'),FERME[0],(98,103.8,146.8,207.7),.032); nappe(FERME[0],D,(110,116.5,155.6,233),.038)
for f,d in((1318,0),(1046,.24)): y=X(1.6); met(b,OUV[0]-.32+d,np.sin(2*np.pi*f*y)*np.exp(-y*3.2)+.3*np.sin(2*np.pi*2.76*f*y)*np.exp(-y*6),.16)
def porte(a,z,g): met(b,a,bruit(z-a,(420,380))*np.sin(np.pi*np.linspace(0,1,int((z-a)*SR)))**.5,g)
porte(*OUV,.3); porte(*FERME,.16)
for i in range(9): y=X(.35); met(b,NOIR[0]-1.2+i/9*1.55,bruit(.35,(240,200))*np.exp(-y*16)+.5*np.sin(2*np.pi*88*y)*np.exp(-y*14),.22+.05*i)
y=X(.5); met(b,NOIR[1],np.sin(2*np.pi*120*y)*np.exp(-y*5)+.6*bruit(.5,(2400,900))*np.exp(-y*14),.3)
y=X(ETEINT[1]-ETEINT[0]); met(b,ETEINT[0],sum(np.sin(2*np.pi*f*y*(1+.01*y)) for f in(740,784,1108))*np.minimum(y*8,1)*np.exp(-y*1.4),.06); y=X(.4); met(b,ETEINT[0],bruit(.4,(200,170))*np.exp(-y*12),.5)
for t in(dt('p2',-.05),dt('p3',-.03),dt('c2',-.1),dt('d2',.5),dt('d4',-.05),dt('d6',-.05),dt('e1',-.1),dt('f2',-.05),dt('f3',-.05)): y=X(.34); met(b,max(0,t-.1),bruit(.34,(1100,900))*np.sin(np.pi*y/.34)**2,.26)
y=X(1.4); met(b,dt('d7',-.05),np.sin(2*np.pi*(46*y+10*(1-np.exp(-y*10))))*np.exp(-y*3),.5)
t=dt('d1')
while t<FINALE-.1:
    q=(t-dt('d1'))/(FINALE-dt('d1'))
    for d in(0,.17): y=X(.2); met(b,t+d,np.sin(2*np.pi*(52*y+3*(1-np.exp(-y*30))))*np.exp(-y*16),.26+.3*q)
    t+=1.0-.45*q
for t in(fn('f4',.35),fn('f4',.7),fn('f4',1.05)): y=X(.05); met(b,t,bruit(.05,(2600,900))*np.exp(-y*80),.3)
y=X(1.2); met(b,FINALE,np.sin(2*np.pi*(38*y+16*(1-np.exp(-y*8))))*np.exp(-y*3)+.5*bruit(1.2,(700,900))*np.exp(-y*7),.7)
v=v[:N]; b=b[:N]; env=np.convolve(np.abs(v),np.ones(SR//8)/(SR//8),'same'); m=v+b*(1-.55*np.clip(env/.08,0,1)); m[-1300:]*=np.linspace(1,0,1300)
sf.write('son.wav',np.tanh(m*1.15),SR)
