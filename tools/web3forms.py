# Byter Netlify Forms mot Web3Forms (GitHub Pages). Kör: python3 tools/web3forms.py <mapp> <access_key>
import sys,os
d,key=sys.argv[1],sys.argv[2]
p=os.path.join(d,'index.html');h=open(p).read()
r=[(' method="POST" data-netlify="true" netlify-honeypot="bot-field"',''),
   ('<input type="hidden" name="form-name" value="kontakt">',''),
   ('<input type="hidden" name="form-name" value="ovningar">',''),
   ('<input name="bot-field">','<input type="checkbox" name="botcheck" tabindex="-1">'),
   ('<form name="ovningar" data-netlify="true" hidden><input name="epost"></form>',''),
   ("fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()}).then(r=>{if(!r.ok)throw 0;",
    "const fd=new FormData(f);fd.append('access_key','%s');fd.append('subject',f.matches('[data-mail]')?'Ny prenumerant: tre övningar (grupputveckling.se)':'Ny förfrågan från grupputveckling.se');fd.append('from_name','grupputveckling.se');fetch('https://api.web3forms.com/submit',{method:'POST',headers:{Accept:'application/json'},body:fd}).then(r=>r.json()).then(j=>{if(!j.success)throw 0;"%key)]
for a,b in r:
    assert a in h,a[:60]; h=h.replace(a,b)
assert 'netlify' not in h.lower()
open(p,'w').write(h)
open(os.path.join(d,'CNAME'),'w').write('grupputveckling.se\n')
open(os.path.join(d,'.nojekyll'),'w').write('')
t=os.path.join(d,'netlify.toml')
os.path.exists(t) and os.remove(t)
print('ok')
