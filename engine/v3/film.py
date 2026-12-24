import sys,time,base64,subprocess,json,random
from playwright.sync_api import sync_playwright
ID=sys.argv[1];ts=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='-' else None
port=random.randint(9000,9900);sv=subprocess.Popen(['python3','-m','http.server',str(port)],stdout=-3,stderr=-3);time.sleep(.8)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':1080,'height':1920});g.on('console',lambda m:None if 'GPU stall' in m.text else print(m.text[:300]));g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
    g.goto(f'http://localhost:{port}/film.html?id={ID}');g.wait_for_function('window.ok',timeout=90000);D=g.evaluate('DUR')
    J=lambda t:base64.b64decode(g.evaluate(f'renderAt({t})').split(',')[1])
    if ts:
        import cv2,numpy as np;ims=[cv2.resize(cv2.imdecode(np.frombuffer(J(t),np.uint8),1),(432,768),interpolation=3) for t in ts]
        while len(ims)%6:ims.append(ims[0]*0)
        cv2.imwrite(f'/tmp/f_{ID}.jpg',cv2.vconcat([cv2.hconcat(ims[i:i+6]) for i in range(0,len(ims),6)]),[1,85])
    else:
        t0=time.time();o=f'out/{ID}.tmp.mp4';x=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-i',f'v/{ID}.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-profile:v','high','-crf','16','-maxrate','16M','-bufsize','24M','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','apad','-t',f'{D:.3f}','-c:a','aac','-b:a','256k','-ar','44100','-movflags','+faststart',o],stdin=subprocess.PIPE)
        for i in range(int(D*30)): x.stdin.write(J(i/30))
        x.stdin.close();
        if x.wait()==0: subprocess.run(['mv',o,f'out/{ID}.mp4']);print('ok',ID,round(D,1),'s en',round(time.time()-t0),'s')
finally: sv.kill()
