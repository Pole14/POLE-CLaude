import sys,cv2,numpy as np,subprocess,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/pole-claude/'; V=R+'fonts/tiktoksans_var.ttf'; A31=R+'engine/v31/'
def F(s,w=560): f=ImageFont.truetype(V,s); f.set_variation_by_axes([36,100,w,0]); return f
def bb(im): return im.getchannel('A').point(lambda a:255*(a>90)).getbbox()
def tx(t,s,w=560,b=.0655,tr=0):
    f=F(s,w); st=round(s*b); im=Image.new('RGBA',(int(f.getlength(t))+4*st+40,int(s*1.7)),(0,0,0,0)); d=ImageDraw.Draw(im); X=[2*st+f.getlength(t[:i])+tr*s*i for i in range(len(t))]
    for x,c in zip(X,t): d.text((x,s*.15),c,font=f,fill='black',stroke_width=st,stroke_fill='black')
    for x,c in zip(X,t): d.text((x,s*.15),c,font=f,fill='white')
    a,_,c,_=bb(im); return im.crop((a,0,c,im.height))
emo=lambda n,h:(lambda i:i.resize((round(i.width*h/i.height),h),Image.LANCZOS))(Image.open(R+f'engine/emo/{n}.png').convert('RGBA'))
L0=lambda:Image.new('RGBA',(1080,1920),(0,0,0,0))
def row(t,s,em=None):
    pre=t.startswith('('); body=t[:-1] if pre and em else t
    while F(s).getlength(t)+(s*1.1 if em else 0)>930: s-=2
    i=tx(body,s); P=[(i,0)]; 
    if em: P.append((emo(em,round(s*.98)),round(s*.15+.03*s)))
    if pre and em: P.append((tx(')',s),0))
    W=sum(p.width for p,_ in P); o=Image.new('RGBA',(W+4,int(s*1.7)),(0,0,0,0)); x=0
    for p,y in P: o.alpha_composite(p,(x,y)); x+=p.width
    return o,s
