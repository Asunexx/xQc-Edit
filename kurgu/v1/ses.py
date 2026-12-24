# Gecici muzik (referanstan, konusmasi temizlenmis) + xQc sozleri -> mix.wav, muziksiz.wav
import subprocess,numpy as np,os
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt
K=os.path.dirname(os.path.abspath(__file__));C=os.path.join(K,'..','klipler');SR=44100;DUR=31.4
sr,x=wavfile.read(os.path.join(K,'referans_ses.wav'));x=x/32768
bp=lambda y,f,t:sosfiltfilt(butter(4,f,t,fs=SR,output='sos'),y)
N=int(DUR*SR);x=x[:N];x=np.pad(x,((0,N-len(x)),(0,0)))
mid=x.mean(1);side=(x[:,0]-x[:,1])/2;T=np.arange(N)/SR
def haas(m,ms):
    d=int(ms*SR/1000);return np.stack([m,np.concatenate([np.zeros(d),m[:-d]])],1)
D0,D1=14.62,29.04
seg=lambda a,b,f=.01:np.clip(np.minimum((T-a)/f,(b-T)/f),0,1)
pad=(np.stack([side]*2,1)*.8+haas(side,11)*.3)*(seg(0,11.95,.05))[:,None]
drop=(np.stack([bp(mid,135,'low')]*2,1)*.95+haas(bp(side,135,'high'),9)*2.3)*seg(D0,D1,.004)[:,None]
tail=haas(side,11)*1.2*seg(D1,30.9,.02)[:,None]*np.clip((30.9-T)/1.8,0,1)[:,None]
music=pad+drop*.60+tail
# (dosya, bas, son, zaman, hedef RMS dB)
VO=[('mocap_2132327415787499520',30.70,34.02,.30,-15.5),('vod_badgame',53.02,54.42,3.95,-15.5),
('fired_2131628571294683136',116.86,121.12,5.75,-15),('zerg_2132225380752740352',5.40,7.64,12.30,-13.5),
('zerg_2132225380752740352',30.36,33.12,18.67,-9.5),('zerg_2132225380752740352',40.48,41.655,29.60,-14)]
vo=np.zeros(N);env=np.zeros(N)
for f,a,b,t,db in VO:
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',os.path.join(C,f+'.mp4'),'-vn','-ac','1','-ar',str(SR),'-af','highpass=f=95,afftdn=nf=-32,acompressor=threshold=-24dB:ratio=4:attack=4:release=90,equalizer=f=3200:t=q:w=1:g=3','-f','f32le','-'],capture_output=True,check=True).stdout
    y=np.frombuffer(r,'f4').astype(float);n=len(y);k=int(.03*SR);w=np.ones(n);w[:k]=np.linspace(0,1,k);w[-k:]=np.linspace(1,0,k)
    y=y*w;act=y[abs(y)>.02];y*=10**(db/20)/np.sqrt((act**2).mean());i=int(t*SR);vo[i:i+n]+=y[:N-i];env[i:i+n]=1
duck=sosfilt(butter(1,6,'low',fs=SR,output='sos'),env)
def fx():
    rng=np.random.default_rng(3);o=np.zeros(N)
    n=rng.standard_normal(N)
    r=np.clip((T-10.3)/1.6,0,1)**2.5*(T<11.95);o+=bp(n,[500,5000],'band')*r*.10      # yukselen hava
    def boom(t,g,f0=70,d=.9):
        u=np.maximum(T-t,0);return (T>=t)*g*np.sin(2*np.pi*(38*u+(f0-38)*.12*(1-np.exp(-u/.12))))*np.exp(-u/d*3)
    o+=boom(D0,.35)+boom(11.95,.30,60,1.2)+boom(D1,.5,60,1.6)
    return o
f=np.stack([fx()]*2,1);v=np.stack([vo]*2,1)
def fin(y):
    y=np.tanh(y*1.05)/np.tanh(1.05);return (y/max(1,abs(y).max()/.89)*32767).astype('i2')
wavfile.write(os.path.join(K,'mix.wav'),SR,fin(music*(1-.55*duck[:,None])+v+f))
wavfile.write(os.path.join(K,'muziksiz.wav'),SR,fin(v+f))
wavfile.write(os.path.join(K,'muzik_temiz.wav'),SR,fin(music))
