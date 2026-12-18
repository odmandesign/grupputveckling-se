import re, shutil, os, json
from PIL import Image
S='/home/claude/m16'; O='/home/claude/live'
shutil.rmtree(O,ignore_errors=True); os.makedirs(O)
h=open(S+'/index.html').read()
URL='https://grupputveckling.se/'
T='Grupputveckling.se – Workshops som gör er grupp trygg och effektiv'
D='Workshops i grupputveckling med improvisation som metod. Gruppen lär känna varandra på riktigt, löser problem snabbare och stannar kvar längre. Boka ett gratis samtal.'
h=re.sub(r'<title>.*?</title>',f'<title>{T}</title>',h,1)
h=re.sub(r'<meta name="claude:search"[^>]*>\s*','',h)
ld={"@context":"https://schema.org","@type":"ProfessionalService","name":"Grupputveckling.se","url":URL,"telephone":"+46729112331","areaServed":"SE","description":D,"image":URL+"og.jpg"}
head=f'''<meta name="description" content="{D}">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/marks/swirl.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:locale" content="sv_SE">
<meta property="og:site_name" content="Grupputveckling.se">
<meta property="og:title" content="{T}"><meta property="og:description" content="{D}">
<meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
'''
h=h.replace('<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1">\n'+head,1)
# kontaktformulär -> Netlify Forms
h=h.replace('<form class="c-b card f rv" style="grid-column:7/13;--i:1" data-form>',
 '<form class="c-b card f rv" style="grid-column:7/13;--i:1" data-form name="kontakt" method="POST" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="kontakt"><p hidden><label>Lämna tomt<input name="bot-field"></label></p>',1)
for a,b in [('<input autocomplete="name">','<input name="namn" autocomplete="name" required>'),
 ('<input autocomplete="organization">','<input name="organisation" autocomplete="organization">'),
 ('<input type="email" autocomplete="email">','<input name="epost" type="email" autocomplete="email" required>'),
 ('<input type="tel" autocomplete="tel">','<input name="telefon" type="tel" autocomplete="tel">'),
 ('<label>Gruppens storlek<select>','<label>Gruppens storlek<select name="storlek">'),
 ('<textarea rows="3"></textarea>','<textarea name="om" rows="3"></textarea>')]:
    assert a in h,a; h=h.replace(a,b,1)
a='<input id="qm" type="email" placeholder="din@epost.se" autocomplete="email">'
assert a in h; h=h.replace(a,'<input type="hidden" name="form-name" value="ovningar"><input id="qm" name="epost" type="email" placeholder="din@epost.se" autocomplete="email" required>',1)
h=h.replace('<form class="mail" data-mail>','<form class="mail" data-mail name="ovningar" method="POST">',1)
# statisk kopia så Netlify hittar JS-formuläret
h=h.replace('</body>','<form name="ovningar" data-netlify="true" hidden><input name="epost"></form>\n</body>',1)
old="document.addEventListener('submit',e=>{e.preventDefault();const ok=e.target.matches('[data-mail]')?e.target.nextElementSibling:e.target.querySelector('.ok');ok.textContent='Tack! (Utkast, inget skickas än.)'});"
assert old in h
new="""document.addEventListener('submit',e=>{e.preventDefault();const f=e.target,ok=f.matches('[data-mail]')?f.nextElementSibling:f.querySelector('.ok'),b=f.querySelector('[type=submit]');b&&(b.disabled=true);fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()}).then(r=>{if(!r.ok)throw 0;f.matches('[data-mail]')?ok.innerHTML='Tack! <a href="/tre-ovningar.pdf" download style="text-decoration:underline;font-weight:600">Ladda ner övningarna (PDF)</a>':ok.textContent='Tack! Vi hör av oss inom kort.';f.reset()}).catch(()=>{ok.textContent='Något gick fel. Ring oss på 0729-112 331.'}).finally(()=>{b&&(b.disabled=false)})});"""
h=h.replace(old,new,1)
open(O+'/index.html','w').write(h)
# tillgångar som faktiskt används
for d in ['logos','marks','img/team']: shutil.copytree(f'{S}/{d}',f'{O}/{d}')
os.makedirs(O+'/img/g')
for f in os.listdir(S+'/img/g'):
    if f.split('.')[0] in h:
        im=Image.open(f'{S}/img/g/{f}').convert('RGB'); im.thumbnail((1400,1400)); im.save(f'{O}/img/g/{f}',quality=82,optimize=True,progressive=True)
# delningsbild
im=Image.open(S+'/img/g/hero-par.jpg').convert('RGB');W,H=im.size;ch=int(W*630/1200);y=int(H*.13)
im.crop((0,y,W,y+ch)).resize((1200,630),Image.LANCZOS).save(O+'/og.jpg',quality=85)
shutil.copy('/home/claude/pdf/ovningar.pdf',O+'/tre-ovningar.pdf')
open(O+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n')
open(O+'/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}</loc></url></urlset>\n')
open(O+'/netlify.toml','w').write('[[headers]]\n  for = "/img/*"\n  [headers.values]\n    Cache-Control = "public, max-age=604800"\n')
print(sorted(os.listdir(O+'/img/g')))