def block(L,cy):
    o=L0(); I=[row(*l) for l in L]; h=sum(s*1.12 for _,s in I); y=cy-h/2
    for i,s in I: o.alpha_composite(i,((1080-i.width)//2,max(0,int(y-s*.15)))); y+=s*1.12
    return o
as_=lambda n:Image.open(A31+n+'.png').convert('RGBA')
def code(cy):
    C=L0(); g=tx('POLE14',200,600,.075,-.03).crop((0,0,9999,9999)); g=g.crop(bb(g)); t,d=as_('ticket'),as_('dedo'); z=1000/(t.width+g.width+d.width-6); f=lambda i:i.resize((round(i.width*z),round(i.height*z)),Image.LANCZOS); g,t,d=f(g),f(t),f(d); x=40
    C.alpha_composite(t,(x,int(cy-t.height/2))); C.alpha_composite(d,(x+t.width+g.width-6,int(cy-d.height/2))); C.alpha_composite(g,(x+t.width-3,int(cy-g.height/2))); return C
def wipe(L,p,soft=110):
    if p>=1: return L
    b=L.getbbox(); e=b[0]-soft+(b[2]-b[0]+soft)*max(0,p); m=np.clip((e+soft-np.arange(1080))/soft,0,1); a=np.array(L); a[...,3]=(a[...,3]*m).astype(np.uint8); return Image.fromarray(a)
XX,YY=np.meshgrid(np.arange(1080,dtype=np.float32),np.arange(1920,dtype=np.float32))
def wave(L,u):
    if u>=1: return L
    b=L.getbbox(); cy=(b[1]+b[3])/2; a=np.array(L).astype(np.float32); a[...,:3]*=a[...,3:]/255; e=1-(1-max(0,u))**3; sy=.35+.65*e; w=(1-e)*46
    o=cv2.remap(a,XX-w*np.sin((YY-cy)/42),(YY-w*.55*np.sin(XX/120)-cy)/sy+cy,cv2.INTER_LINEAR); k=int(60*(1-e))|1
    if k>1: o=cv2.blur(o,(k,max(1,k//6)|1))
    al=o[...,3:]; o[...,:3]=np.where(al>1,o[...,:3]/np.maximum(al,1)*255,0); o[...,3]*=min(1,max(0,u)*4); return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
# escena: voz,src0,src1,cam(z,cy,cx),texto,kw{anim,dim,mark:(tipo,x,y,w,h en px fuente),hand:(x,y),lista}
C1=(1.0,1349,590)
V_={
'A':('r20b',[
 ('a1',.1,1.2,(1,1349,590),block([('cupón happ',128),('¿vale siempre?',116),('(respuesta)',88,'check')],1010),{}),
 ('a2',1.2,1.3,(1.12,1290,590),block([('NO',230),('solo tu 1er pedido',108)],1040),{'anim':'wave','dim':.42}),
 ('a3',1.35,5.9,(1.06,1250,590),code(930),{'mark':('o',190,690,205,112,.45),'hand':(885,690,.72)}),
 ('a4',7.75,8.2,(1.0,1349,590),block([('14% dto',136,'n_gift'),('máximo 14 €',112)],1060),{'anim':'wave','mark':('r',590,1130,1130,390,.1)}),
 ('a5',9.35,9.7,(1.05,1300,590),block([('no lo gastes en un',98),('pedido pequeño',122),('POLE14',88,'n_pin')],1110),{})]),
'B':('s15b',[
 ('b1',6.5,6.9,(1,1349,590),block([('1er pedido happ',118),('solo hay uno',122),('(mira esto)',88,'n_eyes')],1130),{}),
 ('b3',6.9,7.0,(1.0,1349,590),[(0,block([('pedido de 50 €',100),('-7 €',190)],1100)),(.52,block([('pedido de 100 €',100),('-14 €',190)],1100))],{'anim':'wave','dim':.45}),
 ('b4',7.0,7.2,(1.03,1340,590),block([('¿2 pedidos?',122),('júntalos en 1',122,'n_box')],1130),{'anim':'wave'}),
 ('b5',1.0,5.3,(1.06,1370,590),code(1000),{'slide':1,'mark':('o',190,792,205,112,.5)}),
 ('_1.6',6.5,7.2,(1,1349,590),block([('14% dto',136,'n_gift'),('máximo 14 €',112),('solo 1er pedido',96)],1200),{'anim':'wave','mark':('r',590,1134,1130,392,.1)})]),
'C':('s03b',[
 ('c1',.1,1.5,(1,1349,590),block([('cupón happ',128),('¿no se aplica?',118),('(3 motivos)',88,'n_eyes')],1010),{}),
 ('c2',2.3,3.6,(1.04,1300,590),block([('1. tu 1er pedido',104,'check')],1060),{'anim':'wipe'}),
 ('c3',3.6,5.9,(1.07,1270,590),block([('1. tu 1er pedido',104,'check'),('2. sin otro dto',104,'check')],1115),{'keep':1,'mark':('o',190,690,205,112,.1)}),
 ('c4',6.2,7.2,(1.04,1300,590),block([('1. tu 1er pedido',104,'check'),('2. sin otro dto',104,'check'),('3. solicitar',104,'check')],1170),{'keep':1,'hand':(885,690,.1)}),
 ('c5',8.75,9.7,(1,1349,590),block([('14% dto',136,'n_gift'),('POLE14',122)],1070),{'anim':'wave','mark':('r',590,1137,1130,390,.55)})]),
'D':('r12b',[
 ('d1',.1,.75,(1,1349,590),block([('happ coupon code',112),('how much off?',122),('(tutorial)',88,'check')],1010),{}),
 ('d2',.75,.8,(1.0,1349,590),block([('14% off',150,'n_gift'),('up to €14',122)],1040),{'anim':'wave','dim':.45}),
 ('d3',4.7,8.4,(1.06,1370,590),code(1000),{'mark':('o',190,792,205,112,.4),'hand':(950,800,.78)}),
 ('d4',11.55,11.9,(1,1349,590),block([('1st order only',126),('selected items',104)],1060),{'anim':'wave','mark':('r',590,1106,1130,350,.1)}),
 ('d5',8.42,8.5,(1.0,1349,590),block([('check the total',118),('before you pay',118),('POLE14',88,'n_pin')],1130),{'mark':('r',590,1257,1130,95,.15)})]),
'E':('r09b',[
 ('e1',3.40,3.46,(1.0,1240,590),block([('code promo happ',116),('regarde le total',116),('(tutoriel)',88,'check')],985),{'mark':('r',590,1527,1130,95,.5)}),
 ('e2',4.3,6.86,(1.05,1010,590),code(1120),{'mark':('o',190,927,205,112,.35),'hand':(885,927,.8)}),
 ('e3',8.72,9.25,(1.1,1240,590),block([('-7,32 €',200)],1330),{'anim':'wave','mark':('r',590,1377,1130,95,.1)}),
 ('e4',10.3,11.0,(1,1220,590),block([('-14 %',170,'n_gift'),('1re commande',116)],1210),{'anim':'wave'}),
 ('e5',11.0,11.7,(1.05,1190,590),block([('maximum 14 €',118),('garde-le',122,'n_pin')],1210),{})]),
'F':('s06b',[
 ('f1',2.5,2.9,(1,1049,590),block([('code promo happ',116),('combien de fois ?',112),('(réponse)',88,'check')],1080),{}),
 ('f2',2.9,2.92,(1.1,1049,590),block([('1 SEULE',190),('1re commande',116)],1160),{'anim':'wave','dim':.42}),
 ('f3',3.7,6.95,(1.06,1010,590),code(1115),{'mark':('o',190,925,205,112,.4)}),
 ('f4',9.35,10.0,(1,1220,590),block([('-14 %',170,'n_gift'),("jusqu'à 14 €",116)],1210),{'anim':'wave','mark':('r',590,1132,1130,390,.1)}),
 ('f5',10.0,10.3,(1.05,1190,590),block([('garde-le pour une',100),('vraie commande',122),('POLE14',88,'n_pin')],1230),{})])}
def wav(k):
    if k[0]=='_': return np.zeros(int(float(k[1:])*48000),np.float32)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'v/{k}.wav','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=1.06,loudnorm=I=-15:TP=-1.5,aresample=48000','-ac','1',f'v/{k}_n.wav'],check=True)
    a=sf.read(f'v/{k}_n.wav')[0].astype(np.float32); n=480; a[:n]*=np.linspace(0,1,n); a[-n:]*=np.linspace(1,0,n); return a
def main(v,out,still):
    rec,SC=V_[v]; G=.13; W=[wav(s[0]) for s in SC]; D=[round((len(w)/48000+G)*30)/30 for w in W]; D[-1]+=.35; T=[sum(D[:i]) for i in range(len(D))]; TOT=sum(D); au=np.zeros(int(TOT*48000)+10,np.float32)
    for t,w in zip(T,W): au[int(t*48000):int(t*48000)+len(w)]+=w[:len(au)-int(t*48000)]
    sf.write(f'{v}.wav',au,48000)
    cap=cv2.VideoCapture(R+f'recs/{rec}.mp4'); fps=cap.get(5); FR=[]
    while 1:
        ok,f=cap.read()
        if not ok: break
        FR.append(cv2.imencode('.jpg',f,[1,95])[1])
    mano=as_('mano'); her=as_('rojo').crop((0,0,230,103)); her=her.crop(bb(her))
    def grab(r):
        im=cv2.imdecode(FR[min(len(FR)-1,max(0,int(r*fps)))],1); g=im[1405,4].astype(int)
        def card(y0,y1,yt):
            k=im[y1+25,4].astype(float).mean()/243; im[y0-6:y1,:]=np.uint8([243*k]*3); im[max(y0,y0+0):y1-14,32:1148]=np.uint8([255*k]*3); I=Image.fromarray(im[...,::-1].copy()); d=ImageDraw.Draw(I); d.text((66,yt),'*** ***',font=F(48,650),fill=tuple([int(30*k)]*3)); d.text((66,yt+68),'*** *******',font=F(36,400),fill=tuple([int(150*k)]*3)); return np.array(I)[...,::-1].copy()
        if rec in('r20b','s03b'):
            dim=im[300,4].mean()<200
            if not dim: im=card(318,545,360)
            else: im[318:478 if rec=='r20b' else 486]=im[300,4]
        if rec in('r12b','s15b'):
            if im[300,4].mean()>200: im=card(318,634,360)
            else:
                im[318:500]=im[300,4]; I=Image.fromarray(im[...,::-1].copy()); d=ImageDraw.Draw(I); d.rounded_rectangle((0,500,1179,640),40,fill='white'); d.rectangle((0,560,1179,625),fill='white'); d.text((590,578),'Coupon' if rec=='r12b' else 'Cupón',font=F(47,700),fill=(25,25,25),anchor='mm'); im=np.array(I)[...,::-1].copy()
        if rec in('r20b','s03b','r12b','s15b') and im[300,4].mean()>200:
            a=1530 if rec in('r12b','s15b') else 1440; b=a
            ref=im[a,600].astype(int)
            while b<a+250 and abs(im[b,600].astype(int)-ref).max()<4: b+=1
            if b>a+20: im[a:b,40:540]=cv2.GaussianBlur(im[a:b,40:540],(0,0),17)
        if rec in('r09b','s06b'):
            a=1690 if rec=='s06b' else 1812 if r<3.5 else 1665; b=a; ref=im[a,600].astype(int)
            while b<a+225 and abs(im[b,600].astype(int)-ref).max()<4: b+=1
            if b>a+20: im[a:b,40:540]=cv2.GaussianBlur(im[a:b,40:540],(0,0),17)
        if rec=='r08b':
            if r<5.3: im[199:302,4:760]=im[251,870]
            elif r<6.3: im[280:705]=im[765,4]; im=card(355,650,410) if r>5.95 else im
        if rec=='r19b' and r<1.8: im[176:268,4:975]=im[230,1010]
        return im
    def cart(im,t,d):
        KY=[(0,0),(.3,-230),(.75,20),(1.15,-170),(1.6,40),(2.0,-60),(2.4,0),(99,0)]; o=0
        for (a,b),(c,e) in zip(KY,KY[1:]):
            if a<=t<c: o=int(b+(e-b)*(.5-.5*np.cos(np.pi*(t-a)/(c-a)))); break
        y0,y1=(323,2010) if rec=='r08b' else (300,2015); s=im[y0:y1].copy(); n=np.full_like(s,240)
        if o<0: n[:o]=s[-o:]
        elif o>0: n[o:]=s[:-o]
        else: n=s
        im[y0:y1]=n; return im
    def cam(i,u,d):
        c=SC[i][3]; p=SC[i-1][3] if i else (c[0]*1.0,c[1],c[2]); e=ez(u/.45) if i else 1; z,cy,cx=[a+(b-a)*e for a,b in zip(p,c)]; z*=1+.018*min(1,u/max(d,.1)); return z,cy,cx
    def view(im,z,cy,cx):
        z=1+(z-1)*.35; s=1080/1180*z; h=960/s; w=540/s; cy=min(max(cy,h),2556-h); cx=min(max(cx,w),1180-w); M=np.float32([[s,0,540-cx*s],[0,s,960-cy*s]]); return cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),(s,540-cx*s,960-cy*s)
    def frame(t):
        i=max(k for k in range(len(T)) if T[k]<=t+1e-6); s=SC[i]; u=t-T[i]; d=D[i]; kw=s[5]; r=s[1]+(s[2]-s[1])*min(1,u/max(.1,d-.1)); im=grab(r)
        if kw.get('cart'): im=cart(im,u,d)
        im,(sc,ox,oy)=view(im,*cam(i,u,d))
        if kw.get('slide') and u<.3:
            e=1-(1-u/.3)**3; q=grab(SC[i-1][2]); q,_=view(q,*cam(i,0,d)); X=int(1080*(1-e)); o=(np.roll(q,-int(300*e),1)*(1-.12*e)).astype(np.uint8); o[:,X:]=im[:,:1080-X]; im=o
        dm=kw.get('dim'); pd=SC[i-1][5].get('dim') if i else None; k=1
        if dm: k=1-(1-dm)*ez(u/.25)
        elif pd: k=pd+(1-pd)*ez(u/.3)
        if k<1: im=(im*k).astype(np.uint8)
        im=Image.fromarray(im[...,::-1].copy()).convert('RGBA'); m=kw.get('mark')
        if m:
            ty,x,y,w,h,t0=m; p=ez((u-t0*d)/.4) if t0<1 else 0; X,Y=x*sc+ox,y*sc+oy; a,b=w*sc,h*sc
            if p>0:
                S=2; pad=20; x0,y0=X-(a if ty=='o' else a/2)-pad,Y-(b if ty=='o' else b/2)-pad; x1,y1=2*X-x0,2*Y-y0; l=Image.new('L',(int((x1-x0)*S),int((y1-y0)*S))); dr=ImageDraw.Draw(l)
                if ty=='o':
                    for q in range(int(420*p)):
                        th=np.radians(-62-368*q/419); px,py,rr=X+a*np.cos(th)-x0,Y+b*np.sin(th)-y0,9+3*abs(np.sin(th/2+.9)); dr.ellipse(((px-rr)*S,(py-rr)*S,(px+rr)*S,(py+rr)*S),fill=255)
                else:
                    dr.rounded_rectangle((pad*S,pad*S,l.width-pad*S,l.height-pad*S),24*S,outline=255,width=10*S); q=np.array(l); q[:,int(l.width*p):]=0; l=Image.fromarray(q)
                l=l.resize((int(x1-x0),int(y1-y0)),Image.LANCZOS); red=Image.new('RGBA',im.size,(0,0,0,0)); red.paste(Image.new('RGBA',l.size,(240,0,0,255)),(int(x0),int(y0)),l); im.alpha_composite(red)
        big=s[4]; tt=u
        if isinstance(big,list): j=max(q for q in range(len(big)) if big[q][0]*d<=u); tt=u-big[j][0]*d; big=big[j][1]
        an=kw.get('anim','wipe')
        if kw.get('keep'):
            pb=SC[i-1][4].getbbox(); L=big; b=L.getbbox(); n=len([1])  # solo entra la linea nueva
            hl=int((b[3]-b[1])*(1-1/ (2 if s[0]=='c3' else 3)))+b[1]; old=L.crop((0,0,1080,hl)); new=L0(); new.alpha_composite(L.crop((0,hl,1080,1920)),(0,hl)); im.alpha_composite(old,(0,0)); im.alpha_composite(wipe(new,tt/.4))
        elif i==0:
            b=big.getbbox(); hl=b[3]-118; im.alpha_composite(big.crop((0,0,1080,hl)),(0,0)); q=L0(); q.alpha_composite(big.crop((0,hl,1080,1920)),(0,hl)); im.alpha_composite(wipe(q,(tt+.15)/.9))
        else: im.alpha_composite(wave(big,(tt+.03)/.5) if an=='wave' else wipe(big,(tt+.03)/.45))
        if kw.get('hand'):
            hx,hy,t0=kw['hand']
            if u>t0*d:
                q=(u-t0*d); X,Y=hx*sc+ox,hy*sc+oy; g=min(1,.75+q*2); h=mano.resize((int(mano.width*g),int(mano.height*g)),Image.LANCZOS); im.alpha_composite(h,(int(X-30),int(Y-8+11*np.sin(2*np.pi*q/.55))))
        return np.array(im.convert('RGB'))
    if still:
        ts=[0]+[T[i]+D[i]*f for i in range(len(T)) for f in((.35,.92) if i else (.6,))]; ts+= [T[1]+.1,T[2]+.12]; L=[]
        for t in ts: x=cv2.resize(frame(t),(270,480),interpolation=3).copy(); cv2.putText(x,f'{t:.1f}',(4,474),0,.6,(255,0,0),2); L.append(x)
        while len(L)%14: L.append(L[0]*0)
        cv2.imwrite(out,cv2.hconcat(L)[...,::-1]); print(v,round(TOT,2),[round(x,1) for x in D]); return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',f'{v}.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','13','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ac','2','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for k in range(int(TOT*30)): p.stdin.write(frame(k/30).tobytes())
    p.stdin.close(); print(v,round(TOT,2),p.wait())
main(sys.argv[1],sys.argv[2],len(sys.argv)>3)
