import sys
src=open('/home/claude/t32/r32.py').read(); exec(src[:src.index('# escena:')]); exec(src[src.index('def wav(k):'):src.index('def main(')])
B_=block; FX={}
def sc(v,f,rec,r0,r1,cam,txt=None,**k): return dict(v=v,f=f,rec=rec,r=(r0,r1),cam=cam,txt=txt,**k)
Z=(1,1349,590)
VV={
'A':[
 sc('a1',0,'r08b',.1,1,[(1.62,1260,815),(1.62,1340,815)],B_([('código happ',124),('enero 2027',124),('(tutorial)',88,'check')],1040),hook=1),
 sc('a2',0,'r08b',1,3.5,[(1.62,1340,815),(1.5,2100,790)],B_([('llena la cesta',118,'n_bag')],960),hand=(985,2205,.6),tap=1),
 sc('a3',0,'r08b',7.42,8.97,[(1.25,1120,480),(1.25,1060,480)],code(1190),slide=1,mark=('o',190,917,200,100,.35),an='wipe'),
 sc('a4',0,'r08b',9.5,9.55,[(1.22,1300,660),(1.34,1330,740)],B_([('-7,32 €',200)],1290),mark=('r',590,1387,1110,96,.3)),
 sc('a5',0,'r08b',13,13.9,[(1,1220,590),(1.06,1200,590)],B_([('14% dto',140,'n_gift'),('tope: 14 €',118)],1210)),
 sc('a6',0,'r08b',13.5,13.9,[(1.06,1200,590),(1.25,1180,500)],B_([('solo 1er pedido',112),('no todo entra',112),('POLE14',88,'n_pin')],1290))],
'B':[
 sc('b1',0,'r13b',.1,1.4,[(1,1349,590),(1.05,1300,590)],B_([('cupón happ',128),('primer pedido',128),('(tutorial)',88,'check')],1100),hook=1,stay=1),
 sc('b2',0,'r13b',1.5,5.0,[(1.05,1300,590),(1.16,1150,530)]),
 sc('b3',0,'r13b',6.25,6.8,[(1,1349,590),(1.04,1365,590)],slide=1),
 sc('b4',0,'r13b',.2,.8,[(1.1,1400,620),(1.4,1390,760)],slide=1)],
'C':[
 sc('c1',0,'s15b',6.5,6.8,[(1,1349,590),(1.1,1290,560)],B_([('la letra pequeña',110),('del cupón happ',118),('(léela)',88,'n_eyes')],1210),hook=1),
 sc('c2',0,'s15b',6.8,7,[(1.62,1090,392)]*2,B_([('14% dto',150)],1330),spot=(60,965,700,1062)),
 sc('c3',0,'s15b',7,7.1,[(2.1,1150,300)]*2,B_([('máximo 14 €',124)],1330),spot=(60,1062,700,1162),txt2=(.42,B_([('¿gastas 300 €?',112),('máximo 14 €',124)],1390))),
 sc('c4',0,'s15b',7.1,7.2,[(1.55,1200,395)]*2,B_([('lo rebajado',124),('no entra',124)],1390),spot=(60,1205,745,1298)),
 sc('c5',0,'s15b',7.2,7.3,[(1,1349,590),(1.05,1330,590)],B_([('solo tu',118),('1er pedido',150)],1200)),
 sc('c6',0,'s15b',1.5,5.3,[(1.06,1300,560),(1.14,1250,530)],code(1130),slide=1,an='wipe')],
'D':[
 sc('d1',0,'r19b',.1,1,[(1.62,1340,815),(1.62,1270,815)],B_([('happ coupon code',112),('how to use it',124),('(tutorial)',88,'check')],1040),hook=1),
 sc('d2',0,'r19b',.6,1.5,[(1.62,1270,815),(1.5,2100,790)],B_([('STEP 1',210),('go to checkout',108)],930),hand=(985,2205,.6),an='wave'),
 sc('d3',0,'r19b',4.55,7.35,[(1.16,1120,530),(1.16,1080,530)],B_([('STEP 2',210),('type POLE14',116)],1120),slide=1,an='wave'),
 sc('d4',0,'r19b',7.35,7.42,[(1.16,1080,620),(1.35,1060,760)],B_([('STEP 3',210),('tap apply',116)],1180),hand=(975,920,.12),an='wave'),
 sc('d4',.58,'r19b',9.5,9.9,[(1,1240,590),(1.05,1220,590)],B_([('check it is on',116,'check')],1160),mark=('r',590,1106,1130,350,.1),an='wave'),
 sc('d5',0,'r19b',9.9,10.5,[(1.05,1220,590),(1.1,1200,565)],B_([('14% off',150,'n_gift'),('1st order only',112),('max €14',112)],1230),an='wave')],
'E':[
 sc('e1',0,'r09b',3.42,3.46,Z and [(1,1440,590)]*2,B_([('code promo happ',116)],960),split=1,hook=1),
 sc('e2',0,'r09b',3.42,3.46,[(1,1440,590)]*2,B_([('code promo happ',116)],960),split=1,keep=1,boxes=(.02,.5)),
 sc('e3',0,'r09b',4.3,6.6,[(1.2,1110,505),(1.2,1060,505)],code(1160),slide=1,mark=('o',190,927,200,100,.4),an='wipe'),
 sc('e4',0,'r09b',10.35,11.7,[(1,1220,590),(1.1,1180,565)],B_([('-14 %',190,'n_gift'),('1re commande',116),('maximum 14 €',112)],1300),slide=1)],
'F':[
 sc('f1',0,'s06b',2.45,2.5,[(1,1160,590),(1.05,1220,590)],B_([('livraison happ',124),('combien de temps ?',104),('(réponse)',88,'check')],960),hook=1),
 sc('f2',0,'s06b',2.45,2.5,[(1.68,1720,388)]*2,B_([("c'est écrit ici",118)],1180),spot=(50,1575,660,1645),pan=.8),
 sc('f3',0,'s06b',2.45,2.5,[(1.68,1720,388)]*2,B_([('20-29',260),('jours',150)],1250),spot=(50,1575,660,1645)),
 sc('f4',0,'s06b',2.45,2.5,[(1.1,1500,560),(1,1430,590)],B_([('un cadeau ?',124,'n_gift'),('commande en avance',104)],1330)),
 sc('f5',0,'s06b',3.7,6.95,[(1.16,1100,530),(1.16,1060,530)],code(1150),slide=1,an='wipe'),
 sc('f5',.5,'s06b',9.6,10.2,[(1,1220,590),(1.06,1190,580)],B_([('-14 %',190,'n_gift'),('1re commande',116),('maximum 14 €',112)],1310))]}
