import re,glob,json,unicodedata,html,sys,datetime
TODAY=sys.argv[1] if len(sys.argv)>1 else datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).strftime('%Y-%m-%d')
MESES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
def slugify(t):
    t=unicodedata.normalize('NFD',t.lower());t=re.sub(r'[̀-ͯ]','',t)
    return re.sub(r'[^a-z0-9]+','-',t).strip('-')[:60]
def inl(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    return s
arts={}
for f in sorted(glob.glob('tools/content/*.txt')):
    cur=None
    for line in open(f,encoding='utf-8').read().split('\n'):
        if line.startswith('=== '):
            cur=line[4:].strip();arts[cur]=[];continue
        if cur and line.strip(): arts[cur].append(line)
qmeta={}
for f in sorted(glob.glob('tools/queue/*.txt')):
    cur=None
    for line in open(f,encoding='utf-8').read().split('\n'):
        if line.startswith('=== '):
            cur=line[4:].strip();sl=slugify(cur);arts[sl]=[];qmeta[sl]=[cur];continue
        if cur and line.startswith('% '):
            qmeta[sl]+=line[2:].split();continue
        if cur and line.strip(): arts[sl].append(line)
src=open('src/index.html',encoding='utf-8').read()
m=re.search(r"var RAW=\[(.*?)\];\nfunction slugify",src,re.S)
raw=re.findall(r"'(\d\d/\d\d\|[^']*)'",m.group(1))
titles={}
for r in raw:
    p=r.split('|');titles[slugify(p[3])]=(p[1],p[3])
newrows=[]
for sl,(title,tema_,dt_,est_) in qmeta.items():
    if dt_>TODAY or sl in titles: 
        if dt_>TODAY: arts.pop(sl,None)
        continue
    y,mo,d=dt_.split('-');newrows.append("'%s/%s|%s|%s|%s'"%(d,mo,tema_,est_,title));titles[sl]=(tema_,title)
def esc_js(s): return s.replace('\\','\\\\').replace("'","\\'")
out=[];missing=[]
for slug,(tema,title) in titles.items():
    if slug.startswith('marco-civil-e-stf') or slug=='marco-civil-stf': continue
    if slug not in arts: missing.append(slug);continue
    L=arts[slug];lede='';parts=[];faq=[];ctap='';cq='';words=0;ul=False
    def closeul():
        global ul
    html_=[];inul=False
    for l in L:
        if l.startswith('> '): lede=inl(l[2:]);words+=len(l.split());continue
        if l.startswith('## '):
            if inul: html_.append('</ul>');inul=False
            html_.append('<h2>'+inl(l[3:])+'</h2>');continue
        if l.startswith('- '):
            if not inul: html_.append('<ul>');inul=True
            html_.append('<li>'+inl(l[2:])+'</li>');words+=len(l.split());continue
        if l.startswith('? '): faq.append([inl(l[2:]),'']);continue
        if l.startswith('! '): faq[-1][1]=inl(l[2:]);continue
        if l.startswith('~ '): ctap=inl(l[2:]);continue
        if l.startswith('@ '): cq=inl(l[2:]);continue
        if inul: html_.append('</ul>');inul=False
        html_.append('<p>'+inl(l)+'</p>');words+=len(l.split())
    if inul: html_.append('</ul>')
    for q,a in faq: words+=len((q+a).split())
    body=''.join(html_)
    if faq: body+='<h2>Perguntas frequentes</h2><div class="faq">'+''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in faq)+'</div>'
    h2='Antes de registrar, entenda o seu caso' if tema=='B' else 'Antes de agir, entenda o seu caso'
    body+='<section class="pcta"><h2>%s</h2><p>%s</p><p class="q">%s</p><a class="btn btn-primary" data-go="inicio:contato" data-cta="post_contato">Fale com um especialista</a><p class="sig">RDA Advogados, desde 1987 ao lado do empresário.</p></section>'%(h2,ctap,cq)
    read=max(3,round(words/200))
    if slug in qmeta: y_,m_,d_=qmeta[slug][2].split('-');fulld='%d de %s de %s'%(int(d_),MESES[int(m_)-1],y_);isod=qmeta[slug][2]
    else: fulld='4 de dezembro de 2026';isod='2026-12-04'
    out.append("'%s':{read:%d,full:'%s',iso:'%s',lede:'%s',html:'%s'}"%(slug,read,fulld,isod,esc_js(lede),esc_js(body)))
if missing: print('MISSING',missing);sys.exit(1)
extra=[s for s in arts if s not in titles];print('extra',extra)
add="Object.assign(BODY,{\n"+",\n".join(out)+"\n});\n"
marker="/* ===== UTIL ===== */"
src=re.sub(r"Object\.assign\(BODY,\{.*?\}\);\n",'',src,flags=re.S)
src=src.replace(marker,add+marker,1)
if newrows:
    raw_block=m.group(1);nb=raw_block.rstrip().rstrip(',')+',\n'+',\n'.join(newrows)+'\n'
    src=src.replace(raw_block,nb,1)
open('src/index.html','w',encoding='utf-8').write(src)
print(len(out),'artigos injetados')
