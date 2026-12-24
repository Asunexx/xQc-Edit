# Kurgu: her plan ayri islenir (paralel), sonra birlestirilir.  python goruntu.py [cikti] [ses]
import subprocess,os,sys,numpy as np,cv2
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
K=os.path.dirname(os.path.abspath(__file__));C=os.path.join(K,'..','klipler');W,H,FPS=1080,1920,30
FI='fired_2131628571294683136';HA='halluc_2132353885998317577';ZE='zerg_2132225380752740352';MO='mocap_2132327415787499520';OB='vod_orient_b'
SIZE={FI:(1080,1920),HA:(1100,864),ZE:(1080,1920),MO:(1280,720),OB:(1920,1080)}
b=lambda k:14.66+.4062*k
# t0,t1,kaynak,kaynak zamani,hiz,[(u,cx,cy,h)...],stil,efektler
A=dict
S=[
(0,3.75,FI,36.2,.8,[(0,470,395,760),(1,470,390,690)],'koyu',A(fadein=1)),
(3.75,5.62,FI,28.2,.7,[(0,660,420,700),(1,665,440,620)],'koyu',A()),
(5.62,9.95,FI,116.73,1,[(0,640,400,760),(1,660,420,640)],'koyu',A()),
(9.95,11.95,HA,14.35,.45,[(0,740,430,800),(1,770,390,600)],'koyu',A(whip=1)),
(11.95,12.36,None,0,1,None,'',A()),
(12.36,14.62,ZE,5.46,1,[(0,560,435,715),(1,590,440,520)],'beyaz',A(flash=1)),
(14.62,b(2),HA,4.6,1,[(0,660,432,860),(1,680,432,780)],'kirmizi',A(big='NEW',shake=34,inv=3)),
(b(2),b(3),ZE,31.2,1.2,[(0,560,420,710),(1,560,420,660)],'beyaz',A(shake=14)),
(b(3),b(4),FI,124.4,1.3,[(0,560,395,780),(1,560,395,720)],'kirmizi',A(inv=2)),
(b(4),b(6),HA,9.3,1,[(0,700,432,860),(1,700,400,700)],'koyu',A(shake=16)),
(b(6),b(7),ZE,17.6,1.2,[(0,560,420,710),(1,580,440,620)],'beyaz',A(inv=1)),
(b(7),b(8),OB,23.6,1.5,[(0,1000,620,760),(1,1000,620,660)],'oyun',A(whip=1)),
(b(8),b(10),FI,139.4,1,[(0,670,410,770),(1,680,440,640)],'kirmizi',A(shake=20,inv=2)),
(b(10),b(12),ZE,30.41,1,[(0,560,430,700),(1,580,440,600)],'beyaz',A(shake=10)),
(b(12),b(13),OB,28.6,1.5,[(0,1000,620,760),(1,1000,620,650)],'oyun',A(whip=1)),
(b(13),b(14),OB,55.0,1.5,[(0,1080,600,700),(1,1100,600,560)],'oyun',A(inv=1)),
(b(14),b(16),ZE,32.04,1,[(0,560,430,690),(1,580,450,520)],'beyaz',A(shake=8)),
(b(16),b(20),MO,22.65,1,[(0,583,360,716),(.45,740,360,716),(.75,880,360,716),(1,930,360,700)],'beyaz',A(big='GO',bigdur=.4,shake=30,inv=3)),
(b(20),b(24),MO,45.98,.62,[(0,630,365,440),(1,620,380,410)],'oyun',A(match=1,shake=16)),
(b(24),b(26),MO,26.7,1.2,[(0,1010,360,716),(1,940,360,700)],'beyaz',A(whip=1)),
(b(26),b(28),MO,50.55,1,[(0,630,365,440),(1,630,380,410)],'oyun',A(match=1,shake=14)),
(b(28),b(30),FI,128.0,1,[(0,340,395,780),(1,330,390,680)],'kirmizi',A(shake=24,inv=3)),
(b(30),b(31),HA,12.6,1.2,[(0,700,432,860),(1,700,432,740)],'koyu',A(inv=1)),
(b(31),b(32),OB,32.6,1.2,[(0,1000,640,740),(1,1000,640,640)],'oyun',A(whip=1)),
(b(32),b(33),MO,46.05,1.2,[(0,620,375,420),(1,620,385,390)],'oyun',A(inv=1)),
(b(33),b(34),ZE,38.3,1.2,[(0,600,430,640),(1,600,430,560)],'beyaz',A(shake=18)),
(b(34),29.04,HA,16.4,.6,[(0,690,420,780),(1,690,400,480)],'kirmizi',A(inv=2)),
(29.04,31.4,None,0,1,None,'',A()),
]
SUB=[(.35,3.5,'Ya bu, yeni bir çağın\nbaşlangıcıysa?'),(3.95,5.4,'Kötü bir oyun çıkarmak\nistemiyorum.'),
(5.75,8.0,'Konuştum, trolledim,\nbağırdım, hakaret ettim...'),(8.0,10.0,'ve o, işi teslim etti.'),
(12.4,13.52,'Bu insanlar geçmişte yaşıyor.'),(13.56,14.62,'Ben yeni bir şey yapıyorum.'),
(18.67,b(14),'Bu projeye çalış.'),(b(14),b(16),'Tüm gücünle yüklen.'),(29.6,31.1,'Biz bunu yaparız, dostum.')]
def text(s,font,size,stretch=1,sp=10):
    f=ImageFont.truetype('C:/Windows/Fonts/'+font,size);d=ImageDraw.Draw(Image.new('L',(8,8)))
    x0,y0,x1,y1=d.multiline_textbbox((0,0),s,font=f,align='center',spacing=sp)
    im=Image.new('L',(int(x1-x0)+20,int(y1-y0)+20));ImageDraw.Draw(im).multiline_text((10-x0,10-y0),s,font=f,fill=255,align='center',spacing=sp)
    if stretch!=1: im=im.resize((im.width,int(im.height*stretch)),Image.LANCZOS)
    return np.asarray(im,'f4')/255
