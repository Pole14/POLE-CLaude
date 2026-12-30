import sys,cv2,numpy as np,subprocess,os
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/pole-claude/'; V=R+'fonts/tiktoksans_var.ttf'; K=1080/1180
def F(s,w=560,o=36): f=ImageFont.truetype(V,s); f.set_variation_by_axes([o,100,w,0]); return f
A=lambda n:Image.open(n+'.png').convert('RGBA')
def bb(im): return im.getchannel('A').point(lambda a:255*(a>90)).getbbox()
def tx(t,s,w=560,b=.0655,tr=0):
    f=F(s,w); st=round(s*b); im=Image.new('RGBA',(int(f.getlength(t)+abs(tr)*s*len(t))+4*st+40,int(s*1.6)),(0,0,0,0)); d=ImageDraw.Draw(im); X=[2*st+f.getlength(t[:i])+tr*s*i for i in range(len(t))]
    for x,c in zip(X,t): d.text((x,s*.1),c,font=f,fill='black',stroke_width=st,stroke_fill='black')
    for x,c in zip(X,t): d.text((x,s*.1),c,font=f,fill='white')
    return im.crop(bb(im))
def put(base,im,x,y): base.alpha_composite(im,(max(0,round(x)),max(0,round(y))))
def layer(): return Image.new('RGBA',(1080,1920),(0,0,0,0))
emo=lambda n,h:(lambda i:i.resize((round(i.width*h/i.height),h),Image.LANCZOS))(Image.open(R+f'engine/emo/{n}.png').convert('RGBA'))
def main(m,out,still=None):
    H=layer(); a=tx('este cupón de',108); put(H,a,540-a.width/2,752); s=108
    b=tx(f'{m} aún funciona',s)
    b_noacc=tx(f'{m} aun funciona',s); put(H,b,540-b.width/2,879-(b.height-b_noacc.height))
    P=layer(); p=tx('(comprobado',88); q=tx(')',88); c=emo('check',86); W=p.width+c.width*2+4+q.width-6; x=540-W/2; put(P,p,x,1026); put(P,c,x+p.width-1,1026); put(P,c,x+p.width+c.width+3,1026); put(P,q,x+p.width+2*c.width+2,1026)
    C=layer(); g=tx('POLE14',200,600,.075,-.03); t,d=A('ticket'),A('dedo'); tot=t.width+g.width+d.width-6; z=min(1,1000/tot); f=lambda i:i.resize((round(i.width*z),round(i.height*z)),Image.LANCZOS); g,t,d=f(g),f(t),f(d); x=540-(t.width+g.width+d.width-6)/2; cy=1124; put(C,t,x,cy-t.height/2+3); put(C,d,x+t.width+g.width-6,cy-d.height/2+3); put(C,g,x+t.width-3,cy-g.height/2)
    E=layer(); l1=tx('14% dto',130); e1=emo('n_gift',118); l2=tx('1er pedido',129); e2=emo('check',127); w=l1.width+e1.width; put(E,l1,540-w/2,1125); put(E,e1,540-w/2+l1.width,1122); w=l2.width+e2.width; put(E,l2,540-w/2,1277); put(E,e2,540-w/2+l2.width-2,1272)
    mano=A('mano'); fle=Image.new('RGBA',(1080,1920)); y0=round(340*1.875); fl=A('flecha'); fle.paste(fl.crop((0,0,fl.width,min(fl.height,1920-y0))),(0,y0))
    ro=A('rojo'); her=ro.crop((0,0,230,103)); HR=layer(); HR.alpha_composite(her,(0,y0))
    SS=3; el=Image.new('L',(1080*SS,460*SS)); de=ImageDraw.Draw(el); pts=[]
    for k in range(400):
        th=np.radians(-62-360*k/399); pts.append((160+183*np.cos(th),850+(103+5*np.sin(th*1.0+.6))*np.sin(th),9+3.2*abs(np.sin(th/2+.9))))
    cap=cv2.VideoCapture(R+'recs/r08b.mp4'); FR=[]
    while 1:
        ok,fr=cap.read()
        if not ok: break
        FR.append(cv2.imencode('.jpg',cv2.resize(fr,(1080,round(fr.shape[0]*K)),interpolation=cv2.INTER_AREA),[1,97])[1])
    fps=60.; G=lambda t:cv2.imdecode(FR[min(len(FR)-1,max(0,int(t*fps)))],1)
    MP=[(0,.2),(2.2,1.6),(2.2,5.55),(2.95,5.97),(3.95,6.10),(4.25,6.10),(4.25,7.42),(5.75,7.50),(7.55,8.86),(8.3,8.95),(8.3,9.55),(9.15,10.3),(9.65,10.9),(10.75,10.95),(10.75,12.40),(11.4,13.0),(12.6,14.0)]
    def src(t):
        for (a,b),(c,d) in reversed(list(zip(MP,MP[1:]))):
            if t>=a and c>a: return b+(d-b)*min(1,(t-a)/(c-a))
        return MP[0][1]
    KY=[(0,0),(.3,-210),(.75,20),(1.1,-160),(1.5,40),(1.85,-60),(2.2,0),(99,0)]
    def cart(t):
        for (a,b),(c,d) in zip(KY,KY[1:]):
            if a<=t<c: u=(t-a)/(c-a); return b+(d-b)*(.5-.5*np.cos(np.pi*u))
        return 0
    def paint(im,rt):
        if rt<5.3: im[round(182*K):round(276*K),4:round(700*K)]=im[round(230*K),round(800*K)]
        if 5.45<rt<6.3:
            a,b=round(256*K),round(646*K); im[a:b,:]=im[round(700*K),5]
            if rt>5.8: im[round(330*K):round(604*K),round(30*K):round(1150*K)]=255; I=Image.fromarray(im[...,::-1].copy()); d=ImageDraw.Draw(I); d.text((62,390),'*** ***',font=F(44,650),fill=(30,30,30)); d.text((62,452),'*** *******',font=F(34,400),fill=(150,150,150)); im=np.array(I)[...,::-1].copy()
        return im
    def scroll(im,o):
        y0,y1=round(296*K),round(1985*K); s=im[y0:y1].copy(); o=int(round(o)); n=np.full_like(s,240)
        if o<0: n[:o]=s[-o:]
        elif o>0: n[o:]=s[:-o]
        else: n=s
        im[y0:y1]=n; return im
    def bg(t):
        rt=src(t); im=paint(G(rt),rt)
        if t<2.2: im=scroll(im,cart(t))
        if 2.2<=t<2.5:
            u=(t-2.2)/.3; e=1-(1-u)**3; q=paint(G(1.6),1.6); X=int(1080*(1-e)); o=(np.roll(q,-int(300*e),1)*(1-.12*e)).astype(np.uint8); o[:,X:]=im[:,:1080-X]; im=o
        if 3.95<=t<4.25:
            u=(t-3.95)/.3; e=u*u*(3-2*u); B=G(7.42); o=int(610*e); hd=round(296*K); x=im.copy(); x[hd:-o or None]=im[hd+o:]; y=np.clip((u-.45)/.45,0,1); x=cv2.addWeighted(x,1-y,B,y,0); k=int(40*np.sin(np.pi*u))|1; x[hd:]=cv2.blur(x[hd:],(1,k)); im=x
        top=0 if t<8.3 else 210; return im[top:top+1920]
    dim=lambda t:np.interp(t,[7.5,8.27,8.3,9.1],[1,0,0,1])
    def wipe(L,p,soft=90):
        if p>=1: return L
        b=L.getbbox(); e=b[0]-soft+(b[2]-b[0]+soft)*p; m=np.clip((e+soft-np.arange(1080))/soft,0,1); a=np.array(L); a[...,3]=(a[...,3]*m).astype(np.uint8); return Image.fromarray(a)
    def intro(L,u):
        if u>=1: return L
        a=np.array(L).astype(np.float32); a[...,:3]*=a[...,3:]/255; e=1-(1-u)**3; sy=.35+.65*e; cy=1262; X,Y=np.meshgrid(np.arange(1080,dtype=np.float32),np.arange(1920,dtype=np.float32)); w=(1-e)*46; mx=X-w*np.sin((Y-1120)/42); my=(Y-w*.55*np.sin(X/120)-cy)/sy+cy
        o=cv2.remap(a,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR); k=int(60*(1-e))|1; o=cv2.blur(o,(k,max(1,k//6)|1)) if k>1 else o; al=o[...,3:]; o[...,:3]=np.where(al>1,o[...,:3]/np.maximum(al,1)*255,0); o[...,3]*=min(1,u*4); return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
    def frame(t):
        im=(bg(t).astype(np.float32)*dim(t)).astype(np.uint8); im=Image.fromarray(im[...,::-1].copy()).convert('RGBA')
        if 6.2<=t<8.3:
            n=int(400*min(1,(t-6.2)/.42)); l=Image.new('L',(400*SS,300*SS)); d=ImageDraw.Draw(l)
            for x,y,r in pts[:n]: d.ellipse(((x-r+0)*SS,(y-700-r)*SS,(x+r)*SS,(y-700+r)*SS),fill=255)
            l=l.resize((400,300),Image.LANCZOS); im.paste(Image.new('RGBA',(400,300),(240,0,0,255)),(0,700),l); im.alpha_composite(wipe(HR,(t-6.45)/.3,60)); 
            if t>7.2: im.alpha_composite(wipe(fle,(t-7.2)/.3,50))
        if 8.1<=t<10.75:
            y=572+11*np.sin(2*np.pi*(t-8.1)/.55); s=np.interp(t,[8.1,8.22],[.75,1]); h=mano.resize((int(mano.width*s),int(mano.height*s)),Image.LANCZOS); im.alpha_composite(h,(770,int(y)))
        if t<3.1: im.alpha_composite(H); im.alpha_composite(wipe(P,(t+.12)/1.25))
        if 3.4<=t<9.6: im.alpha_composite(wipe(C,(t-3.4)/1.05,120))
        if t>=9.65: im.alpha_composite(intro(E,(t-9.65)/.6))
        return np.array(im.convert('RGB'))
    T=12.6
    if still:
        ts=[0,.3,.7,1.5,2.5,2.9,3.6,4.1,4.4,5.4,6.4,7.3,7.8,8.25,8.5,8.9,9.5,9.72,9.9,10.4,10.9,11.8]; L=[cv2.resize(frame(t),(270,480),interpolation=3) for t in ts]
        while len(L)%8: L.append(L[0]*0)
        cv2.imwrite(out,cv2.vconcat([cv2.hconcat(L[i:i+8]) for i in range(0,len(L),8)])[...,::-1]); cv2.imwrite(out[:-4]+'_f.png',cv2.hconcat([frame(2.8),frame(5.4),frame(11.8)])[...,::-1]); return
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','vo.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-af',f'apad,atrim=0:{T}','-c:v','libx264','-preset','veryfast','-crf','13','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ac','2','-t',str(T),'-movflags','+faststart',out],stdin=subprocess.PIPE)
    for k in range(int(T*30)): pr.stdin.write(frame(k/30).tobytes())
    pr.stdin.close(); print(out,pr.wait())
main(sys.argv[1],sys.argv[2],len(sys.argv)>3)
