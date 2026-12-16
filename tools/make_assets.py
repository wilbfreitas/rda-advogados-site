from PIL import Image, ImageDraw, ImageFont
import os
NAVY=(11,26,80)
FONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(sz,w):
    f=ImageFont.truetype(FONT,sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
mark=Image.open('img/a-branco.png').convert('RGBA')
# ---------- favicons
def icon(size,ratio):
    im=Image.new('RGBA',(size,size),NAVY+(255,))
    m=mark.copy();h=int(size*ratio);w=int(m.width*h/m.height)
    m=m.resize((w,h),Image.LANCZOS)
    im.alpha_composite(m,((size-w)//2,(size-h)//2+int(size*0.01)))
    return im
big=icon(512,0.74)
big.convert('RGB').save('icon-512.png')
icon(512,0.58).convert('RGB').save('icon-maskable-512.png')
icon(192,0.74).convert('RGB').save('icon-192.png')
icon(180,0.70).convert('RGB').save('apple-touch-icon.png')
icon(256,0.74).convert('RGB').save('favicon.png')
icon(48,0.80).save('favicon-48.png');icon(32,0.82).save('favicon-32.png')
sizes=[icon(s,0.82 if s<=32 else 0.78) for s in (16,32,48)]
sizes[2].save('favicon.ico',sizes=[(16,16),(32,32),(48,48)],append_images=sizes[:2])
# ---------- OG
W,H=1200,630
def gradient_left(img):
    ov=Image.new('RGBA',(W,H),(0,0,0,0));px=ov.load()
    for x in range(W):
        if x<W*0.38: a=255
        elif x<W*0.78:
            t=(x-W*0.38)/(W*0.40);a=int(255*(1-t)**1.6)
        else: a=0
        for y in range(H): px[x,y]=NAVY+(a,)
    img.alpha_composite(ov)
def wrap(d,text,f,maxw):
    words=text.split();lines=[];cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur);cur=w
    if cur: lines.append(cur)
    return lines
def compose(bg,fn,kicker,title,sub,pos='cover'):
    im=bg.convert('RGBA')
    gradient_left(im)
    d=ImageDraw.Draw(im)
    lg=Image.open('img/logo-negativa.png').convert('RGBA');lw=250;lh=int(lg.height*lw/lg.width)
    im.alpha_composite(lg.resize((lw,lh),Image.LANCZOS),(64,56))
    y=190
    d.text((64,y),kicker.upper(),font=font(22,600),fill=(157,176,216));y+=52
    ft=font(56,700)
    for l in wrap(d,title,ft,540): d.text((64,y),l,font=ft,fill='white');y+=70
    y+=14
    fs=font(27,400)
    for l in wrap(d,sub,fs,520): d.text((64,y),l,font=fs,fill=(201,211,234));y+=38
    d.rectangle((64,H-64,64+56,H-61),fill=(157,176,216))
    d.text((64+72,H-80),'rdaadvogados.com  ·  Fortaleza, desde 1987',font=font(21,500),fill=(201,211,234))
    im.convert('RGB').save(fn,quality=90,optimize=True)
def cover(path):
    b=Image.open(path).convert('RGB');s=max(W/b.width,H/b.height)*1.0;b=b.resize((int(b.width*s)+1,int(b.height*s)+1),Image.LANCZOS)
    x=max(0,min(b.width-W,(b.width-W)//2+(120 if b.width>W*1.4 else 0)));return b.crop((x,0,x+W,H))
# home: equipe à direita
team=Image.open('img/equipe-wide.jpg') if False else None
orig=Image.open('og.jpg') if not os.path.exists('tools/og-base.jpg') else Image.open('tools/og-base.jpg')
if not os.path.exists('tools/og-base.jpg'): orig.save('tools/og-base.jpg',quality=95)
t=orig.convert('RGB');sc=0.86;t=t.resize((int(W*sc),int(H*sc)),Image.LANCZOS)
base=Image.new('RGB',(W,H),(9,25,78));base.paste(t,(W-t.width+15,H-t.height))
compose(base,'og.jpg','Advocacia empresarial','Advocacia empresarial em Fortaleza','Sócios, tributário, marca, contas da Meta e mais. Desde 1987.')
compose(cover('img/g-tema-socios.jpg'),'og-socios.jpg','Acordo de sócios','Acordo de sócios para empresas','Saída de sócio, vesting e conflitos, explicados para o empresário.')
compose(cover('img/g-tema-meta.jpg'),'og-meta.jpg','Contas da Meta','Conta da Meta bloqueada?','Caminhos administrativos e judiciais para recuperar Instagram e anúncios.')
compose(cover('img/g-tema-marca.jpg'),'og-marca.jpg','Registro de marca','Registro de marca no INPI','Classes, prazos e proteção do nome da sua empresa.')
compose(cover('img/g-area-tributario.jpg'),'og-tributario.jpg','Direito tributário','Dívida de imposto e tributário','Prescrição, renegociação e planejamento, em linguagem direta.')
compose(cover('img/g-area-familiares.jpg'),'og-holding.jpg','Holding familiar','Holding familiar e sucessão','Quando vale a pena, quanto custa e quais as alternativas.')
compose(cover('img/escritorio.jpg'),'og-areas.jpg','Áreas de atuação','Áreas de atuação para empresas','Societário, tributário, propriedade intelectual, internacional e mais.')
compose(cover('img/escritorio-sala.jpg'),'og-blog.jpg','Blog RDA','Artigos para empresários','Sócios, marca e contas da Meta, em linguagem direta.')
