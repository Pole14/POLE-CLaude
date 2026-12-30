import sys,cv2,numpy as np,subprocess,re
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/pole-claude/'; K=1080/1180; TOP=458; RED=(254,44,85)
F=lambda s,w=700:ImageFont.truetype(R+f'fonts/tiktoksans_static/tiktok-sans-latin-{w}-normal.ttf',s)
Y=lambda y:(y-TOP)*K
REC={'s03b':dict(f=687,b=(965,687),tot=1160,cp=1053,cyk=885,th=(1430,1670),card=(940,1316)),'r20b':dict(f=687,b=(965,687),tot=1160,cp=1053,cyk=885,th=(1430,1670),card=(940,1316)),
 'r13b':dict(f=787,b=(965,787),tot=1255,cyk=905,th=(1530,1770),card=(940,1320)),'s15b':dict(f=787,b=(965,787),tot=1255,cyk=905,th=(1530,1770),card=(940,1320)),
 'r09b':dict(f=927,b=(965,927),tot=1387,cp=1287,cyk=945,th=(1625,1908),card=(940,1330)),'s06b':dict(f=913,b=(965,913),tot=1387,cyk=935,th=(1630,1915),card=(940,1330))}
# escena: voz, r0, r1, lineas[(txt,size)], sub(txt,emo), marca
S={
'V1':('s03b','cupón happ diciembre 2026 · código descuento happ',[
 ('donde',.1,1.7,[('código happ',138),('¿dónde se pone?',112)],('tutorial','check'),None),
 ('escribo',2.9,5.9,[('POLE14',150)],None,'f'),('solicitar',6.1,7.25,[('solicitar',130)],None,'b'),
 ('es14',8.85,9.4,[('14 % menos',140),('máximo 14 €',92)],None,'card'),('primer',9.4,9.7,[('solo en tu',112),('primer pedido',124)],('productos seleccionados',None),None),
 ('guarda',9.7,9.72,[('guárdalo',140)],('POLE14','n_pin'),None)]),
'V2':('r20b','cuánto descuenta el código happ · cupón happ 2027',[
 ('cuanto',.1,.6,[('código happ',138),('¿cuánto',128),('descuenta?',128)],('comprobado','check'),None),
 ('es14',.6,.9,[('14 %',190),('tope 14 €',112)],None,'cp'),('c50',.9,1.1,[('pedido de 50 €',100),('-7 €',180)],None,None),('c100',1.1,1.3,[('pedido de 100 €',100),('-14 €',180)],None,None),
 ('aqui',2.4,5.3,[('POLE14',150)],None,'f'),('solic3',5.4,5.95,[('solicitar',130)],None,'b'),
 ('primer',8.9,9.1,[('14 % en tu',116),('primer pedido',124)],('productos seleccionados',None),'card'),('pasa',9.1,9.5,[('pásaselo a quien',98),('siempre pregunta',98)],('POLE14','n_gift'),None)]),
'V3':('r13b','código descuento hacoo 2027 · cupón hacoo activo',[
 ('cod27',.1,1.2,[('código descuento',112),('hacoo 2027',150)],('activo','check'),None),
 ('aqui',2.1,4.1,[('POLE14',150)],None,'f'),('solic2',4.3,4.95,[('solicitar',130)],None,'b'),
 ('es14',6.1,6.5,[('14 % menos',140),('máximo 14 €',92)],None,'card'),('primer',6.5,6.75,[('solo en tu',112),('primer pedido',124)],('productos seleccionados',None),None),
 ('guarda',6.75,6.77,[('guárdalo',140)],('POLE14','n_pin'),None)]),
'V4':('s15b','cupón happ no funciona · código happ paso a paso',[
 ('nofun',.0,.04,[('cupón happ',140),('¿no te',124),('funciona?',124)],('mira esto','n_eyes'),None),
 ('escribo',1.8,4.4,[('POLE14',150)],None,'f'),('falta',4.75,5.6,[('falta un paso',116),('solicitar',130)],None,'b'),
 ('primer',6.1,6.6,[('solo en tu',112),('primer pedido',124)],('productos seleccionados',None),'card'),('sinotros',6.6,7.2,[('productos sin',108),('otro descuento',108)],None,None),
 ('pasa',7.2,7.6,[('pásaselo a quien',98),('siempre pregunta',98)],('14 % · POLE14','n_gift'),None)]),
'V5':('r09b','code promo happ 2027 · coupon happ réduction',[
 ('f3',10.7,10.9,[('code promo happ',116),('les 3 règles',138)],('vérifié','check'),None),
 ('f1',10.9,11.1,[('1. -14 %',160),('maximum 14 €',96)],None,'card'),('f2',11.1,11.3,[('2. première',120),('commande',120)],('produits sélectionnés',None),None),('f33',11.3,11.5,[('3. avant',130),('de payer',130)],None,None),
 ('ftape',4.55,6.2,[('POLE14',150)],None,'f'),('fapp',6.3,6.78,[('appliquer',130)],None,'b'),
 ('f1b',8.75,9.45,[('-7,32 €',170),('= 14 % de 52,30 €',84)],None,'cp'),('fgarde',10.65,10.9,[('garde-le',140)],('1re commande','n_pin'),'card')]),
'V6':('s06b','code réduc hacoo 2027 · code promo hacoo réduction',[
 ('fcomb',2.4,2.85,[('code réduc hacoo',108),('combien',132),('en vrai ?',132)],('testé','check'),None),
 ('ftape',4.0,6.9,[('POLE14',150)],None,'f'),('fapp',7.0,7.85,[('appliquer',130)],None,'b'),
 ('f1b',9.45,9.9,[('-14 %',190),('maximum 14 €',96)],None,'card'),('f2b',9.9,10.2,[('seulement sur la',98),('1re commande',124)],('produits sélectionnés',None),None),
 ('fgarde',10.2,10.3,[('garde-le',140)],('POLE14','n_pin'),None)])}
