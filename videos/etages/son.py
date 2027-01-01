"""python3 son.py <épisode> : voix, ambiance et bruitages, tous synthétisés. Les bruitages viennent de ep/<épisode>/sons.json : [nom, début, fin ou null, volume].
Un instant s'écrit "id+0.3" (après le début de la réplique), "id>0.3" (après sa fin), ou un nombre (négatif : depuis la fin)."""
import json, pickle, re, sys, numpy as np, soundfile as sf
SR=44100; E='ep/'+sys.argv[1]; T=json.load(open(E+'/temps.json')); L=T['lignes']; P=pickle.load(open(E+'/voix.pkl','rb')); D=T['duree']; N=int(D*SR); r=np.random.default_rng(4)
l={q['id']:q for q in L}
def inst(e):
    if not isinstance(e,str): return e+D if e<0 else e
    i,s,d=re.fullmatch(r'(\w+)([+>])(-?[\d.]+)',e).groups(); return l[i]['debut' if s=='+' else 'fin']+float(d)
v=np.zeros(N+SR*4); b=np.zeros(N+SR*4); X=lambda d: np.arange(int(d*SR))/SR
def met(p,t,s,g): k=int(t*SR); s=s[:max(0,len(p)-k)]; p[k:k+len(s)]+=g*s
def bruit(d,c): n=r.standard_normal(int(d*SR)); f=np.fft.rfft(n); q=np.fft.rfftfreq(len(n),1/SR); f*=np.exp(-((q-c[0])/c[1])**2); n=np.fft.irfft(f,len(n)); return n/np.abs(n).max()
for x,k in zip(P,L):
    x=x*(.17/np.sqrt(np.mean(x[np.abs(x)>.02]**2)))
    if k['qui']=='G':                                  # monstre : voix abaissée, doublée d'un grondement et d'une grande résonance
        x=np.interp(np.arange(0,len(x),.92),np.arange(len(x)),x); x=x[:int((k['fin']-k['debut'])*SR*1.1)]; g=np.interp(np.arange(0,len(x),.5),np.arange(len(x)),x)[:len(x)]; met(v,k['debut'],g,.24)
        for i,d in enumerate((.09,.21,.37,.55)): met(v,k['debut']+d,x,.17*.6**i)
    if k['qui']=='C' and not k.get('net'):                                  # la copie : écho de couloir et ombre grave
        g=np.interp(np.arange(0,len(x),.84),np.arange(len(x)),x); met(v,k['debut']+.012,g[:int(len(x)*1.15)],.28)
        for i,d in enumerate((.13,.26,.4)): met(v,k['debut']+d,x,.26*.55**i)
    if k.get('gros'):                                  # la même voix, mais géante
        x=np.interp(np.arange(0,len(x),.76),np.arange(len(x)),x)
        for i,d in enumerate((.12,.27,.45)): met(v,k['debut']+d,x,.3*.55**i)
    if k['qui']=='T':
        f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); f*=(q>420)&(q<3000); x=np.tanh(np.fft.irfft(f,len(x))*2.6)*.62
    met(v,k['debut'],x,1)
NOTES=dict(calme=(110,130.8,164.8),mystere=(103.8,130.8,155.6,220),tension=(110,116.5,164.8),peur=(98,103.8,146.8,207.7),danger=(110,116.5,155.6,233),joie=(130.8,164.8,196,261.6))
def nappe(a,z,g,n): y=X(z-a); e=np.minimum(np.minimum(y/.8,(z-a-y)/.6),1).clip(0); met(b,a,sum(np.sin(2*np.pi*f*y+2*np.sin(2*np.pi*.3*y+f)) for f in NOTES[n])*e,g)
def cloche(t,g,fs=((1318,0),(1046,.24))):
    for f,d in fs: y=X(1.6); met(b,t+d,np.sin(2*np.pi*f*y)*np.exp(-y*3.2)+.3*np.sin(2*np.pi*2.76*f*y)*np.exp(-y*6),g)
def coeur(a,z,g):
    t=a
    while t<z:
        q=(t-a)/(z-a)
        for d in(0,.17): y=X(.2); met(b,t+d,np.sin(2*np.pi*(52*y+3*(1-np.exp(-y*30))))*np.exp(-y*16),g*(.6+.6*q))
        t+=1.0-.45*q