def put(a,cx,cy):
    m=np.zeros((H,W),'f4');h,w=a.shape;y,x=int(cy-h/2),int(cx-w/2)
    sy,sx=max(0,-y),max(0,-x);y,x=max(0,y),max(0,x);p=a[sy:sy+H-y,sx:sx+W-x];m[y:y+p.shape[0],x:x+p.shape[1]]=p;return m
def grade(f,st):
    f=f.astype('f4')/255;l=f@np.array([.114,.587,.299],'f4')
    lo,hi=np.percentile(l[::8,::8],[4,99.3]);tgt={'koyu':.92,'kirmizi':1.0,'beyaz':.90,'oyun':1.05}[st]
    k=min(tgt/max(hi-lo,.05),4.4);f=np.clip((f-lo)*k,0,1.4);l=np.clip((l-lo)*k,0,1.4)[...,None]
    c=lambda v,p:np.clip(v,0,1)**p
    if st=='koyu': o=l+(f-l)*.45;o=c(o,1.35)*np.array([1.10,1.0,.93],'f4')
    elif st=='kirmizi': o=c(l,1.5)*np.array([.10,.08,1.0],'f4')*1.05+c(l,3.2)*np.array([.8,.85,.1],'f4')
    elif st=='beyaz': o=l+(f-l)*.6;o=c(o,1.7);o=o*np.array([.97,.97,1.0],'f4')
    else: o=l+(f-l)*1.35;o=c(o,1.25)*np.array([1.08,1.0,.96],'f4')
    s=cv2.resize(np.clip(o-(.8 if st=='beyaz' else .55),0,1),(W//8,H//8),interpolation=cv2.INTER_AREA)
    return o+cv2.resize(cv2.GaussianBlur(s,(0,0),9),(W,H))*.85
def shot(i):
    t0,t1,src,ss,sp,kf,st,fx=S[i];f0,f1=round(t0*FPS),round(t1*FPS);n=f1-f0;out=os.path.join(K,'parca','%02d.mp4'%i)
    cv2.setNumThreads(1);rng=np.random.default_rng(i)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-threads','2',out],stdin=subprocess.PIPE)
    if src:
        sw,sh=SIZE[src];r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(n/FPS*sp+.3),'-i',os.path.join(C,src+'.mp4'),'-an','-vf',f'setpts=PTS/{sp},fps={FPS},scale={sw}:{sh}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
        fr=np.frombuffer(r,'u1').reshape(-1,sh,sw,3)
        if len(fr)<n: print('UYARI kisa plan',i,len(fr),n)
    subs=[(a,z,put(text(s,'georgiai.ttf',62),W/2,1535)) for a,z,s in SUB if a<t1 and z>t0]
    subs=[(a,z,m,cv2.GaussianBlur(m,(0,0),7)) for a,z,m in subs]
    title=put(text('ZERO KNOWLEDGE.\nZERO LINES OF CODE.','BOD_CB.TTF',74,1.5,14),W/2,330) if i==0 else None
    big=text(fx['big'],'BOD_CB.TTF',620 if len(fx['big'])==3 else 760,1.75) if 'big' in fx else None
    vg=1-.45*np.clip(((np.mgrid[0:H,0:W][0]/H-.5)**2*2.2+(np.mgrid[0:H,0:W][1]/W-.5)**2*1.8),0,1)[...,None].astype('f4')
    vg=vg.astype('f4')
    for j in range(n):
        cv2.setRNGSeed(i*1000+j)
        t=(f0+j)/FPS;e=j/FPS
        if src:
            u=j/max(1,n-1);us=[k[0] for k in kf];cx,cy,h=[np.interp(u,us,[k[q] for k in kf]) for q in(1,2,3)]
            drop=t>=14.6
            if drop:
                ph=((t-14.66)%.4062);h/=1+.07*np.exp(-ph/.07)
                h/=1+.16*np.exp(-e/.06)
            dx=dy=0
            if 'shake' in fx:
                a=fx['shake']*np.exp(-e/.16);dx,dy=rng.uniform(-a,a,2)
            z=(H if drop else 1350)/h;cx=np.clip(cx,W/z/2,sw-W/z/2);cy=np.clip(cy,h/2,sh-h/2);z=float(z)
            src_=fr[min(j,len(fr)-1)];X0=max(0,int(cx-W/z/2-45));Y0=max(0,int(cy-H/z/2-45));src_=src_[Y0:int(cy+H/z/2+45),X0:int(cx+W/z/2+45)]
            im=cv2.warpAffine(cv2.bilateralFilter(src_,5,18,3),np.float32([[z,0,W/2-(cx-X0)*z+dx],[0,z,H/2-(cy-Y0)*z+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
            im=cv2.addWeighted(im,1.6,cv2.GaussianBlur(im,(0,0),2.6),-.6,0)
            g=grade(im,st)
            if fx.get('whip') and j<4:
                g=cv2.blur(g,([240,130,60,20][j]*2+1,1))
            if drop:
                q=int(round(12*np.exp(-((t-14.66)%.4062)/.05)))
                if q: g[...,2]=np.roll(g[...,2],q,1);g[...,0]=np.roll(g[...,0],-q,1)
            if j<fx.get('inv',0): g=1-np.clip(g,0,1)
            if fx.get('flash'): g=g+.9*np.exp(-e/.07)
            if fx.get('match'): g=g+.7*np.exp(-e/.05)
            g=g.astype('f4')*vg
            if fx.get('fadein'): g=g*min(1,e/.9)
        else: g=np.zeros((H,W,3),'f4')
        if not(14.6<=t<29.04):   # sinema bandi: patlamada tam ekrana acilir
            bar=285
            if 14.3<t<14.6: bar=285
            g[:bar]=0;g[H-bar:]=0
        if big is not None and e<fx.get('bigdur',.72):
            s=1+.35*np.exp(-e/.05)+.12*e;m=put(cv2.resize(big,None,fx=s,fy=s),W/2+rng.uniform(-6,6),H/2)[...,None]
            g=np.clip(g,0,1);g=g*(1-m)+(1-g*.85)*m
        if title is not None:
            a=np.clip((e-.7)/.6,0,1)*np.clip((3.6-e)/.3,0,1);g=g+title[...,None]*float(a*.95)
        for a,z,m,sh_ in subs:
            if a<=t<z:
                al=float(min(1,(t-a)/.1+.2,(z-t)/.06+.2));g=g*(1-.85*sh_[...,None]*al);g=g*(1-m[...,None]*al)+m[...,None]*al*.97
        g=g+cv2.resize(cv2.randn(np.empty((H//2,W//2),'f4'),0,.013),(W,H),interpolation=cv2.INTER_NEAREST)[...,None]
        enc.stdin.write((np.clip(g,0,1)*255).astype('u1').tobytes())
    enc.stdin.close();enc.wait();return i,n
if __name__=='__main__':
    only=[int(v) for v in os.environ.get('PLAN','').split(',') if v]
    with Pool(5) as p: r=p.map(shot,only or range(len(S)),chunksize=1)
    print('kare',sum(v[1] for v in r))
    out=sys.argv[1];ses=sys.argv[2]
    open(os.path.join(K,'parca','l.txt'),'w').write(''.join("file '%02d.mp4'\n"%i for i in range(len(S))))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',os.path.join(K,'parca','l.txt'),'-i',ses,'-c:v','libx264','-preset','fast','-crf','19','-maxrate','20M','-bufsize','30M','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-2:LRA=11','-ar','48000','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',out],check=True)
