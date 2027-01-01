import torch,soundfile as sf,numpy as np,os,re,subprocess,difflib,logging
torch.set_num_threads(2); logging.disable(logging.WARNING)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from faster_whisper import WhisperModel
from guion import G
W=WhisperModel('small',compute_type='int8',cpu_threads=2); m=C.from_pretrained(device='cpu')
REF={'A':'es_m1','B':'es_f1','C':'es_m1','D':'en_f1','E':'fr_f1','F':'fr_f1'}; H={'es':'Jacu','fr':'Hacou','en':'Hacoo'}
NUM=[('dos mil veintisiete','2027'),('cincuenta y dos','52'),('siete con treinta y dos','7,32'),('quarante-quatre euros quatre-vingt-dix-huit','44,98'),('vingt à vingt-neuf','20 à 29'),('trescientos','300'),('one.','1'),('two.','2'),('three.','3'),('three','3'),('catorce por ciento','14%'),('quatorze pour cent','14%'),('fourteen percent','14%'),('catorce','14'),('quatorze','14'),('fourteen','14'),('cincuenta','50'),('cinquante-deux euros trente','52,30'),('sept euros trente-deux','7,32'),('cien','100'),('siete','7'),('euros','€')]
def n(s):
    s=s.lower()
    for a,b in NUM: s=s.replace(a,b)
    s=re.sub(r'\b(ha|ja|a|dha|ya)[ckq]+(o+|u+|ou|oo|oup)h?\b','X',s.replace('à coup','X').replace('a coup','X')); return re.sub(r'[^a-zà-ÿ0-9X ]','',s).split()
for k,(lg,L) in G.items():
    m.prepare_conditionals(f'ref/{REF[k]}.flac',exaggeration=.6)
    for id,t in L:
        if os.path.exists(f'v/{id}.wav'): continue
        best=None
        for s in range(4):
            torch.manual_seed(11+s*37); w=m.generate(t.replace('Hacoo',H[lg]),language_id=lg,exaggeration=.6,cfg_weight=.5,temperature=.65).squeeze().cpu().numpy(); sf.write('x.wav',w,m.sr)
            a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','x.wav','-ar','16000','-ac','1','-f','f32le','-']),np.float32)
            ws=[q for g in W.transcribe(a,language=lg,word_timestamps=True)[0] for q in g.words]; h=''.join(q.word for q in ws); r=difflib.SequenceMatcher(None,n(t),n(h)).ratio()
            e=min(len(w)/m.sr,(ws[-1].end if ws else 9)+.22); 
            if best is None or r>best[0]: best=(r,h,e); sf.write(f'v/{id}.wav',w[:int(e*m.sr)],m.sr)
            if r>.9: break
        print('OK',id,round(best[0],2),round(best[2],1),best[1],flush=True)
print('FIN',flush=True)