def line(t,s,w=700,em=None,st=None,cl=0):
    while F(s,w).getlength(t)+(s*1.2 if em else 0)>900: s-=2
    f=F(s,w); st=st or max(4,round(s*.055)); W=int(f.getlength(t)); e=int(s*1.02) if em else 0
    im=Image.new('RGBA',(W+(e+int(s*.22) if em else 0)+40+(int(s*.45) if cl else 0),int(s*1.36)),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((20,int(s*.06)),t,font=f,fill='white',stroke_width=st,stroke_fill='black')
    if em: im.alpha_composite(Image.open(R+f'engine/emo/{em}.png').convert('RGBA').resize((e,e),Image.LANCZOS),(20+W+int(s*.2),int(s*.17)))
    if cl: d=ImageDraw.Draw(im); d.text((20+W+int(s*.26)+e,int(s*.06)),')',font=f,fill='white',stroke_width=st,stroke_fill='black')
    return im
def stack(L):
    I=[line(*l) for l in L]; g=-14; h=sum(i.height for i in I)+g*(len(I)-1); o=Image.new('RGBA',(1080,h),(0,0,0,0)); y=0
    for i in I: o.alpha_composite(i,((1080-i.width)//2,y)); y+=i.height+g
    return o
ez=lambda u:(lambda u:u*u*(3-2*u))(max(0,min(1,u)))
def main(v,out,still):
    rec,seo,SC=S[v]; B=REC[rec]; cap=cv2.VideoCapture(R+f'recs/{rec}.mp4'); fps=cap.get(5); FR={}
    cap2=[]; 
    while 1:
        ok,f=cap.read()
        if not ok: break
        cap2.append(cv2.imencode('.jpg',cv2.resize(f,(1080,round(f.shape[0]*K)),interpolation=cv2.INTER_AREA),[1,97])[1])
    dur=lambda k:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'v/{k}.wav']))
    G=.09; D=[max(dur(s[0])+G,1.02) for s in SC]; D[-1]+=.25; D=[round(d*30)/30 for d in D]; T=[sum(D[:i]) for i in range(len(D))]; tot=sum(D)
    seoim=line(seo,30,600,None,3); M=[]
    for s in SC: M.append((stack(s[3]),line((f'({s[4][0]}' if s[4][1]!='n_pin' and s[4][1]!='n_gift' and s[4][1] else s[4][0]),68,700,s[4][1],None,s[4][1] in('check','n_eyes')) if s[4] else None))
    def frame(t):
        i=max(k for k in range(len(T)) if T[k]<=t+1e-6); s=SC[i]; u=t-T[i]; r=s[1]+(s[2]-s[1])*min(1,u/max(.1,D[i]-.12)); f=cv2.imdecode(cap2[min(len(cap2)-1,int(r*fps))],1)
        a,b=[round(q*K) for q in B['th']]; row=(f[a:b,1036].min(1)>=248)  # tapa miniaturas solo donde hay tarjeta blanca
        n=len(row) if row.all() else int(np.argmin(row)); f[a:a+n,18:1044]=255
        f=f[round(TOP*K):round(TOP*K)+1920]; 
        if f.shape[0]<1920: f=cv2.copyMakeBorder(f,0,1920-f.shape[0],0,0,cv2.BORDER_REPLICATE)
        z=1+.022*(.5-.5*np.cos(2*np.pi*t/tot*2)); A=np.float32([[z,0,540*(1-z)],[0,z,700*(1-z)]]); f=cv2.warpAffine(f,A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        tr=lambda x,y:(int(z*x+540*(1-z)),int(z*y+700*(1-z))); im=Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)).convert('RGBA'); d=ImageDraw.Draw(im); m=s[5]
        if m:
            bx={'f':(18,Y(B['f']-62),1062,Y(B['f']+62)),'b':(B['b'][0]*K-205,Y(B['f']-62),B['b'][0]*K+168,Y(B['f']+62)),'card':(16,Y(B['card'][0]-6),1064,Y(B['card'][1]+8)),'cp':(18,Y(B.get('cp',0)-40),1062,Y(B.get('cp',0)+40))}[m]
            p=ez((u-.12)/.35)
            if p>0 and (m!='b' or 1):
                x0,y0=tr(*bx[:2]);x1,y1=tr(*bx[2:]); ov=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(ov).rounded_rectangle((x0,y0,x1,y1),22,outline=RED+(255,),width=9); k=np.zeros((1920,1080),np.uint8); k[:, :int(x0+(x1-x0)*p)+6]=255; im.paste(ov,(0,0),Image.fromarray(np.minimum(k,np.array(ov)[...,3])))
        big,sub=M[i]; h=big.height+(sub.height+4 if sub else 0); cy=B['cyk']+(70 if len(s[3])>1 else 0) if m in('f','b') else (1075 if rec in('r13b','s15b') and i==0 else 1010)
        if rec=='s06b' and i==0: cy=1205
        if m=='cp' and rec=='r09b': cy=1115
        if s[0]=='fgarde' or m=='card': cy=1010
        y=int(cy-h/2); im.alpha_composite(big,(0,y))
        if sub:
            q=ez((u-.18)/.22) if i else (1 if t<.01 else ez((u+.12)/.22)); 
            if q>0: w=max(1,int(sub.width*(.7+.3*q))); hh=max(1,int(sub.height*(.7+.3*q))); x=sub.resize((w,hh),Image.LANCZOS); x.putalpha(x.getchannel('A').point(lambda a:int(a*q))); im.alpha_composite(x,((1080-w)//2,y+big.height+4+(sub.height-hh)//2))
        im.alpha_composite(seoim,((1080-seoim.width)//2,18 if rec in('r09b','s06b') else 52)); return np.array(im.convert('RGB'))
    if still:
        ts=[0]+[T[i]+D[i]*.8 for i in range(len(T))]; L=[cv2.resize(frame(t),(330,587)) for t in ts]; 
        while len(L)%5: L.append(L[0]*0)
        cv2.imwrite(out,cv2.cvtColor(cv2.vconcat([cv2.hconcat(L[i:i+5]) for i in range(0,len(L),5)]),cv2.COLOR_RGB2BGR)); print(v,round(tot,2)); return
    cmd=['ffmpeg','-nostdin'][:1]+['-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-']; fl=''
    for k,s in enumerate(SC): cmd+=['-i',f'v/{s[0]}.wav']; fl+=f'[{k+1}:a]adelay={round(T[k]*1000)+10}[a{k}];'
    fl+=''.join(f'[a{k}]' for k in range(len(SC)))+f'amix={len(SC)}:normalize=0,apad,atrim=0:{tot},alimiter=limit=0.85,aresample=48000[o]'
    cmd+=['-filter_complex',fl,'-map','0:v','-map','[o]','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ac','2','-movflags','+faststart',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for k in range(round(tot*30)): p.stdin.write(frame(k/30).tobytes())
    p.stdin.close(); print(v,round(tot,2),p.wait())
main(sys.argv[1],sys.argv[2],len(sys.argv)>3)