FPS=60
class Rec:
    def __init__(s,n):
        c=cv2.VideoCapture(R+f'recs/{n}.mp4'); s.f=c.get(5); s.F=[]; s.n=n
        while 1:
            ok,f=c.read()
            if not ok: break
            s.F.append(cv2.imencode('.jpg',f,[1,94])[1])
        s.last=(-1,None)
    def get(s,r):
        k=min(len(s.F)-1,max(0,int(r*s.f)))
        if s.last[0]!=k: s.last=(k,mask(s.n,r,cv2.imdecode(s.F[k],1)))
        return s.last[1]
def mask(n,r,im):
    pil=lambda:Image.fromarray(im[...,::-1].copy())
    if n in('r08b','r19b') and r<(5.2 if n=='r08b' else 2):
        im[150:290,4:970]=255
        for y,t in((534,'EU41' if n=='r08b' else 'EU43'),(954,'EU41' if n=='r08b' else 'EU42')):
            x1=1085; im[y-32:y+33,470:x1]=255; I=pil(); d=ImageDraw.Draw(I); d.rounded_rectangle((474,y-30,640,y+29),12,fill=(246,246,246)); d.text((500,y),t,font=F(36,450),fill=(140,140,140),anchor='lm'); im=np.array(I)[...,::-1].copy()
        for y0,y1 in((345,660),(800,1115)): im[y0:y1,148:452]=cv2.GaussianBlur(im[y0:y1,148:452],(0,0),28)
        return im
    lit=im[300,4].mean()>200
    if n in('r13b','s15b'):
        if lit:
            k=1; im[312:634,:]=np.uint8([243]*3); im[312:620,32:1148]=255; I=pil(); d=ImageDraw.Draw(I); d.text((66,360),'*** ***',font=F(48,650),fill=(30,30,30)); d.text((66,428),'*** *******',font=F(36,400),fill=(150,)*3); im=np.array(I)[...,::-1].copy()
        else:
            im[318:500]=im[300,4]; I=pil(); d=ImageDraw.Draw(I); d.rounded_rectangle((0,500,1179,640),40,fill='white'); d.rectangle((0,560,1179,625),fill='white'); d.text((590,578),'Cupón',font=F(47,700),fill=(25,)*3,anchor='mm'); im=np.array(I)[...,::-1].copy()
    if im[300,4].mean()>200:
        a={'r13b':1530,'s15b':1530,'s06b':1690,'r09b':1812 if r<3.5 else 1665,'r08b':1665,'r19b':1690}[n]; b=a; ref=im[a,600].astype(int)
        while b<a+225 and abs(im[b,600].astype(int)-ref).max()<4: b+=1
        if b>a+20: im[a:b,40:540]=cv2.GaussianBlur(im[a:b,40:540],(0,0),17)
    return im
