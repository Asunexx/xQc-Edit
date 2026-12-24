# Tum sozler ayni yukseklige (SOZ LUFS) getirilir; muzik soz altinda bant bant kisilir.
import subprocess,numpy as np,os,json
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from olc import lufs,kw,K
from zaman import *
C=os.path.join(K,'..','klipler');SR=44100;N=int(END*SR);T=np.arange(N)/SR
SOZ=-13.0
sr,x=wavfile.read(os.path.join(K,'referans_ses.wav'));x=x/32768
def bp(y,f,t):return sosfiltfilt(butter(3,f,t,fs=SR,output='sos'),y,axis=0)
def yerlestir(y,t):
    o=np.zeros((N,)+y.shape[1:]);i=int(t*SR);n=max(0,min(len(y),N-i))
    if n: o[i:i+n]=y[:n]
    return o
def fade(y,a,b):
    w=np.ones(len(y));a,b=int(a*SR),int(b*SR);w[:a]=np.linspace(0,1,a);w[-b:]*=np.linspace(1,0,b);return y*(w if y.ndim==1 else w[:,None])
st=lambda m,k=.3,ms=11:np.stack([m,m*(1-k)+k*np.concatenate([np.zeros(int(ms*44.1)),m[:-int(ms*44.1)]])],1)
R=lambda a,b:x[int(a*SR):int(b*SR)]
mid=lambda y:y.mean(1)
side=lambda y:(y[:,0]-y[:,1])/2
def olcek(y,h):return y*10**((h-lufs(np.repeat(y[:,None],2,1) if y.ndim==1 else y,SR,0,len(y)/SR))/20)
def esitle(y,h=SOZ):   # yavas seviye esitleyici + son LUFS ayari
    e=np.sqrt(uniform_filter1d(y**2,int(.25*SR))+1e-10);ref=np.sqrt((y[abs(y)>.02]**2).mean())
    g=np.clip((ref/np.maximum(e,ref*.18))**.75,.4,2.6);y=y*uniform_filter1d(g,int(.08*SR))
    for _ in range(2):
        y=olcek(y,h);c=.80;y=np.where(abs(y)>.5,np.sign(y)*(.5+(c-.5)*np.tanh((abs(y)-.5)/(c-.5))),y)
    return olcek(y,h)
def netlik(y):return y+.75*bp(y,[1800,5000],'band')-.35*bp(y,[200,500],'band')   # konusmayi pad'den ayirir
def soz(f,a,b):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',os.path.join(C,f+'.mp4'),'-vn','-ac','1','-ar',str(SR),'-af','highpass=f=95,afftdn=nr=10:nf=-38,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3.5','-f','f32le','-'],capture_output=True,check=True).stdout
    return fade(np.frombuffer(r,'f4').astype(float),.02,.03)
FI='fired_2131628571294683136';ZE='zerg_2132225380752740352'
VO=[('bad game','vod_badgame',53.02,54.42,.30),('new era','mocap_2132327415787499520',30.70,34.02,1.98),
('past / new',ZE,5.40,7.64,XQ),('work on it, go',ZE,30.36,33.12,18.67+DD),('yapped..delivered',FI,116.86,121.12,21.78+DD),('what we do',ZE,40.48,41.655,29.60+DD)]
v=np.zeros(N);L=[];eko=np.zeros((N,2))
def yanki(y,t,gec,geri,seviye,tekrar=6):   # ping-pong echo: her tekrar daha koyu ve daha kisik
    global eko
    z=bp(y,[260,4200],'band')
    for k in range(1,tekrar+1):
        g=seviye*geri**(k-1);p=.78 if k%2 else .22
        eko+=yerlestir(np.stack([z*(1-p),z*p],1)*g*1.4,t+k*gec);z=bp(z,3600*.8**k+900,'low')
