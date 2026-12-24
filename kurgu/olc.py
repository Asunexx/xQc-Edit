# Olcum: her sozun yuksekligi (LUFS, K agirlikli) ve altindaki muzikle farki. python olc.py
import numpy as np,json,os,sys
from scipy.io import wavfile
from scipy.signal import lfilter
K=os.path.dirname(os.path.abspath(__file__))
def kw(x,sr):
    if sr!=48000:
        from scipy.signal import resample_poly;x=resample_poly(x,160,147,axis=0)
    x=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x,axis=0)
    return lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],x,axis=0)
def lufs(x,sr,a,b):
    y=kw(x,sr)[int(a*48000):int(b*48000)];h,n=4800,19200;n=min(n,len(y))
    p=np.array([(y[i:i+n]**2).mean(0).sum() for i in range(0,len(y)-n+1,h)]);L=-.691+10*np.log10(p+1e-12)
    g=p[L>-70];g=g[-.691+10*np.log10(g+1e-12)>-.691+10*np.log10(g.mean())-10];return -.691+10*np.log10(g.mean()+1e-12)
def rd(f):
    sr,x=wavfile.read(os.path.join(K,f));return sr,x/32768
if __name__=='__main__':
    L=json.load(open(os.path.join(K,'sozler.json'),encoding='utf8'));sr,v=rd('soz_stem.wav');_,m=rd('muzik_stem.wav')
    for n,a,b in L:
        V,M=lufs(v,sr,a,b),lufs(m,sr,a,b);print(f'{a:6.2f}-{b:5.2f}  soz {V:6.1f}  muzik {M:6.1f}  fark {V-M:5.1f}  {n}')
