# Kurgu: her plan ayri islenir (paralel), sonra birlestirilir.  python goruntu.py [cikti] [ses]
import subprocess,os,sys,numpy as np,cv2
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
K=os.path.dirname(os.path.abspath(__file__));C=os.path.join(K,'..','klipler');W,H,FPS=1080,1920,60
FI='fired_2131628571294683136';HA='halluc_2132353885998317577';ZE='zerg_2132225380752740352';MO='mocap_2132327415787499520';OB='vod_orient_b'
TK,OY,KI,SO,BO='hd_takla','hd_oyun','hd_kilic','hd_sovalye','hd_boss'
SIZE={FI:(1080,1920),HA:(1100,864),ZE:(1080,1920),MO:(1280,720),OB:(1920,1080),**{k:(1920,1080) for k in(TK,OY,KI,SO,BO)}}
b=lambda k:14.66+.4062*k
# t0,t1,kaynak,kaynak zamani,hiz,[(u,cx,cy,h)...],stil,efektler
A=dict
from zaman import *
Q=lambda k:b(k)+DD
S=[
(0,1.85,FI,36.2,.5,[(0,500,392,780),(1,500,392,750)],'koyu',A(fadein=1)),
(1.85,P,FI,37.3,.5,[(0,490,410,740),(1,480,400,660)],'koyu',A(baslik=1)),
(P,P+3.25,FI,28.45,.5,[(0,640,415,810),(1,650,425,700)],'koyu',A(whip=1)),
(P+3.25,P+6.7,BO,26.5,.85,[(0,1040,575,800),(1,1090,560,700)],'oyun',A(whip=1)),
(P+6.7,P+9.45,FI,54.5,.8,[(0,640,415,800),(1,650,430,680)],'koyu',A(whip=1)),
(P+9.45,P+11.9,BO,36.5,.5,[(0,956,505,1000),(1,956,500,960)],'oyun',A(match=1)),
(P+11.9,XQ-.04,None,0,1,None,'',A()),
(XQ-.04,GR-.04,ZE,5.36,1,[(0,570,435,715),(.75,600,440,590),(1,600,440,580)],'beyaz',A(flash=1)),
(GR-.04,D,FI,123.55,.6,[(0,570,470,640),(1,600,490,500)],'koyu',A(whip=1,kelime=[(GR+1.12,GR+1.79,'ABSOLUTE'),(GR+1.79,GR+2.19,'POWER'),(GR+2.19,D,'OF A')])),
(D,Q(2),HA,4.6,1,[(0,660,432,864),(.55,690,432,850),(1,810,432,820)],'kirmizi',A(big='GOD',shake=26,inv=5)),
(Q(2),Q(3),BO,29.10,1,[(0,1235,566,822),(1,1240,566,800)],'oyun',A(shake=14)),
(Q(3),Q(4),FI,124.4,1.3,[(0,560,410,800),(1,560,410,760)],'kirmizi',A(inv=3)),
(Q(4),Q(6),HA,9.3,1,[(0,700,432,864),(1,700,410,760)],'koyu',A(shake=12)),
(Q(6),Q(7),KI,14.3,1,[(0,1060,500,1000),(1,1060,485,965)],'beyaz',A()),
(Q(7),Q(8),SO,2.0,1,[(0,950,530,800),(1,950,510,720)],'oyun',A(match=1)),
(Q(8),Q(10),FI,139.4,1,[(0,670,410,800),(1,680,420,710)],'kirmizi',A(shake=16,inv=3)),
(Q(10),Q(12),ZE,30.41,1,[(0,560,430,715),(1,580,430,650)],'beyaz',A(shake=8)),
(Q(12),Q(13),OB,29.6,.8,[(0,950,610,780),(1,950,600,710)],'oyun',A(whip=1)),
(Q(13),Q(14),OB,58.0,1.2,[(0,790,650,760),(1,790,650,690)],'oyun',A()),
(Q(14),Q(16),ZE,32.04,1,[(0,670,430,710),(1,700,435,640)],'beyaz',A(shake=6)),
(Q(16),Q(20),TK,28.27,1,[(0,875,540,1074),(.45,1110,540,1074),(.75,1320,540,1074),(1,1395,540,1074)],'beyaz',A(big='GO',bigdur=.4,shake=22,inv=4)),
(Q(20),Q(24),OY,23.21,.62,[(0,945,540,672),(1,930,541,660)],'oyun',A(match=1,shake=12)),
(Q(24),Q(26),TK,32.32,1.2,[(0,1515,540,1074),(1,1410,540,1074)],'beyaz',A(whip=1)),
(Q(26),Q(28),OY,27.78,1,[(0,945,540,672),(1,945,541,660)],'oyun',A(match=1,shake=10)),
(Q(28),Q(30),KI,58.0,1,[(0,1020,540,1070),(1,1000,520,960)],'beyaz',A(shake=18,inv=3)),
(Q(30),Q(31),SO,34.62,1,[(0,935,525,740),(1,930,525,700)],'oyun',A(match=1)),
(Q(31),Q(32),HA,12.6,1.2,[(0,700,432,864),(1,700,432,790)],'koyu',A()),
(Q(32),Q(33),BO,19.25,1,[(0,955,568,818),(1,955,566,796)],'oyun',A(shake=14)),
(Q(33),Q(34),ZE,17.6,1.2,[(0,560,420,715),(1,575,425,670)],'beyaz',A(shake=12)),
(Q(34),29.04+DD,HA,16.4,.6,[(0,690,432,820),(1,690,410,580)],'kirmizi',A(inv=3)),
(29.04+DD,END,None,0,1,None,'',A()),
]
SUB=[(.3,1.72,"Chat, I don't want to\nrelease a bad game, man."),(1.98,3.1,'Chat, what if...'),(3.1,5.3,'what if this is like\nthe beginning of a new era?'),
(P+.15,P+2.05,'There must be one man'),(P+2.1,P+4.3,'whose preordained\ncourse of life'),(P+4.35,P+6.65,'is the key to\nruling the world.'),
(P+6.95,P+9.6,"That man could be part\nof this world's"),(P+9.62,P+11.45,'true privileged class.'),(GR+.02,D-.02,'That man could have the\nabsolute power of a\u2014'),
(XQ,XQ+1.2,'These people are\nliving in the past.'),(XQ+1.22,GR-.1,'I am making something new.'),
(15.5+DD,17.0+DD,'There is one thing'),(17.1+DD,18.62+DD,'I can do for them.'),(27.1+DD,29.0+DD,'A dream they clung to.'),(18.67+DD,Q(14),'Work on this project'),(Q(14),Q(16),'and zerg it!'),
(21.88+DD,22.48+DD,'I yapped,'),(22.48+DD,23.25+DD,'I trolled,'),(23.25+DD,24.0+DD,'I yelled,'),(24.0+DD,24.75+DD,'I insulted,'),(24.75+DD,26.1+DD,'and he delivered\nthe product.'),(29.6+DD,31.1+DD,"That's what we do, buddy.")]
def text(s,font,size,stretch=1,sp=10):
    f=ImageFont.truetype('C:/Windows/Fonts/'+font,size);d=ImageDraw.Draw(Image.new('L',(8,8)))
    x0,y0,x1,y1=d.multiline_textbbox((0,0),s,font=f,align='center',spacing=sp)
    im=Image.new('L',(int(x1-x0)+20,int(y1-y0)+20));ImageDraw.Draw(im).multiline_text((10-x0,10-y0),s,font=f,fill=255,align='center',spacing=sp)
    if stretch!=1: im=im.resize((im.width,int(im.height*stretch)),Image.LANCZOS)
    return np.asarray(im,'f4')/255
