# python3 mov.py SHOT WIDTH SS OUTDIR t0 t1 fps [part/parts]   -> frames as jpg
import sys,time,threading,http.server,functools,base64,os
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sh,w,ss,out,t0,t1,fps=sys.argv[1:8]; part=sys.argv[8] if len(sys.argv)>8 else '0/1'; a,b=map(int,part.split('/')); os.makedirs(out,exist_ok=True)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/city')); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=vulkan','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox','--disable-gpu-watchdog','--proxy-server=direct://','--proxy-bypass-list=*'])
    g=br.new_page(viewport={'width':400,'height':700}); L=[]; g.on('console',lambda m:L.append(m.text)); g.on('pageerror',lambda e:L.append('ERR '+str(e))); s=time.time(); g.goto(f'http://127.0.0.1:{port}/move.html?shot={sh}&w={w}&ss={ss}')
    try: g.wait_for_function('window.__ready===true',timeout=300000)
    except Exception as e: print('not ready',str(e)[:100]); print('\n'.join(x[:300] for x in L[:14])); sys.exit(1)
    print('ready',round(time.time()-s,1),[x[:420] for x in L if 'GPU stall' not in x and '404' not in x][:3],flush=True); n=int(round((float(t1)-float(t0))*float(fps))); s=time.time(); k=0
    for i in range(a,max(n,1),b):
        f=f'{out}/{i:04d}.jpg'
        if os.path.exists(f): continue
        u=g.evaluate('t=>window.frame(t)',float(t0)+i/float(fps)); open(f+'.part','wb').write(base64.b64decode(u.split(',')[1])); os.replace(f+'.part',f); k+=1
        if k in (1,2,5) or k%20==0: print(part,k,'frames',round((time.time()-s)/k,2),'s each',flush=True)
    er=[x[:300] for x in L if 'ERR' in x or 'rror' in x]; print('done',k,er[:3]); br.close()
