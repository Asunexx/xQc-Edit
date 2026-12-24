import subprocess,numpy as np
from scipy.signal import fftconvolve
M='mocap_2132327415787499520.mp4'
def au(f,s,d):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(d),'-i',f,'-vn','-ac','1','-ar','8000','-af','highpass=f=200','-f','f32le','-'],capture_output=True).stdout,'f4')
a=au(M,5,18);b=au('hd_takla.mp4',0,45);c=fftconvolve(b,a[::-1],'valid');i=int(np.argmax(c));print('takla: hd = klip +',round(i/8000-5,3),'guven',round(float(c[i]/np.sqrt((a**2).sum()*(b[i:i+len(a)]**2).sum())),3))
def vi(f,s,d,cr):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(d),'-i',f,'-an','-vf',f'crop={cr},scale=64:36,fps=30,format=gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,36*64).astype('f4')
for s,d in((45.6,1.2),(50.4,1.0),(24,1.2)):
    A=vi(M,s,d,'iw*0.5:ih*0.6:iw*0.35:ih*0.25');B=vi('hd_oyun.mp4' if s>40 else 'hd_takla.mp4',0,45,'iw*0.5:ih*0.6:iw*0.35:ih*0.25')
    e=[np.abs(B[j:j+len(A)]-A).mean() for j in range(len(B)-len(A))];j=int(np.argmin(e));print(s,'-> hd',round(j/30,2),'fark',round(float(e[j]),1),'ort',round(float(np.mean(e)),1))
