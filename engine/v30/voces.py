import json,subprocess,os,re
import numpy as np
from faster_whisper import WhisperModel
D='/home/claude/pole-claude/engine/v2/vo_cache/'; m={t:h for h,(s,t) in json.load(open('/tmp/voc.json')).items()}
P={'donde':("¿Dónde se pone el código de Hacoo? Aquí va.",None),'escribo':("Escribo el código en la casilla del cupón,",None),'solicitar':("le doy a solicitar,",None),'solic2':("y le das a solicitar.",None),'solic3':("solicitar,",None),
'es14':("¿Por qué catorce? Es un catorce por ciento, con un tope de catorce euros.",('es',None)),'primer':("Es para el primer pedido, y en productos seleccionados.",None),'guarda':("Guárdalo. Por eso",(None,'por')),
'cuanto':("¿Cuánto descuenta de verdad un código de Hacoo?",None),'c50':("En un pedido de cincuenta, te quita siete.",None),'c100':("En uno de cien, los catorce enteros.",None),'aqui':("Se pone aquí, en la casilla del cupón,",None),'pasa':("Pásaselo a quien siempre pregunta.",None),
'cod27':("Código descuento Hacoo dos mil veintisiete. Activo.",None),'nofun':("¿El cupón de Hacoo no te funciona? Casi siempre es por esto.",(None,'casi')),'falta':("Falta un paso: tocar solicitar.",None),'sinotros':("Y solo en productos seleccionados, sin otros descuentos.",None),
'f3':("Code promo Hacoo : les trois règles à connaître.",None),'f1':("Un : c'est quatorze pour cent, avec un maximum de quatorze euros.",None),'f1b':("Un : c'est quatorze pour cent, avec un maximum de quatorze euros.",("c",None)),'f2':("Deux : c'est pour la première commande, sur les produits sélectionnés.",None),'f2b':("Deux : c'est pour la première commande, sur les produits sélectionnés.",("c",None)),
'f33':("Trois : tu le mets avant de payer.",None),'ftape':("Tu tapes le code dans la case coupon,",None),'fapp':("tu appuies sur appliquer,",None),'fgarde':("Garde-le. Et voilà comment j'ai payé",(None,'et')),'fcomb':("Un code réduc Hacoo, ça enlève combien en vrai ?",None)}
W=WhisperModel('small',compute_type='int8'); out={}
def pcm(f): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-']),np.float32)
for k,(t,cut) in P.items():
    f=D+m[t]+'_t2.wav'; f=f if os.path.exists(f) else D+m[t]+'.mp3'; a=pcm(f); s,e=0,len(a)/16000
    ws=[w for g in W.transcribe(a,word_timestamps=True,language='fr' if k[0]=='f' and k!='falta' else 'es')[0] for w in g.words]
    if cut:
        A,B=cut; n=[re.sub(r"[^\wáéíóú']",'',w.word.lower()) for w in ws]; print(k,[(x,round(w.start,2),round(w.end,2)) for x,w in zip(n,ws)][:14])
        def quiet(t0,t1):  # punto más silencioso
            i=np.arange(int(max(t0,0)*16000),int(t1*16000),80); r=[np.abs(a[j:j+240]).mean() for j in i]; return i[int(np.argmin(r))]/16000
        if A: j=[i for i,x in enumerate(n) if x==A or (A=='c' and x[:1]=='c')][0]; s=quiet(ws[j].start-.12,ws[j].start+.06)
        if B: j=[i for i,x in enumerate(n) if x.startswith(B[:2]) and i>0][0]; e=quiet(ws[j-1].end-.02,ws[j].start+.05)
    af=f'atrim={s}:{e},asetpts=PTS-STARTPTS,silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,afade=t=in:d=0.02,areverse,loudnorm=I=-15:TP=-1.5'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',af,'-ar','48000','-ac','1',f'v/{k}.wav'],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'v/{k}.wav'])); tx=' '.join(g.text for g in W.transcribe(pcm(f'v/{k}.wav'),language='fr' if k[0]=='f' and k!='falta' else 'es')[0]); print(k,round(d,2),tx)
