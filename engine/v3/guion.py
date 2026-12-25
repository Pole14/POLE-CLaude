import json,os,base64,subprocess,urllib.request,hashlib,sys
# cada trozo: "hablado|en pantalla" ; '#clave' al principio marca un evento
G={
'N_en':['#hook Searching for a Hacoo discount code?|','#look Watch what it does to this basket.|','#i1 Football boots,|','#i2 black high-tops,|','#i3 trainers,|','#i4 and a beanie.|','#sum One hundred thirty-eight, seventy-six.|',
 '#box At checkout, go to the coupon box,|','#type type one twenty Hacoo, all one word,|','#tap hit apply,|','#off and a hundred and twenty euros come off.|','#now Now I pay eighteen seventy-six.|',
 "#max One twenty is the maximum, on selected products.|",'#fin Save it before you order.|'],
'E_es':['#hook Cupón de Hacoo del cien por cien|cupón hacoo del 100 %','y aun así pagas tres con setenta.|y aun así pagas 3,70 €','¿Por qué?|¿por qué?',
 '#iman Imagina que el cupón es un imán.|el cupón es un imán','#prod Aquí tienes el producto:|aquí, el producto','treinta y cinco con cuarenta y siete.|35,47 €',
 '#env Y aquí, el envío:|y aquí, el envío','tres con setenta.|3,70 €','#pull Enciendes el imán|enciendes el imán','y se lleva el producto entero.|se lleva el producto',
 '#stay Pero el envío no se mueve.|el envío no se mueve','#app En la app lo ves:|en la app lo ves','#type escribes ciento veinte Hacoo,|120HACOO','#tap solicitar,|solicitar','#res y solo queda el envío.|solo queda el envío',
 '#fin Mira esa línea antes de confirmar.|mira esa línea antes de pagar','Guárdalo.|guárdalo'],
'D_fr':['#hook Ton code Hacoo|ton code hacoo','ne marche pas ?|ne marche pas ?','Il y a trois raisons possibles.|3 raisons possibles',
 "#n1 Un : l'article n'est pas inclus.|1. article non inclus",'Les coupons sont valables|coupons valables','sur des produits précis.|sur des produits précis',
 '#n2 Deux : il était déjà soldé.|2. il était déjà soldé','Les promos et les articles spéciaux|promos et spéciaux','sont exclus.|sont exclus',
 '#n3 Trois : tu as mis un espace.|3. tu as mis un espace',"#join Tout s'écrit collé.|tout s'écrit collé",
 "#ok Tu changes d'article, tu réessaies,|change et réessaie",'#green et ça passe.|et ça passe',
 "#app Dans l'appli :|dans l'appli",'#type cent vingt Hacoo,|120HACOO','#tap appliquer,|appliquer','#res et la réduction tombe.|et la réduction tombe',"#fin Jusqu'à cent vingt. Garde-le.|jusqu'à 120, garde-le"],
'A_es':['#hook El cupón de Hacoo pone|el cupón de hacoo pone','cien por cien,|100 %','hasta ciento veinte euros.|hasta 120 €','¿Y eso qué es?|¿y eso qué es?',
 '#tubo Piensa en un tubo|piensa en un tubo','donde solo caben|donde solo caben','ciento veinte euros.|120 €',
 '#p1 Llega un pedido|llega un pedido','de treinta y cinco.|de 35 €','Cabe entero,|cabe entero','así que lo paga el cupón.|lo paga el cupón',
 '#p2 Ahora uno|ahora uno','de ciento treinta y ocho.|de 138 €','Se llena,|se llena','#tapa se cierra,|se cierra','#sobra y los dieciocho que sobran|y los 18 que sobran','los pagas tú.|los pagas tú',
 '#app En la app es igual:|en la app es igual','#type escribes ciento veinte Hacoo,|120HACOO','#tap solicitar,|solicitar','#res y el descuento sale en rojo.|el descuento, en rojo',
 '#fin Vale en productos seleccionados.|en productos seleccionados','Guárdalo para cuando pidas.|guárdalo para cuando pidas'],
'A_fr':['#hook Le coupon Hacoo dit|le coupon hacoo dit','cent pour cent,|100 %',"jusqu'à cent vingt.|jusqu'à 120",'Ça veut dire quoi ?|ça veut dire quoi ?',
 '#tubo Imagine un tube|imagine un tube','qui contient|qui contient','cent vingt, pas plus.|120, pas plus',
 '#p1 Une commande|une commande','de trente-six arrive.|de 36','Tout rentre,|tout rentre','donc le coupon paie tout.|le coupon paie tout',
 '#p2 Maintenant, une|maintenant, une','de cent trente-huit.|de 138','Ça se remplit,|ça se remplit','#tapa ça se ferme,|ça se ferme','#sobra et les dix-huit qui restent,|les 18 qui restent',"c'est toi qui les paies.|c'est pour toi",
 "#app Dans l'appli, pareil :|dans l'appli, pareil",'#type tu écris cent vingt Hacoo,|120HACOO','#tap appliquer,|appliquer','#res et la réduction sort en rouge.|la réduction, en rouge',
 '#fin Sur des produits sélectionnés.|produits sélectionnés','Garde-le pour ta commande.|garde-le pour ta commande'],
'B_es':['#hook ¿Hacoo te puede cerrar la cuenta|¿te cierran la cuenta','por pedir reembolsos?|por pedir reembolsos?',
 '#r1 Pides uno. Normal.|pides uno: normal','Tienes quince días|tienes 15 días','desde que te llega el pedido.|desde que te llega',
 '#r2 Pides otro. Y otro. Y otro más.|y otro... y otro','#lean Y aquí la cosa cambia.|aquí cambia la cosa',
 '#rev En Trustpilot hay clientes|en trustpilot hay clientes','que cuentan lo mismo:|que cuentan lo mismo','varios reembolsos,|varios reembolsos','#lock y cuenta bloqueada.|y cuenta bloqueada','Alguno dice que con solo dos.|alguno, con solo dos',
 '#lim ¿El límite?|¿el límite?','Yo no lo he encontrado publicado.|no lo he visto publicado',
 '#c1 Así que pídelo si hay|así que pídelo si hay','un problema de verdad,|un problema de verdad','#c2 con fotos,|con fotos','#c3 y dentro de los quince días.|dentro de los 15 días',
 '#fin Guárdalo antes de tu próximo pedido de Hacoo.|guárdalo antes de pedir'],
'C_es':['#hook Esto pasa|esto pasa','cuando le das a confirmar|cuando confirmas','en Hacoo.|en hacoo',
 '#prep Primero lo preparan.|primero lo preparan','De tres a cinco días laborables.|3-5 días laborables',
 '#split Si has pedido varias cosas,|si pides varias cosas','pueden salir en paquetes distintos.|pueden ir separadas',
 '#fly Luego viaja.|luego viaja','Y la app te dice cuánto tarda:|la app dice cuánto tarda','en este pedido, de treinta a treinta y nueve días.|en este, 30-39 días',
 '#van Y un día,|y un día','llaman al timbre.|llaman al timbre','#door Desde ahí tienes quince días|desde ahí, 15 días','por si hay que devolver algo.|para devolver',
 '#app Ah, y antes de confirmar:|y antes de confirmar','#type ese, e, veinticinco.|SE25','#res Veinticinco por ciento menos.|25 % menos','#fin Guárdalo.|guárdalo'],
'C_fr':['#hook Voilà ce qui se passe|voilà ce qui se passe','quand tu confirmes|quand tu confirmes','sur Hacoo.|sur hacoo',
 "#prep D'abord, on la prépare.|d'abord, préparation",'Trois à cinq jours ouvrés.|3 à 5 jours ouvrés',
 '#split Si tu as pris plusieurs articles,|si tu prends plusieurs articles','ils peuvent partir séparément.|ils partent séparément',
 '#fly Ensuite, ça voyage.|ensuite, ça voyage',"Et l'appli te donne le délai :|l'appli donne le délai",'sur cette commande, dix à quinze jours.|ici, 10 à 15 jours',
 '#van Et un jour,|et un jour','ça sonne à la porte.|ça sonne','#door À partir de là, quinze jours|à partir de là, 15 jours',"pour renvoyer un article.|pour un retour",
 '#app Et avant de confirmer :|et avant de confirmer','#type S, E, vingt-cinq.|SE25','#res Vingt-cinq pour cent de moins.|-25 %','#fin Garde-le.|garde-le'],
'D_es':['#hook ¿Tu cupón de Hacoo|¿tu cupón de hacoo','no funciona?|no funciona?','Puede ser por tres cosas.|puede ser por 3 cosas',
 '#n1 Una: ese producto no entra.|1. ese producto no entra','Los cupones son|los cupones son','para productos específicos.|para productos específicos',
 '#n2 Dos: ya estaba rebajado.|2. ya estaba rebajado','Los descuentos y especiales|descuentos y especiales','quedan fuera.|quedan fuera',
 '#n3 Tres: lo has escrito separado.|3. lo has escrito separado','#join Va todo junto.|va todo junto',
 '#ok Cambias el producto, repites,|cambias y repites','#green y entra.|y entra',
 '#app En la app, así:|en la app, así','#type Hacoo ciento ochenta,|HACOO180','#tap solicitar,|solicitar','#res y se descuenta.|y se descuenta','#fin Hasta ciento ochenta euros. Guárdalo.|hasta 180 €, guárdalo'],
'D_en':['#hook Hacoo code|hacoo code','not working?|not working?','Could be one of three things.|it could be 3 things',
 "#n1 One: that item isn't included.|1. item not included",'Coupons only cover|coupons only cover','specific products.|specific products',
 '#n2 Two: it was already on sale.|2. already on sale','Discounted and special items|discounted and special','are left out.|are left out',
 '#n3 Three: you typed a space.|3. you typed a space',"#join It's all one word.|it's all one word",
 '#ok Swap the item, try again,|swap it, try again',"#green and it's in.|and it's in",
 '#app In the app:|in the app','#type ninety sales,|90SALES','#tap apply,|apply','#res and it comes off.|and it comes off','#fin Ninety percent off one item. Save it.|90% off 1 item. save it'],
}
def mk(k):
    ch=[];
    for c in G[k]:
        key=None
        if c[0]=='#': key,c=c[1:].split(' ',1)
        a,b=c.split('|');ch.append([key,a,b])
    text=' '.join(c[1] for c in ch);h=hashlib.md5(text.encode()).hexdigest()[:10];p=f'v/{k}_{h}.json'
    if not os.path.exists(p):
        key=open(os.environ['EL_KEY_FILE']).read().strip()
        body=json.dumps({"text":text,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":.42,"similarity_boost":.8,"style":.35,"speed":1.06}}).encode()
        r=urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ/with-timestamps?output_format=mp3_44100_192",data=body,headers={'xi-api-key':key,'Content-Type':'application/json'})
        open(p,'wb').write(urllib.request.urlopen(r).read())
    d=json.load(open(p));al=d['alignment'];S,E=al['character_start_times_seconds'],al['character_end_times_seconds'];open(f'v/{k}.mp3','wb').write(base64.b64decode(d['audio_base64']))
    i=0;out=[]
    for key,a,b in ch:
        last=len(a)-1
        while last and not a[last].isalnum(): last-=1
        out.append({'k':key,'d':b,'a':S[i],'b':E[i+last]});i+=len(a)+1
    e=subprocess.run(['ffmpeg','-i',f'v/{k}.mp3','-af','silencedetect=n=-36dB:d=0.26','-f','null','-'],capture_output=True,text=True).stderr
    import re
    ss=[float(v) for v in re.findall(r'silence_start: ([\d.-]+)',e)];se=[float(v) for v in re.findall(r'silence_end: ([\d.]+)',e)]
    end=out[-1]['b']+.35;cuts=[(max(0,p+.1),q-.09) for p,q in zip(ss,se) if q<end and p>.05]
    t0=max(0,out[0]['a']-.05);cuts=[(0,t0)]+cuts;segs=[];q=0
    for c0,c1 in cuts:
        if c0>q+.01: segs.append((q,c0))
        q=c1
    segs.append((q,end));mp=lambda t:t-sum(min(t,c1)-c0 for c0,c1 in cuts if t>c0)
    for c in out: c['a']=mp(c['a']);c['b']=mp(c['b'])
    f=';'.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,b-a-.012):.3f}:d=0.012[s{n}]' for n,(a,b) in enumerate(segs))+';'+''.join(f'[s{n}]' for n in range(len(segs)))+f'concat=n={len(segs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5,aresample=48000[o]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'v/{k}.mp3','-filter_complex',f,'-map','[o]',f'v/{k}.wav'],check=True)
    dur=out[-1]['b']+.7;json.dump({'c':out,'dur':dur},open(f'v/{k}.tl.json','w'),ensure_ascii=False);print(k,round(dur,1),{c['k']:round(c['a'],2) for c in out if c['k']})
for k in (sys.argv[1:] or G): mk(k)
