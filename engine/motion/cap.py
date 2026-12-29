import sys,subprocess,json
from playwright.sync_api import sync_playwright
import cv2,numpy as np
c,l,out=sys.argv[1:4]; still=len(sys.argv)>4 and sys.argv[4]=='s'; d=sys.argv[5] if len(sys.argv)>5 else ''
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'file:///home/claude/motion/m.html?c={c}&l={l}'+(f'&d={d}' if d else '')); g.wait_for_function('window.ok')
    D=g.evaluate('D'); T=sum(D); print(c,l,T,D)
    if still:
        ts=[];a=0
        for x in D: ts+=[a+x*.38,a+x*.9]; a+=x
        ts=[0]+ts[1:]
        im=[]
        for t in ts: g.evaluate(f'seek({t})'); im.append(cv2.resize(cv2.imdecode(np.frombuffer(g.screenshot(type='jpeg',quality=90),np.uint8),1),(324,576)))
        n=(len(im)+1)//2; im+= [im[0]*0]*(2*n-len(im)); cv2.imwrite(out,cv2.vconcat([cv2.hconcat(im[:n]),cv2.hconcat(im[n:])]))
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-f','lavfi','-t',str(T),'-i','anullsrc=r=48000:cl=stereo','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','15','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
        for k in range(round(T*30)): g.evaluate(f'seek({k/30})'); p.stdin.write(g.screenshot(type='jpeg',quality=93))
        p.stdin.close(); p.wait()
    b.close()
