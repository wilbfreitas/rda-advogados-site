import re,os,sys,datetime
TODAY=sys.argv[1] if len(sys.argv)>1 else datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).strftime('%Y-%m-%d')
B='https://www.rdaadvogados.com'
x=open('sitemap.xml',encoding='utf-8').read()
ent=dict(re.findall(r'<loc>([^<]*)</loc><lastmod>([^<]*)</lastmod>',x))
src=open('src/index.html',encoding='utf-8').read()
iso=dict(re.findall(r"'([a-z0-9-]+)':\{read:\d+,full:'[^']*',iso:'([\d-]+)'",src))
for d in sorted(os.listdir('blog')):
    if os.path.isfile('blog/%s/index.html'%d):
        u='%s/blog/%s/'%(B,d)
        if u not in ent: ent[u]=iso.get(d,TODAY)
for u in (B+'/',B+'/blog/'): ent[u]=TODAY
out='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>\n'%(u,l) for u,l in ent.items())+'</urlset>\n'
open('sitemap.xml','w',encoding='utf-8').write(out);print(len(ent),'urls')