def coup(t,g,f=52): y=X(1.2); met(b,t,np.sin(2*np.pi*(f*.75*y+16*(1-np.exp(-y*8))))*np.exp(-y*3)+.5*bruit(1.2,(700,900))*np.exp(-y*7),g)
S=dict(ambiance=lambda a,z,g:met(b,a,1.4*np.sin(2*np.pi*43*X(z-a))*(1+.4*np.sin(2*np.pi*.7*X(z-a)))+np.sin(2*np.pi*64.7*X(z-a)),g),
 porte=lambda a,z,g:met(b,a,bruit(z-a,(420,380))*np.sin(np.pi*np.linspace(0,1,int((z-a)*SR)))**.5,g),
 ding=lambda a,z,g:cloche(a,g), victoire=lambda a,z,g:cloche(a,g,((784,0),(988,.12),(1175,.24),(1568,.36))), boum=lambda a,z,g:coup(a,g), coeur=coeur,
 whoosh=lambda a,z,g:met(b,max(0,a-.1),bruit(.34,(1100,900))*np.sin(np.pi*X(.34)/.34)**2,g),
 boutons=lambda a,z,g:[met(b,t,bruit(.04,(1900,1000))*np.exp(-X(.04)*90),g) for t in np.arange(a,z,2*np.pi/13)],
 bips=lambda a,z,g:[met(b,t,np.sin(2*np.pi*880*X(.12))*np.exp(-X(.12)*22),g) for t in np.linspace(a,z,7)[1:]],
 moteur=lambda a,z,g:met(b,a,(bruit(z-a,(150,110))+.6*np.sin(2*np.pi*58*X(z-a)))*np.minimum(np.minimum(X(z-a)/.3,(z-a-X(z-a))/.3),1).clip(0),g),
 lampes=lambda a,z,g:[met(b,t,bruit(.35,(240,200))*np.exp(-X(.35)*16)+.5*np.sin(2*np.pi*88*X(.35))*np.exp(-X(.35)*14),g) for t in np.linspace(a,z,10)[:-1]],
 coups=lambda a,z,g:[met(b,t+d,(bruit(.16,(260,220))+.8*np.sin(2*np.pi*95*X(.16)))*np.exp(-X(.16)*28),g) for t in np.arange(a,z,.62) for d in(0,.17)],
 pas=lambda a,z,g:[met(b,t,(bruit(.12,(190,160))+.5*np.sin(2*np.pi*70*X(.12)))*np.exp(-X(.12)*32),g) for t in np.arange(a,z,np.pi/10)],
 lueur=lambda a,z,g:met(b,a,sum(np.sin(2*np.pi*f*X(z-a)*(1+.01*X(z-a))) for f in(740,784,1108))*np.minimum(X(z-a)*8,1)*np.exp(-X(z-a)*1.4),g),
 aspire=lambda a,z,g:met(b,a,bruit(z-a,(700,700))*np.linspace(0,1,int((z-a)*SR))**2,g),
 grince=lambda a,z,g:met(b,a,np.sin(2*np.pi*np.cumsum(300+90*np.sin(2*np.pi*2.2*X(z-a))+40*np.sin(2*np.pi*31*X(z-a)))/SR)*np.sin(np.pi*X(z-a)/(z-a)),g),
 bulles=lambda a,z,g:[met(b,t,np.sin(2*np.pi*np.cumsum(300+r.random()*500+2600*X(.11))/SR)*np.sin(np.pi*X(.11)/.11),g*(.4+.6*r.random())) for t in np.arange(a,z,.16)+.1*r.random(len(np.arange(a,z,.16)))],
 sonnerie=lambda a,z,g:[met(b,t,(np.sin(2*np.pi*1180*X(.95))+np.sin(2*np.pi*1420*X(.95)))*(.55+.45*np.sign(np.sin(2*np.pi*22*X(.95))))*np.minimum(np.minimum(X(.95)/.02,(.95-X(.95))/.1),1),g) for t in np.arange(a,z-.5,1.5)],
 klaxon=lambda a,z,g:[met(b,a+d,sum(np.sign(np.sin(2*np.pi*f*X(n))) for f in(349,440))*np.minimum(np.minimum(X(n)/.02,(n-X(n))/.08),1),g) for d,n in((0,.18),(.28,.45))],
 neon=lambda a,z,g:met(b,a,np.sign(np.sin(2*np.pi*100*X(z-a)))*r.random(int((z-a)*SR))*.7,g),
 touches=lambda a,z,g:[met(b,t,(np.sin(2*np.pi*r.choice([697,770,852,941])*X(.11))+np.sin(2*np.pi*r.choice([1209,1336,1477])*X(.11)))*np.minimum(np.minimum(X(.11)/.01,(.11-X(.11))/.02),1),g) for t in np.arange(a,z,.19)],
 tic=lambda a,z,g:[met(b,t,bruit(.03,(2600,900))*np.exp(-X(.03)*140),g) for t in np.arange(a,z,.25)],
 pizz=lambda a,z,g:[met(b,t,(np.sin(2*np.pi*f*X(.3))+.4*np.sin(4*np.pi*f*X(.3)))*np.exp(-X(.3)*13),g) for i,t in enumerate(np.arange(a,z-.3,.21)) for f in [(130.8,0,329.6,392,98,0,329.6,440,146.8,0,349.2,440,98,392,329.6,293.7)[i%16]] if f],   # petite musique rigolote
 vent=lambda a,z,g:met(b,a,bruit(z-a,(500,260))*(1+.6*np.sin(2*np.pi*.35*X(z-a)))*np.minimum(np.minimum(X(z-a)/.6,(z-a-X(z-a))/.6),1).clip(0),g))
for n,a,z,g in json.load(open(E+'/sons.json')):
    a=inst(a); z=D if z is None else inst(z); assert 0<=a<=D+.01,(n,a)
    if n.startswith('nappe:'): nappe(a,z,g,n[6:])
    else: S[n](a,z,g)
v=v[:N]; b=b[:N]; env=np.convolve(np.abs(v),np.ones(SR//8)/(SR//8),'same'); m=v+b*(1-.55*np.clip(env/.08,0,1)); m[-1300:]*=np.linspace(1,0,1300)
sf.write(E+'/son.wav',np.tanh(m*1.15),SR)