def view(im,c,H=1920):
    z,cy,cx=c; s=1080/1180*z; h=H/2/s; w=540/s; cy=min(max(cy,h),2556-h); cx=min(max(cx,w),1180-w); ox,oy=540-cx*s,H/2-cy*s
    return cv2.warpAffine(im,np.float32([[s,0,ox],[0,s,oy]]),(1080,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),(s,ox,oy)
def drawmark(im,m,u,d,tf):
    ty,x,y,w,h,t0=m; sc_,ox,oy=tf; p=ez((u-t0*d)/.4)
    if p<=0: return
    X,Y=x*sc_+ox,y*sc_+oy; a,b=w*sc_,h*sc_; l=Image.new('L',(2160,int(4*b+120))); dr=ImageDraw.Draw(l); yc=l.height/2
    if ty=='o':
        for q in range(int(420*p)):
            th=np.radians(-62-368*q/419); px,py,rr=2*(X+a*np.cos(th)),yc+2*b*np.sin(th),2*(8+3*abs(np.sin(th/2+.9))); dr.ellipse((px-rr,py-rr,px+rr,py+rr),fill=255)
    else:
        dr.rounded_rectangle((max(16,2*(X-a/2)),yc-b,min(2144,2*(X+a/2)),yc+b),24,outline=255,width=19); q=np.array(l); q[:,int(2160*p):]=0; l=Image.fromarray(q)
    l=l.resize((1080,l.height//2),Image.LANCZOS); red=Image.new('RGBA',l.size,(238,0,0,0)); red.putalpha(l); y0=int(Y-l.height/2)
    if y0<0: red=red.crop((0,-y0,1080,red.height)); y0=0
    im.alpha_composite(red,(0,y0))
def main(v,out,still):
    global wav
    if v=='E':
        A=sf.read('e_hugo.wav')[0].astype(np.float32); C=[0,3.42/1.05,7.8/1.05,9.92/1.05,len(A)/48000]; C=[round(c*30)/30 for c in C]
        wav=lambda k:A[int(C[int(k[1])-1]*48000):int(C[int(k[1])]*48000)]
    S=VV[v]; G_=0 if v=='E' else .12; ids=list(dict.fromkeys(s['v'] for s in S)); W={k:wav(k) for k in ids}; D={k:round((len(W[k])/48000+G_)*30)/30 for k in ids}; D[ids[-1]]+=.3; T0={}; t=0
    for k in ids: T0[k]=t; t+=D[k]
    TOT=t; au=np.zeros(int(TOT*48000)+10,np.float32)
    for k in ids: a=int(T0[k]*48000); au[a:a+len(W[k])]+=W[k][:len(au)-a]
    sf.write(f'{v}.wav',au,48000)
    for i,s in enumerate(S): s['t']=T0[s['v']]+s['f']*D[s['v']]
    for i,s in enumerate(S): s['d']=(S[i+1]['t'] if i+1<len(S) else TOT)-s['t']
    rec={n:Rec(n) for n in {s['rec'] for s in S}}; mano=as_('mano')
    def base(i,u):
        s=S[i]; d=s['d']; im=rec[s['rec']].get(s['r'][0]+(s['r'][1]-s['r'][0])*min(1,u/max(.1,d-.15)))
        if s.get('split'):
            zz=1+.05*ez((s['t']+u)/6.6); a,ta=view(rec['r09b'].get(3.44),(zz,1500,590),960); b,tb=view(rec['r09b'].get(8.9+.2*min(1,u/d)),(zz,1250,590),960); o=np.vstack([a,b]); o[954:966]=255; return o,(ta,(tb[0],tb[1],tb[2]+960))
        c0,c1=s['cam'][0],s['cam'][-1]; e=ez(u/d); c=[a+(b-a)*e for a,b in zip(c0,c1)]
        if i and not s.get('slide') and not S[i-1].get('split') and S[i-1]['rec']==s['rec']:
            p=S[i-1]['cam'][-1]; k=ez(u/s.get('pan',.55)); c=[a+(b-a)*k for a,b in zip(p,c)]
        c[0]*=1+.012*u/d if c0==c1 else 1
        o,tf=view(im,c); return o,tf
    def frame(t):
        i=max(k for k in range(len(S)) if S[k]['t']<=t+1e-6); s=S[i]; u=t-s['t']; d=s['d']; im,tf=base(i,u)
        if s.get('slide') and u<.3 and i:
            e=1-(1-u/.3)**3; q,_=base(i-1,S[i-1]['d']); X=int(1080*(1-e)); o=(np.roll(q,-int(300*e),1)*(1-.12*e)).astype(np.uint8); o[:,X:]=im[:,:1080-X]; im=o
        if s.get('spot'):
            x0,y0,x1,y1=s['spot']; k,ox,oy=tf; l=Image.new('L',(1080,1920),0); ImageDraw.Draw(l).rounded_rectangle((x0*k+ox,y0*k+oy,x1*k+ox,y1*k+oy),26,fill=255); l=cv2.GaussianBlur(np.array(l),(0,0),5)[...,None]/255; p=ez((u-.25)/.35) if not(i and S[i-1].get('spot')) else 1; g=1-.52*p*(1-l); im=(im*g).astype(np.uint8)
        im=Image.fromarray(im[...,::-1].copy()).convert('RGBA')
        if s.get('mark'): drawmark(im,s['mark'],u,d,tf)
        if s.get('split'):
            for txt,y in(('sans code',570),('avec code',1625)): im.alpha_composite(LAB[txt],(0,y))
            if s.get('boxes'):
                for (b0,tt,y) in((s['boxes'][0],tf[0],1527),(s['boxes'][1],tf[1],1377)): drawmark(im,('r',590,y,1120,92,b0),u,d,tt)
        L=s['txt']; uu=u
        if s.get('txt2') and u>s['txt2'][0]*d: L=s['txt2'][1]; uu=9
        if v=='B': L=S[0]['txt']; uu=t
        if L is not None:
            if s.get('keep'): im.alpha_composite(L)
            elif i==0 or v=='B':
                b=L.getbbox(); n=118 if v!='E' else 0; hl=b[3]-n; im.alpha_composite(L.crop((0,0,1080,hl)),(0,0))
                if n: q=L0(); q.alpha_composite(L.crop((0,hl,1080,1920)),(0,hl)); im.alpha_composite(wipe(q,(uu+.15)/.9))
            else:
                an=s.get('an','fade')
                if an=='wave': L=wave(L,(uu+.03)/.5)
                elif an=='wipe': L=wipe(L,(uu+.03)/.45)
                elif uu<.14: a=np.array(L); a[...,3]=(a[...,3]*(uu+.03)/.17).astype(np.uint8); L=Image.fromarray(a)
                im.alpha_composite(L)
        if s.get('hand'):
            hx,hy,t0=s['hand']
            if u>t0*d: q=u-t0*d; h=mano; im.alpha_composite(h,(int(hx*tf[0]+tf[1]-30),min(1919,max(0,int(hy*tf[0]+tf[2]-8+11*np.sin(2*np.pi*q/.55))))))
        return np.array(im.convert('RGB'))
    global LAB; LAB={}
    for t_ in('sans code','avec code'):
        x=tx(t_,84); o=Image.new('RGBA',(1080,x.height)); o.alpha_composite(x,((1080-x.width)//2,0)); LAB[t_]=o
    if still:
        ts=[0]+[s['t']+s['d']*f for s in S for f in(.4,.93)]; L=[]
        for t in ts: x=cv2.resize(frame(t),(216,384),interpolation=3).copy(); cv2.putText(x,f'{t:.1f}',(4,378),0,.5,(255,0,0),2); L.append(x)
        while len(L)%14: L.append(L[0]*0)
        cv2.imwrite(out,cv2.hconcat(L)[...,::-1]); print(v,round(TOT,2)); return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',f'{v}.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ac','2','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for k in range(int(TOT*30)): p.stdin.write(frame(k/30).tobytes())
    p.stdin.close(); print(v,round(TOT,2),p.wait())
main(sys.argv[1],sys.argv[2],len(sys.argv)>3)
