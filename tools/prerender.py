import http.server,socketserver,threading,os,re,json,sys
from playwright.sync_api import sync_playwright
ROOT=''+os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+''; os.chdir(ROOT)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        path=self.path.split('?')[0]
        if not os.path.splitext(path)[1] and not path.startswith('/linktree'):
            data=open(ROOT+'/src/index.html','rb').read()
            self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data); return
        return super().do_GET()
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.TCPServer(('127.0.0.1',8791),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
base='http://127.0.0.1:8791'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':900}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto(base+'/'); pg.wait_for_timeout(700)
    keys=pg.evaluate("[...['inicio','blog','sobre','por-que-rda'],...Object.keys(AD).map(s=>'area-'+s),...POSTS.filter(p=>BODY[p.slug]).map(p=>'post-'+p.slug)]")
    paths={}
    for k in keys:
        path=pg.evaluate("keyToPath(%s)"%json.dumps(k)); paths[k]=path
        pg.goto(base+path); pg.wait_for_timeout(600)
        pg.evaluate("document.querySelectorAll('img').forEach(i=>i.removeAttribute('loading'))")
        html='<!DOCTYPE html>\n'+pg.evaluate("document.documentElement.outerHTML")
        html=re.sub(r'<script[^>]*googletagmanager\.com/gtm\.js[^>]*></script>','',html)
        html=html.replace('<head>','<head>\n<base href="/">',1) if '<base ' not in html else html
        out=ROOT+('/index.html' if path=='/' else path+'index.html')
        if path!='/': os.makedirs(os.path.dirname(out),exist_ok=True)
        import re as _re; html=_re.sub(r'<script type="text/javascript" async="" src="https://www.googletagmanager.com/gtag/js[^>]*></script>','',html); open(out,'w').write(html)
    print(len(keys),'páginas',errs)
    json.dump(paths,open(''+ROOT+'/tools/paths.json','w'))
    b.close()