def put(a,cx,cy):
    m=np.zeros((H,W),'f4');h,w=a.shape;y,x=int(cy-h/2),int(cx-w/2)
    sy,sx=max(0,-y),max(0,-x);y,x=max(0,y),max(0,x);p=a[sy:sy+H-y,sx:sx+W-x];m[y:y+p.shape[0],x:x+p.shape[1]]=p;return m
WW,WH=702,1248   # renk islemi kaynak cozunurlugune yakin boyutta yapilir, sonra buyutulur
def seviye(fr,cx,cy,h):
    y0,y1=int(max(0,cy-h/2)),int(cy+h/2);x0,x1=int(max(0,cx-h*.28)),int(cx+h*.28)
    l=fr[::max(1,len(fr)//8),y0:y1:4,x0:x1:4].astype('f4')@np.array([.114,.587,.299],'f4')/255
    return [float(v) for v in np.percentile(l,[3,99.4])]      # plan basina tek deger: titreme yok
def grade(f,st,lo,hi):
    f=f.astype('f4')/255;kv=min({'koyu':.84,'kirmizi':.95,'beyaz':.92,'oyun':.95}[st]/max(hi-lo,.05),4.2)
    f=np.clip((f-lo)*kv,0,1.15);l=(f@np.array([.114,.587,.299],'f4'))[...,None]
    if st=='koyu': o=(l+(f-l)*.5)**1.18*np.array([1.08,1.0,.94],'f4')
    elif st=='kirmizi': o=l**1.35*np.array([.10,.08,1.0],'f4')+l**3*np.array([.75,.8,.05],'f4')
    elif st=='beyaz': o=(l+(f-l)*.75)**1.45
    else: o=(l+(f-l)*1.22)
    o=np.clip(o,0,1.1);
    if st=='oyun': o=o**1.12
    s=cv2.resize(np.clip(o-(.85 if st in('beyaz','oyun') else .62),0,1),(WW//6,WH//6),interpolation=cv2.INTER_AREA)
    return o+cv2.resize(cv2.GaussianBlur(s,(0,0),7),(WW,WH))*.38
def shot(i):
    t0,t1,src,ss,sp,kf,st,fx=S[i];f0,f1=round(t0*FPS),round(t1*FPS);n=f1-f0;out=os.path.join(K,'parca','%02d.mp4'%i)
    cv2.setNumThreads(1);rng=np.random.default_rng(i)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq','19','-b:v','0','-maxrate','45M','-bufsize','60M','-g','60','-bf','0','-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    if src:
        sw,sh=SIZE[src];r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(n/FPS*sp+.3),'-i',os.path.join(C,src+'.mp4'),'-an','-vf',f'hqdn3d=1.5:1.5:5:5,setpts=PTS/{sp},fps={FPS},scale={sw}:{sh}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
        fr=np.frombuffer(r,'u1').reshape(-1,sh,sw,3)
        if len(fr)<n: print('UYARI kisa plan',i,len(fr),n)
        lo,hi=seviye(fr,*kf[0][1:])
    subs=[(a,z,put(text(s,'georgiai.ttf',62),W/2,1535)) for a,z,s in SUB if a<t1 and z>t0]
    subs=[(a,z,m,cv2.GaussianBlur(m,(0,0),7)) for a,z,m in subs]
    title=put(text('ZERO KNOWLEDGE.\nZERO LINES OF CODE.','BOD_CB.TTF',74,1.5,14),W/2,330) if 'baslik' in fx else None
    big=text(fx['big'],'BOD_CB.TTF',620 if len(fx['big'])==3 else 760,1.75) if 'big' in fx else None
    kel=[]
    for a,z,s in fx.get('kelime',[]):
        m=text(s,'BOD_CB.TTF',400,2.0);k=min(980/m.shape[1],620/m.shape[0]);kel.append((a,z,cv2.resize(m,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)))
    yy,xx=np.mgrid[0:WH,0:WW];vg=(1-.38*np.clip((yy/WH-.5)**2*2.2+(xx/WW-.5)**2*1.8,0,1))[...,None].astype('f4')
    gren=[np.clip(128+rng.standard_normal((H,W))*3.2,0,255).astype('u1') for _ in range(6)];gren=[cv2.merge([g]*3) for g in gren]
    E=lambda v:float(np.exp(v));sz=0;dx=dy=0
    for j in range(n):
        t=(f0+j)/FPS;e=j/FPS;drop=D-.01<=t<29.04+DD
        if src:
            u=j/max(1,n-1);us=[k[0] for k in kf];cx,cy,h=[float(np.interp(u,us,[k[q] for k in kf])) for q in(1,2,3)]
            if drop: h/=(1+.045*E(-((t-D-.04)%.4062)/.07))*(1+.12*E(-e/.06))
            if 'shake' in fx and j%2==0: a=fx['shake']*E(-e/.16);dx,dy=rng.uniform(-a,a,2)
            z=(H if drop else 1350)/h;cx=min(max(cx,W/z/2),sw-W/z/2);cy=min(max(cy,h/2),sh-h/2);zs=z*WW/W
            im=cv2.warpAffine(fr[min(j,len(fr)-1)],np.float32([[zs,0,WW/2-cx*zs+dx*.6],[0,zs,WH/2-cy*zs+dy*.6]]),(WW,WH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
            g=grade(im,st,lo,hi)
            if fx.get('whip') and j<7: g=cv2.blur(g,(2*[80,60,42,28,18,10,5][j]+1,1))
            if j<fx.get('inv',0): g=1-np.clip(g,0,1)
            if fx.get('flash'): g=g+.7*E(-e/.07)
            if fx.get('match'): g=g+.5*E(-e/.05)
            g=g*vg
            if fx.get('fadein'): g=g*min(1,e/.7)
            g=cv2.resize((np.clip(g,0,1)*255).astype('u1'),(W,H),interpolation=cv2.INTER_LANCZOS4)
            g=cv2.addWeighted(g,1.45,cv2.GaussianBlur(g,(0,0),1.8),-.45,0)
            if drop:
                q=int(round(7*E(-((t-D-.04)%.4062)/.03)))
                if q>1: g[...,2]=np.roll(g[...,2],q,1);g[...,0]=np.roll(g[...,0],-q,1)
        else: g=np.zeros((H,W,3),'u1')
        if src: g=cv2.addWeighted(g,1,gren[j%6],1,-128)
        if not drop: g[:285]=0;g[H-285:]=0
        def ust(g,m,al=1.):      # beyaz yaziyi u8 uzerine bindir
            ys=np.where(m.max(1)>0)[0];
            if len(ys)==0: return g
            a,b_=ys[0],ys[-1]+1;k=m[a:b_,:,None]*al;g[a:b_]=(g[a:b_]*(1-k)+250*k).astype('u1');return g
        def ters(g,m):
            ys=np.where(m.max(1)>0)[0];a,b_=ys[0],ys[-1]+1;k=m[a:b_,:,None];r=g[a:b_].astype('f4');g[a:b_]=(r*(1-k)+(255-r*.85)*k).astype('u1');return g
        if big is not None and e<fx.get('bigdur',.72):
            s=1+.35*E(-e/.05)+.12*e;g=ters(g,put(cv2.resize(big,None,fx=s,fy=s),W/2,H/2))
        for a,z,m in kel:
            if a<=t<z:
                s=1+.12*E(-(t-a)/.05);mm=put(cv2.resize(m,None,fx=s,fy=s),W/2,H/2-60);k=cv2.GaussianBlur(cv2.resize(mm,(W//4,H//4)),(0,0),9);k=cv2.resize(k,(W,H))[...,None];g=(g*(1-.75*k)).astype('u1');g=ust(g,mm)
        if title is not None: g=ust(g,title,float(np.clip((e-.1)/.5,0,1)*np.clip((3.55-e)/.3,0,1)))
        for a,z,m,gl in subs:
            if a<=t<z:
                al=float(min(1,(t-a)/.1+.2,(z-t)/.06+.2));ys=np.where(gl.max(1)>.004)[0];p,q=ys[0],ys[-1]+1
                g[p:q]=(g[p:q]*(1-.85*al*gl[p:q,:,None])).astype('u1');g=ust(g,m,al)
        enc.stdin.write(g.tobytes())
    enc.stdin.close();enc.wait();return i,n
if __name__=='__main__':
    os.makedirs(os.path.join(K,'parca'),exist_ok=True)
    if sys.argv[1]=='plan':
        l=[int(v) for v in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(S))
        with Pool(5) as p: print('kare',sum(v[1] for v in p.imap_unordered(shot,sorted(l,key=lambda i:S[i][0]-S[i][1]))))
    else:
        open(os.path.join(K,'parca','l.txt'),'w').write(''.join("file '%02d.mp4'\n"%i for i in range(len(S))))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',os.path.join(K,'parca','l.txt'),'-i',os.path.join(K,sys.argv[2]),'-c:v','copy','-ar','48000','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',sys.argv[1]],check=True)
