# v4: orijinal kayda en az mudahale. Griffith bolumu ham; patlamada yalniz konusma bilesenleri kisilir.
import subprocess,numpy as np,os,json
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,stft,istft,fftconvolve
from scipy.ndimage import minimum_filter1d,uniform_filter1d,median_filter
from olc import lufs,K
from zaman import *
C=os.path.join(K,'..','klipler');SR=44100;N=int(END*SR);T=np.arange(N)/SR;SOZ=-13.0;B=.4062
sr,x=wavfile.read(os.path.join(K,'referans_ses.wav'));x=x/32768
bp=lambda y,f,t,o=2:sosfiltfilt(butter(o,f,t,fs=SR,output='sos'),y,axis=0)
R=lambda a,b:x[int(a*SR):int(b*SR)].copy()
db=lambda d:10**(np.asarray(d)/20)
def yer(y,t):
    o=np.zeros((N,2));y=y if y.ndim==2 else np.stack([y]*2,1);i=int(t*SR);n=max(0,min(len(y),N-i))
    if n:o[i:i+n]=y[:n]
    return o
def fade(y,a,b):
    w=np.ones(len(y));a,b=int(a*SR),int(b*SR);w[:a]=.5-.5*np.cos(np.linspace(0,np.pi,a));w[-b:]*=.5+.5*np.cos(np.linspace(0,np.pi,b));return y*(w if y.ndim==1 else w[:,None])
def L_(y):y=y if y.ndim==2 else np.stack([y]*2,1);return lufs(y,SR,0,len(y)/SR)
def sinir(y,c):      # temiz ileri bakisli sinirlayici (dalga sekli bozmaz)
    p=abs(y) if y.ndim==1 else abs(y).max(1);n=int(.005*SR);g=np.minimum(1,c/np.maximum(p,1e-9));g=minimum_filter1d(g,2*n+1);g=uniform_filter1d(g,n);r=int(.06*SR);g=np.minimum(g,uniform_filter1d(g,r))
    return y*(g if y.ndim==1 else g[:,None])
def soz(f,a,b):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',os.path.join(C,f+'.mp4'),'-vn','-ac','1','-ar',str(SR),'-af','highpass=f=85,equalizer=f=280:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2','-f','f32le','-'],capture_output=True,check=True).stdout
    y=np.frombuffer(r,'f4').astype(float)
    e=np.sqrt(uniform_filter1d(y**2,int(.4*SR))+1e-10);ref=np.sqrt((y[abs(y)>.02]**2).mean());g=np.clip((ref/np.maximum(e,ref*.35))**.5,.7,1.5)
    return fade(y*uniform_filter1d(g,int(.2*SR)),.012,.09)
def oda(y,sure,ton):    # yumusak kuyruk
    rng=np.random.default_rng(5);n=int(sure*SR);ir=rng.standard_normal((n,2))*np.exp(-np.arange(n)/SR*6.9/sure)[:,None];ir=bp(ir,ton,'low');ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(y[:,c],ir[:,c]) for c in(0,1)],1)
FI='fired_2131628571294683136';ZE='zerg_2132225380752740352'
# ad,dosya,bas,son,zaman,seviye, echo:(son kelime sn, gecikme, geri besleme, seviye, tekrar)
VO=[('bad game','vod_badgame',53.02,54.50,.30,0,(.30,.30,.40,.22,2)),
('new era','mocap_2132327415787499520',30.70,34.08,1.98,0,(.36,.34,.42,.32,2)),
('past / new',ZE,5.40,7.72,XQ,0,(.28,B*.75,.38,.28,2)),
('work on it, go',ZE,30.36,33.28,18.67+DD,.9,(.30,B,.30,.13,2)),
('yapped..delivered',FI,116.86,121.16,21.78+DD,.9,(.40,B,.35,.14,2)),
('what we do',ZE,40.48,41.655,29.60+DD,-1,(.36,.42,.45,.34,3))]
v=np.zeros((N,2));eko=np.zeros((N,2));L=[]
def yanki(z,t,gec,geri,sev,tek):
    global eko
    z=bp(z,[250,3800],'band')
    for k in range(1,tek+1):
        p=.66 if k%2 else .34;eko+=yer(np.stack([z*(1-p),z*p],1)*1.4*sev*geri**(k-1),t+k*gec);z=bp(z,max(1200,3800*.75**k),'low')
for n,f,a,b,t,dl,(son,*ek) in VO:
    y=soz(f,a,b);y=y*db(SOZ+dl-L_(y));y=sinir(y,.82);y=y*db(SOZ+dl-L_(y));y=sinir(y,.88);v+=yer(y,t)
    e=np.where(abs(y)>.05)[0][-1];k=fade(y[max(0,e-int(son*SR)):min(len(y),e+int(.05*SR))],.05,.05);yanki(k,t+max(0,e-int(son*SR))/SR,*ek);L.append((n,t+.03,t+e/SR))