B=.4062
EKO={'bad game':(.30,.45,.33),'new era':(.30,.45,.33),'past / new':(B*.75,.55,.55),'work on it, go':(B,.34,.17,3),'yapped..delivered':(B,.34,.19,3),'what we do':(.36,.58,.55,8)}
for n,f,a,b,t in VO: y=esitle(soz(f,a,b),SOZ+{'what we do':-1,'work on it, go':1.2,'yapped..delivered':.6}.get(n,0));v+=yerlestir(y,t);yanki(y,t,*EKO[n]);L.append((n,t+.03,t+b-a-.03))
G=[('G: one man',0.05,2.05),('G: course of life',2.05,4.32),('G: ruling the world',4.32,6.62),('G: part of this world',6.85,9.62),('G: privileged class',9.62,11.5),('G: absolute power',11.93,14.55)]
for n,a,b in G:
    o=GR-11.93 if 'power' in n else P
    v+=yerlestir(fade(esitle(netlik(bp(mid(R(a,b)),110,'high')),SOZ-(2 if 'power' in n else 0)),.02,.03),o+a);L.append((n,o+a+.08,o+b-.05))
_,gd=wavfile.read(os.path.join(K,'god.wav'));gd=gd[int(1.20*SR):int(1.62*SR)]/32768;gd=netlik(bp(gd,[110,6500],'band'));gd=fade(olcek(gd,-7.8),.006,.10);gd=gd+.6*bp(gd,[1500,5000],'band')
v+=yerlestir(gd,D-.02);yanki(gd,D-.02,B,.62,.62,7);L.append(('G: GOD',D,D+.36))
json.dump(L,open(os.path.join(K,'sozler.json'),'w'))
# muzik
pad=st(side(R(0,11.93)));pad=fade(olcek(pad,-25.5),.05,.05)
on=st(side(R(6.8,11.9)));on=np.concatenate([on,on[::-1]])[:int((P+.4)*SR)];on=fade(olcek(on,-24.5),.8,.45)
dr=R(14.62,29.04);drop=fade(np.stack([bp(mid(dr),135,'low')]*2,1)*1.25+st(bp(side(dr),135,'high'),.6,9)*1.9,.003,.003);drop=olcek(drop,-11.0)
tail=st(side(R(29.04,30.9)))*1.0*np.linspace(1,0,int(30.9*SR)-int(29.04*SR))[:,None]**1.5
sakin=yerlestir(on,0)+yerlestir(pad,P);vur=yerlestir(drop,D)
def acik(don=.26):
    e=np.zeros(N)
    for n,a,b in L: e[int((a-.06)*SR):int((b+.05)*SR)]=1
    return uniform_filter1d(e,int(don*SR))
E=acik();E[(T>=D-.002)&(T<D+1)]=1.0*np.exp(-np.maximum(T[(T>=D-.002)&(T<D+1)]-D-.3,0)/.08);E=E[:,None]
lo,hi=bp(vur,180,'low'),None;hi=vur-lo
db=lambda d:10**(d*E/20)
muz=sakin*db(-3)+lo*db(-8.5)+hi*db(-20)+yerlestir(tail,29.04+DD)
def boom(t,g,f0=70,d=.9):
    u=np.maximum(T-t,0);return (T>=t)*g*np.sin(2*np.pi*(38*u+(f0-38)*.12*(1-np.exp(-u/.12))))*np.exp(-u/d*3)
r=np.clip((T-(D-.9))/.9,0,1)**3*(T<D-.02);air=bp(np.random.default_rng(3).standard_normal(N),[500,5000],'band')*r*.035
muz=muz+np.stack([boom(D,.30)+boom(P+11.93,.20,60,.9)+boom(29.04+DD,.32,60,1.4)+air]*2,1)
s=np.stack([v]*2,1)
def sinir(y,c=.80):   # ileri bakisli sinirlayici, sabit kazanc
    p=abs(y).max(1);g=np.minimum(1,c/np.maximum(p,1e-9));n=int(.004*SR);g=uniform_filter1d(minimum_filter1d(g,2*n+1),n);return y*g[:,None]
w=lambda n,y:wavfile.write(os.path.join(K,n),SR,(np.clip(y,-1,1)*32767).astype('i2'))
e_=uniform_filter1d(E[:,0],int(.05*SR))[:,None];eko*=(1-.45*e_)
w('soz_stem.wav',s);w('muzik_stem.wav',muz);w('mix.wav',sinir(s+eko+muz));w('muziksiz.wav',sinir(s+eko))
