# voz por escena -> duraciones -> render -> mezcla. uso: python3 vo.py M3 es salida.mp4
import sys,os,json,subprocess,hashlib,urllib.request,urllib.error
V='TX3LPaxmHKxFdv7VOQHJ'
G={
('M1','es'):["Código Hacoo del catorce por ciento. ¿Cuántos euros son?","Si pides veinte, te quita dos con ochenta. Si pides cincuenta, siete. Y si pides cien, catorce.","¿Y con doscientos once? Los mismos catorce. Ese es el tope.","Así sale en la app: de doscientos once a ciento noventa y siete.","O sea, que lo aprovechas al máximo con unos cien euros. Con POLE catorce, en tu primer pedido.","Guárdalo, y ya sabes cuánto es el"],
('M1','fr'):["Code promo Hacoo, quatorze pour cent. Ça fait combien ?","Pour vingt euros, tu enlèves deux quatre-vingts. Pour cinquante, sept. Et pour cent, quatorze.","Et avec deux cent onze ? Toujours quatorze. C'est le maximum.","Dans l'appli, ça donne ça : de deux cent onze à cent quatre-vingt-dix-sept.","Donc tu as la remise maximale dès cent euros environ. Avec POLE quatorze, sur ta première commande.","Enregistre-la, et retiens bien le"],
('M2','es'):["¿Hacoo llega para Reyes?","Miré un pedido el veintisiete de diciembre,","y la app me da entrega estimada del ocho al diecisiete de enero.","Reyes es el seis, y llega del ocho al diecisiete.","Así que para Reyes, no llega.","Si es un regalo, busca un plan B en tienda. Y si no hay prisa, pídelo ya.","Guárdalo, y pásaselo a quien pregunte si"],
('M3','es'):["Código Hacoo: las tres reglas.","Uno. Descuenta un catorce por ciento, y como máximo catorce euros.","Dos. Es solo para el primer pedido.","Tres. Se pone antes de pagar, en la casilla del cupón.","Y en la app se ve así: menos catorce euros.","Guárdalo, y no te olvides del"],
('M3','fr'):["Code promo Hacoo : les trois règles.","Un. C'est quatorze pour cent de remise, quatorze euros maximum.","Deux. C'est seulement sur la première commande.","Trois. Tu le mets avant de payer, dans la case coupon.","Et dans l'appli, ça donne moins quatorze euros.","Enregistre-la avant de chercher un"],
('M4','es'):["Antes de pagar en Hacoo, mira estas tres cosas.","Uno, el plazo. Pedido mirado el veintisiete de diciembre: del ocho al diecisiete de enero.","Dos, los paquetes. El mío viene en tres, así que no te asustes si llega por partes.","Y tres: si es tu primer pedido, con POLE catorce tienes un catorce por ciento de descuento.","Guárdalo, y míralo siempre"],
}
MIN={'M1':[2.6,5.2,3.0,3.4,3.8,2.0],'M2':[2.2,2.2,3.2,3.6,2.2,3.8,2.0],'M3':[2.2,2.6,2.4,2.4,2.8,2.0],'M4':[2.6,3.6,3.6,3.6,2.0]}
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def tts(t):
    os.makedirs('vo',exist_ok=True); f='vo/'+hashlib.md5((V+t).encode()).hexdigest()[:12]
    if not os.path.exists(f+'.wav'):
        k=open(os.environ.get('EL_KEY_FILE','/root/.elk/k')).read().strip()
        q=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/'+V,data=json.dumps(dict(text=t,model_id='eleven_multilingual_v2',voice_settings=dict(stability=.45,similarity_boost=.8,style=.25,speed=1.1))).encode(),headers={'xi-api-key':k,'Content-Type':'application/json'})
        try: d=urllib.request.urlopen(q).read()
        except urllib.error.HTTPError as e: sys.exit(f'VOZ {e.code} '+e.read().decode()[:200])
        open(f+'.mp3','wb').write(d)
        # recorta silencios de los extremos
        subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.mp3','-af','silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse','-ar','48000','-ac','1',f+'.wav'],check=True)
    return f+'.wav'
if __name__=='__main__':
    c,l,o=sys.argv[1:4]; w=[tts(t) for t in G[c,l]]; D=[]; at=[]; a=0
    for m,f in zip(MIN[c],w): d=round((max(m,dur(f)+.14))*30)/30; at.append(a); D.append(round(d,4)); a+=d
    subprocess.run(['python3','cap.py',c,l,'/tmp/v_%s%s.mp4'%(c,l),'r',json.dumps(D,separators=(',',':'))],check=True)
    inp=[];fl=''
    for k,(f,t) in enumerate(zip(w,at)): inp+=['-i',f]; fl+=f'[{k+1}:a]adelay={round(t*1000)+20}[a{k}];'
    fl+=''.join(f'[a{k}]' for k in range(len(w)))+f'amix={len(w)}:normalize=0,apad,atrim=0:{a},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[o]'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','/tmp/v_%s%s.mp4'%(c,l),*inp,'-filter_complex',fl,'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True); print(o,round(a,1),D)