# Griffith: orijinal stereo kayit, yalniz kazanc
g1=R(0,11.93);kz=SOZ-L_(g1[int(.1*SR):int(11.4*SR)])-.3;g1=fade(g1*db(kz),.25,.30)
g2=R(11.93,14.62);g2=fade(g2*db(SOZ-1-L_(g2)),.01,.004)
for n,a,b,o in(('G: one man',.1,2.0,P),('G: course of life',2.1,4.3,P),('G: ruling the world',4.35,6.6,P),('G: part of this world',6.9,9.6,P),('G: privileged class',9.65,11.4,P),('G: absolute power',12.0,14.5,GR-11.93)):L.append((n,o+a,o+b))
# patlama: tam stereo; konusma maskesi
d=R(14.62,29.04)
f,t_,Zl=stft(d[:,0],SR,nperseg=4096,noverlap=3072);_,_,Zr=stft(d[:,1],SR,nperseg=4096,noverlap=3072);M=(Zl+Zr)/2;Sd=(Zl-Zr)/2
taban=median_filter(abs(M),size=(1,61));ort=np.clip(1-abs(Sd)/(abs(M)+1e-9),0,1);fazla=np.clip(1-1.0*taban/(abs(M)+1e-9),0,1)
bant=np.clip((f-170)/80,0,1)*np.clip((5200-f)/1200,0,1);mk=1-.95*uniform_filter1d(ort*fazla,3,axis=0)*bant[:,None]
ac_=np.clip(np.minimum((t_-4.02)/.16,(12.42-t_)/.12),0,1)[None];mk=1-(1-mk)*ac_   # maske yalniz xQc konusurken; disinda kayit ham
Mm=M*mk;_,l=istft(Mm+Sd,SR,nperseg=4096,noverlap=3072);_,r=istft(Mm-Sd,SR,nperseg=4096,noverlap=3072);dr=np.stack([l,r],1)[:len(d)]
gz=np.arange(len(dr))/SR;gz=uniform_filter1d((((gz>.85)&(gz<4.0))|(gz>12.45)).astype(float),int(.25*SR))[:,None]   # Griffith konusurken orta kanal one, bas biraz geri
od=bp(dr.mean(1),[350,4500],'band')[:,None];dr=dr+gz*(1.25*od-.4*bp(dr,120,'low')-.35*(dr-dr.mean(1)[:,None]))
kd=-11.3-L_(dr);dr=fade(dr*db(kd),.002,.02)
_,gd=wavfile.read(os.path.join(K,'god.wav'));gd=fade(bp(gd[int(1.21*SR):int(1.60*SR)]/32768,[150,6000],'band'),.02,.10);gd*=db(-13-L_(gd))
v+=yer(gd*.5,D+(13.4+1.21-14.62));yanki(gd,D-.01,B,.48,.24,3);L.append(('G: GOD',D,D+.33))
# acilis zemini: ayni pad'in yan kanali, yumusatilmis
s=R(1,11.4);s=(s[:,0]-s[:,1])/2;s=bp(np.stack([s,np.roll(s,int(.017*SR))*.5+s*.5],1),2200,'low');ac=s[:int((P+.5)*SR)];ac=fade(ac*db(-25-L_(ac)),1.0,.7)
kuy=oda(g1[-int(.9*SR):],3.4,2200)*.30;son=oda(fade(dr[-int(.45*SR):],.05,.02),2.2,1800)*.22
sakin=yer(ac,0)+yer(g1,P)+yer(kuy,P+11.93-.9)+yer(g2,GR)
vur=yer(dr,D)
# tek parca yumusak kisma: iki xQc sozu boyunca sabit, arada inip cikmaz
a0,a1=18.67+DD,L[4][2];e=np.clip(np.minimum((T-(a0-.22))/.22,((27.05+DD)-T)/.5),0,1);e=(.5-.5*np.cos(np.pi*e))[:,None]
lo=bp(vur,150,'low',3);hi=vur-lo
muz=lo*db(-6*e)+hi*db(-15.5*e)+yer(son,29.04+DD-.45)
def boom(t,g,f0=60,d=1.2):
    u=np.maximum(T-t,0);return (np.clip(u/.004,0,1)*g*np.sin(2*np.pi*(38*u+(f0-38)*.12*(1-np.exp(-u/.12))))*np.exp(-u/d*3))[:,None]
muz=muz+boom(29.04+DD,.22)
aktif=np.zeros(N)
for n,a,b in L:
    if n!='G: GOD':aktif[int(a*SR):int(b*SR)]=1
eko*=(1-.6*uniform_filter1d(aktif,int(.12*SR)))[:,None]
json.dump(L,open(os.path.join(K,'sozler.json'),'w'))
w=lambda n,y:wavfile.write(os.path.join(K,n),SR,(np.clip(y,-1,1)*32767).astype('i2'))
gr=yer(g1,P)+yer(g2,GR)
w('soz_stem.wav',v+gr);w('muzik_stem.wav',muz+yer(ac,0)+yer(kuy,P+11.93-.9))
top=v+sakin+muz+eko;print('sinirlayici oncesi tepe %.2f'%abs(top).max())
w('mix.wav',sinir(top,.84));w('muziksiz.wav',sinir(v+gr+eko,.84))
