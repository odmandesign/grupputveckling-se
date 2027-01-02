#!/usr/bin/env python3
"""Bygger undersidorna, strukturerad data, sitemap.xml och llms.txt.

    python3 tools/bygg.py

index.html är mallen: undersidorna får samma stilar, meny och sidfot därifrån, och den
strukturerade datan läses från sidans synliga text. Kör skriptet när index.html eller
tools/sidor.py har ändrats, så att allt hänger ihop.
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from sidor import PUBLICERAD, SIDOR, UPPDATERAD  # noqa: E402

# False = undersidorna går att öppna via adressen men är noindex, saknar länkar från
# startsidan och räknas inte i statistiken. True = publicerade på riktigt.
PUBLICERA_SIDOR = True

URL = "https://grupputveckling.se/"
ORG = URL + "#organisation"
# Saklig beskrivning av företaget för strukturerad data och llms.txt. Sökbeskrivningen i index.html är säljande och passar inte där.
OM_OSS = "Workshops i grupputveckling med improvisation som metod. Gruppen lär känna varandra på riktigt, löser problem snabbare och stannar kvar längre. Från 2 timmar till heldag, med uppföljning efter fyra månader."
FOOT_START, FOOT_END = "<!-- undersidor -->", "<!-- /undersidor -->"
FORETAG = '<div><p class="ft-h">Företaget</p>'


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s.replace("&shy;", "")))).strip().replace(" .", ".").replace(" ,", ",")


def block(src, start, end):
    i = src.index(start)
    return src[i:src.index(end, i) + len(end)]


def ld(graph):
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{data}</script>'


def faq_ld(pairs, url):
    return {"@type": "FAQPage", "@id": url + "#fragor", "inLanguage": "sv-SE", "mainEntity": [
        {"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in pairs]}


def workshops(h):
    """Workshopparna skrivs bara i index.html. Undersidor hämtar dem med [[workshops]]."""
    return [(n, d, re.findall(r"<li>(.*?)</li>", ul)) for n, d, ul in
            re.findall(r"<h3>(.*?)</h3><p>(.*?)</p><ul>(.*?)</ul>", block(h, "data-workshops>", "</section>"), re.S)]


def workshop_text(d, li):
    """Kortets text och punkter som löptext."""
    rad = ", ".join(x[0].lower() + x[1:] for x in li) + "."
    return f"{d} {rad if d.endswith(':') else rad[0].upper() + rad[1:]}"


def workshop_lista(h):
    return "<ul>" + "".join(f"<li><h3>{n}</h3><p>{workshop_text(d, li)}</p></li>" for n, d, li in workshops(h)) + "</ul>"


def index_ld(h):
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h)[1])
    title = text(re.search(r"<title>(.*?)</title>", h)[1])
    team = re.findall(r'<img src="(img/team/[^"]+)"[^>]*>.*?<h3>(.*?)</h3><p>(.*?)</p>', block(h, "data-team>", "</section>"), re.S)
    offers = re.findall(r"<h3>(.*?)</h3><p>(.*?)</p>", block(h, "data-offer>", "</section>"), re.S)
    faq = re.findall(r"<summary>(.*?)<span.*?</summary><div class=\"ans\"><p>(.*?)</p>", block(h, "data-faq>", "</section>"), re.S)
    shops = workshops(h)
    assert team and offers and faq and shops, "Hittar inte team, workshops, upplägg eller frågor i index.html"
    return [
        {"@type": "Organization", "@id": ORG, "name": "Grupputveckling.se", "legalName": "Artevo AB", "url": URL,
         "description": OM_OSS, "email": "hej@grupputveckling.se", "telephone": "+46729112331",
         "logo": URL + "marks/swirl.svg", "image": URL + "og.jpg",
         "identifier": {"@type": "PropertyValue", "name": "Organisationsnummer", "value": "559399-2497"},
         "address": {"@type": "PostalAddress", "addressCountry": "SE"},
         "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "telephone": "+46729112331",
                          "email": "hej@grupputveckling.se", "areaServed": "SE", "availableLanguage": "sv"},
         "knowsAbout": ["Grupputveckling", "Teambuilding", "Teamutveckling", "Psykologisk trygghet", "Improvisation"],
         "employee": [{"@type": "Person", "name": text(n), "description": text(d), "image": URL + i} for i, n, d in team]},
        {"@type": "WebSite", "@id": URL + "#webbplats", "url": URL, "name": "Grupputveckling.se", "inLanguage": "sv-SE", "publisher": {"@id": ORG}},
        {"@type": "WebPage", "@id": URL, "url": URL, "name": title, "description": desc, "inLanguage": "sv-SE",
         "isPartOf": {"@id": URL + "#webbplats"}, "about": {"@id": ORG}},
        *[{"@type": "Service", "name": text(n), "description": text(d), "serviceType": "Grupputveckling",
           "provider": {"@id": ORG}, "areaServed": {"@type": "Country", "name": "Sverige"},
           "audience": {"@type": "BusinessAudience", "name": "Arbetsgrupper i företag och offentlig sektor"}} for n, d in [*((n, workshop_text(d, li)) for n, d, li in shops), *offers]],
        faq_ld(faq, URL),
    ]


# Rubrikstorlekar får inte sättas här. De kommer från rubrikstandarden i index.html (:root).
CSS = """<style>/* Undersidor: läsbar text, samma tokens som startsidan */
.art{padding-top:var(--s7);padding-bottom:0}.art h1{max-width:16ch}
.art .ph img{aspect-ratio:4/3}
.crumb{font-size:var(--t-s);line-height:var(--l-s);margin-bottom:var(--s5)}
.txt{max-width:46rem}
.art+.band{padding-top:var(--s8)}.txt section+section{margin-top:var(--s8)}.txt h3{margin-top:var(--s6)}
.txt ul,.txt ol{margin:0 0 var(--s4);padding-left:var(--s5);max-width:60ch}.txt li{margin-bottom:var(--s2)}.txt li:has(>h3){margin-bottom:var(--s5)}.txt li>:is(h3,p){margin-top:0}.txt li>p{margin-bottom:0}.txt li:has(>h3)::marker{font:700 var(--t3)/var(--l3) Inter,IF,sans-serif}
.txt a,.crumb a{text-underline-offset:.2em}
.tbl{margin:0 0 var(--s5)}
.tbl table{border-collapse:collapse;width:100%;font-size:var(--t-m);line-height:var(--l-m)}
.tbl :is(th,td){text-align:left;vertical-align:baseline;padding:var(--s3) var(--s4) var(--s3) 0;border-bottom:1px solid color-mix(in srgb,var(--ink) 18%,transparent)}
.tbl thead th{font-size:var(--t-s);line-height:var(--l-s);font-weight:400;color:color-mix(in srgb,var(--ink) 72%,transparent)}.tbl tbody th{font-size:var(--t-l);line-height:var(--l-l);font-weight:700}
@media(max-width:600px){.tbl thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.tbl :is(table,tbody,tr,th,td){display:block}
.tbl tr{padding:var(--s4) 0;border-bottom:1px solid color-mix(in srgb,var(--ink) 18%,transparent)}.tbl :is(th,td){border:0;padding:0 0 var(--s2)}.tbl th::first-letter{text-transform:uppercase}.tbl td::before{content:attr(data-l);display:block;font-size:var(--t-s);line-height:var(--l-s);color:color-mix(in srgb,var(--ink) 72%,transparent)}}
.txt .btn{margin-top:var(--s4)}.txt .faq{margin-bottom:var(--s5)}
</style>"""


assert not re.search(r"\bh[1-3]\b[^{}]*\{[^}]*(font-size|line-height)", CSS), "Rubrikstorlek satt per sida: använd standarden i index.html"


def tabell(m):
    """Kolumnrubriken läggs på varje cell, så att tabellen kan staplas på mobil."""
    rub = [text(x).rstrip("?") for x in re.findall(r'<th scope="col">(.*?)</th>', m[0])]
    def rad(tr):
        it = iter(rub[1:])
        return re.sub("<td>", lambda _: f'<td data-l="{html.escape(next(it))}">', tr[0])
    return re.sub(r"<tr>.*?</tr>", rad, m[0], flags=re.S)


def footer_col(slug=None):
    links = "".join(f'<a href="/{s["slug"]}/"{" aria-current=\"page\"" if s["slug"] == slug else ""}>{s["namn"]}</a>' for s in SIDOR)
    return f'{FOOT_START}<div><p class="ft-h">Läs mer</p>{links}</div>{FOOT_END}'


def subpage(h, s):
    url = f'{URL}{s["slug"]}/'
    absol = lambda x: re.sub(r'(href|src)="(?=(?:img|marks|logos|fonts)/)', r'\1="/', re.sub(r'href="#(?!")', 'href="/#', x)).replace('href="/#top"', 'href="/"')
    head = h[:h.index("</head>")]
    styles = "\n".join(re.findall(r"<style.*?</style>", head, re.S)[1:]).replace("url(fonts/", "url(/fonts/").replace("url(marks/", "url(/marks/")
    umami = re.search(r'<script defer src="https://cloud\.umami\.is.*?</script>', head)[0]
    if not PUBLICERA_SIDOR:
        umami = re.sub(r'data-domains="[^"]*"', 'data-domains="none.invalid"', umami)
    gtrack = re.search(r"<script>window\.gtrack=.*?</script>", head)[0]
    header = absol(block(h, '<header class="nav">', "</header>"))
    foot = re.sub(re.escape(FOOT_START) + ".*?" + re.escape(FOOT_END), "", absol(block(h, '<footer class="foot">', "</footer>")), flags=re.S)
    foot = foot.replace(FORETAG, footer_col(s["slug"]) + FORETAG, 1)
    menu = block(h, "const bg=$('.burger')", "{passive:true});")
    word = block(h, "<script>/* Ordbilden i footern", "</script>")
    chev = '<span class="chev" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M3 6l5 5 5-5"/></svg></span>'
    faq = "\n".join(f'<details><summary>{q}{chev}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in s["faq"])
    delar = "\n".join(f"<section>\n<h2>{r}</h2>{t}\n</section>" for r, t in s["delar"])
    delar = delar.replace("[[workshops]]", workshop_lista(h))
    delar = re.sub(r"<table>.*?</table>", tabell, delar, flags=re.S)
    bild, alt = s["bild"]
    graph = [
        {"@type": "Article", "@id": url + "#artikel", "headline": s["h1"], "description": s["desc"], "inLanguage": "sv-SE",
         "image": URL + bild, "datePublished": PUBLICERAD, "dateModified": UPPDATERAD, "mainEntityOfPage": url,
         "author": {"@id": ORG}, "publisher": {"@id": ORG}},
        {"@type": "Organization", "@id": ORG, "name": "Grupputveckling.se", "legalName": "Artevo AB", "url": URL, "logo": URL + "marks/swirl.svg"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Start", "item": URL},
            {"@type": "ListItem", "position": 2, "name": s["namn"], "item": url}]},
        faq_ld(s["faq"], url),
    ]
    e = html.escape
    robots = "" if PUBLICERA_SIDOR else '<meta name="robots" content="noindex">\n'
    y, m, d = UPPDATERAD.split("-")
    datum = f'{int(d)} {"januari februari mars april maj juni juli augusti september oktober november december".split()[int(m) - 1]} {y}'
    return f"""<!DOCTYPE html>
{re.search(r"<html[^>]*>", h)[0]}
<head>
<!-- Byggd av tools/bygg.py. Ändra texten i tools/sidor.py, inte här. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(s["title"])}</title>
<meta name="description" content="{e(s["desc"])}">
{robots}<link rel="canonical" href="{url}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/marks/swirl.svg" type="image/svg+xml">
<meta property="og:type" content="article"><meta property="og:locale" content="sv_SE"><meta property="og:site_name" content="Grupputveckling.se">
<meta property="og:title" content="{e(s["title"])}"><meta property="og:description" content="{e(s["desc"])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{URL}og.jpg">
<meta name="twitter:card" content="summary_large_image">
{ld(graph)}
<link rel="preload" as="font" type="font/woff2" href="/fonts/inter-latin.woff2" crossorigin>
{gtrack}
{styles}
{CSS}
{umami}
</head>
<body>
{header}
<main id="top">
<article>
<div class="band art"><div class="in">
<nav class="crumb" aria-label="Brödsmulor"><a href="/">Start</a> / <span aria-current="page">{s["namn"]}</span></nav>
<div class="g"><div class="c-a"><h1>{s["h1"]}</h1>
<p class="lead">{s["lead"]}</p>
<div class="cta"><a class="btn" href="/#kontakt">Berätta om er grupp</a></div></div>
<figure class="c-b ph"><img src="/{bild}" alt="{e(alt)}"></figure></div>
</div></div>
<div class="band"><div class="in"><div class="txt">
{delar}
<section id="fragor"><h2>Vanliga frågor</h2><div class="faq">
{faq}
</div></section>
<section><h2>Vill ni prata om er grupp?</h2>
<p>Berätta kort om gruppen så hör vi av oss och bokar ett samtal på 20 minuter. Du kan också ringa <a href="tel:0729112331">0729-112 331</a>.</p>
<a class="btn" href="/#kontakt">Berätta om er grupp</a></section>
<p class="src" style="margin-top:var(--s7)">Skriven av Grupputveckling.se. Uppdaterad <time datetime="{UPPDATERAD}">{datum}</time>.</p>
</div></div></div>
</article>
</main>
{foot}
<script>
{{const $=(s,r=document)=>r.querySelector(s);
{menu}
document.querySelectorAll('.faq details').forEach(d=>d.addEventListener('toggle',()=>d.classList.toggle('is-open',d.open)));
document.addEventListener('click',e=>{{if(e.target.closest('a[href^="tel:"]'))gtrack('Telefon klick')}});
const n=$('.nav'),f=()=>n.classList.toggle('scrolled',scrollY>8);addEventListener('scroll',f,{{passive:true}});f()}}
</script>
{word}
</body>
</html>
"""


def main():
    p = ROOT / "index.html"
    h = p.read_text(encoding="utf-8")
    h = re.sub(re.escape(FOOT_START) + ".*?" + re.escape(FOOT_END), "", h, flags=re.S)
    if PUBLICERA_SIDOR:
        assert FORETAG in h
        h = h.replace(FORETAG, footer_col() + FORETAG, 1)
    h, n = re.subn(r'<script type="application/ld\+json">.*?</script>', lambda _: ld(index_ld(h)), h, count=1, flags=re.S)
    assert n == 1
    p.write_text(h, encoding="utf-8")

    for s in SIDOR:
        d = ROOT / s["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(subpage(h, s), encoding="utf-8")

    publika = SIDOR if PUBLICERA_SIDOR else []
    urls = "".join(f"\n<url><loc>{URL}{u}</loc><lastmod>{UPPDATERAD}</lastmod></url>" for u in ["", *(s["slug"] + "/" for s in publika)])
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}\n</urlset>\n', encoding="utf-8")

    g = index_ld(h)
    rows = ["# Grupputveckling.se", "", f'> {g[0]["description"]}', "",
            "Kontakt: hej@grupputveckling.se, 0729-112 331. Företag: Artevo AB, org.nr 559399-2497.", "", "## Workshops och upplägg", ""]
    rows += [f'- {x["name"]}: {x["description"]}' for x in g if x["@type"] == "Service"]
    rows += ["", "## Sidor", "", f"- [Startsida]({URL}): workshops, team, vanliga frågor och kontakt"]
    rows += [f'- [{s["namn"]}]({URL}{s["slug"]}/): {s["desc"]}' for s in publika]
    rows += ["", "## Vanliga frågor", ""] + [f'- {q["name"]} {q["acceptedAnswer"]["text"]}' for q in g[-1]["mainEntity"]]
    (ROOT / "llms.txt").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print("Klart. Undersidor:", "publicerade" if PUBLICERA_SIDOR else "testläge (noindex)")


if __name__ == "__main__":
    main()
