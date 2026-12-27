"""Voix, ambiance et bruitages, tous synthétisés."""
import json, pickle, numpy as np, soundfile as sf
SR=44100; T=json.load(open('temps.json')); L=T['lignes']; P=pickle.load(open('voix.pkl','rb')); N=int(T['duree']*SR); r=np.random.default_rng(4)
v=np.zeros(N+SR*3); b=np.zeros(N+SR*3); X=lambda d: np.arange(int(d*SR))/SR
def met(p,t,s,g): k=int(t*SR); p[k:k+len(s)]+=g*s[:max(0,len(p)-k)]
def bruit(d,c): n=r.standard_normal(int(d*SR)); f=np.fft.rfft(n); q=np.fft.rfftfreq(len(n),1/SR); f*=np.exp(-((q-c[0])/c[1])**2); n=np.fft.irfft(f,len(n)); return n/np.abs(n).max()
for x,l in zip(P,L):
    x=x*(.17/np.sqrt(np.mean(x[np.abs(x)>.02]**2)))
    if l['qui']=='C':                                  # la copie : écho de couloir et ombre grave
        g=np.interp(np.arange(0,len(x),.84),np.arange(len(x)),x); met(v,l['debut']+.012,g[:int(len(x)*1.15)],.33)
        for i,d in enumerate((.13,.26,.4)): met(v,l['debut']+d,x,.3*.55**i)
        x=x*.95
    met(v,l['debut'],x,1)
ouv=L[3]['fin']+.35; ouvf=L[4]['debut']+.1; fin=L[8]['fin']+1.05
x=X(T['duree']); b[:len(x)]+=.05*np.sin(2*np.pi*43*x)*(1+.4*np.sin(2*np.pi*.7*x))+.035*np.sin(2*np.pi*64.7*x)
met(b,0,bruit(1.1,(90,130))*np.exp(-X(1.1)*3.5),.75); met(b,0,sum(np.sin(2*np.pi*f*X(1.3))*np.exp(-X(1.3)*d) for f,d in((311,5),(523,7),(847,9))),.1)
for t in np.arange(.5,ouv,.37): met(b,t+.1*r.random(),bruit(.09,(3200,1500))*np.exp(-X(.09)*30),.09)
for k in range(9): met(b,L[2]['debut']+.12+k*2*np.pi/13,bruit(.04,(1900,1000))*np.exp(-X(.04)*90),.3)
for f,d in((1318,0),(1046,.24)): y=X(1.6); met(b,ouv-.32+d,np.sin(2*np.pi*f*y)*np.exp(-y*3.2)+.3*np.sin(2*np.pi*2.76*f*y)*np.exp(-y*6),.16)
met(b,ouv,bruit(ouvf-ouv,(420,380))*np.sin(np.pi*np.linspace(0,1,int((ouvf-ouv)*SR)))**.5,.3)
y=X(T['duree']-ouv); nap=sum(np.sin(2*np.pi*f*y+2*np.sin(2*np.pi*.3*y+f)) for f in(110,130.8,164.8,155.6))*np.minimum(y/1.2,1); met(b,ouv,nap,.028)
for t in(L[5]['debut']+.5,L[7]['debut']-.12): y=X(.34); met(b,t,bruit(.34,(1100,900))*np.sin(np.pi*y/.34)**2,.38)
t=ouvf
while t<fin-.1:
    for d in(0,.17): y=X(.2); met(b,t+d,np.sin(2*np.pi*(52*y+3*(1-np.exp(-y*30))))*np.exp(-y*16),.5)
    t+=max(.52,.95-.055*(t-ouvf))
y=X(1.0); met(b,L[7]['fin']-.05,sum(np.sin(2*np.pi*f*y*(1+.01*y)) for f in(740,784,1108))*np.minimum(y*8,1)*np.exp(-y*3),.07)
y=X(1.2); met(b,fin,np.sin(2*np.pi*(38*y+16*(1-np.exp(-y*8))))*np.exp(-y*3)+.5*bruit(1.2,(700,900))*np.exp(-y*7),.7)
v=v[:N]; b=b[:N]; env=np.convolve(np.abs(v),np.ones(SR//8)/(SR//8),'same'); m=v+b*(1-.5*np.clip(env/.08,0,1)); m[-1300:]*=np.linspace(1,0,1300)
sf.write('son.wav',np.tanh(m*1.15),SR)
