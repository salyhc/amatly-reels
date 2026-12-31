# python3 shot.py scene width supersample out.jpg [key=value ...]
import sys,time,threading,http.server,functools,base64,io,os
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def main(jobs):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/city')); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=vulkan','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox','--disable-gpu-watchdog','--proxy-server=direct://','--proxy-bypass-list=*'])
        for s,w,ss,o in jobs:
            t=time.time(); g=b.new_page(viewport={'width':400,'height':700}); L=[]; g.on('console',lambda m:L.append(m.text)); g.on('pageerror',lambda e:L.append('ERR '+str(e))); g.goto(f'http://127.0.0.1:{port}/page.html?s={s}&w={w}&ss={ss}')
            try: g.wait_for_function('window.__done===true',timeout=560000)
            except Exception as e: print('no picture:',str(e)[:80]); print('\n'.join(L[:12])); continue
            u=g.evaluate("()=>document.getElementById('c').toDataURL('image/png')"); d=base64.b64decode(u.split(',')[1])
            from PIL import Image
            im=Image.open(io.BytesIO(d)).convert('RGB'); im.save(o,quality=95,subsampling=0); print(s,im.size,g.evaluate('window.__info'),round(time.time()-t,1),'s',[x for x in L if 'GPU stall' not in x][:4]); g.close()
        b.close()
a=sys.argv[1:]; main([(a[i],a[i+1],a[i+2],a[i+3]) for i in range(0,len(a),4)])
