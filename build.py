import os, re, json, shutil, html
from content import ARTICLES

NAME = "Root & Rooftop"
OWNER = os.getenv("GITHUB_REPOSITORY_OWNER", "example").lower()
REPO = os.getenv("GITHUB_REPOSITORY", f"{OWNER}/{OWNER}.github.io")
SITE = f"https://{OWNER}.github.io"
GA_ID = ""      # Google Analytics 4 ID, e.g. G-XXXXXXX
GSC_TOKEN = ""  # Search Console "HTML tag" content value
OUT = "public"
e = html.escape
slug = lambda s: s.lower().replace(" ", "-")

CSS = """
:root {
  --green: #173f32;
  --green2: #2e654b;
  --cream: #f7f5ed;
  --paper: #fffefa;
  --ink: #26352d;
  --muted: #69766d;
  --line: #e2e8df;
  --clay: #b97855;
  --sage: #e3ebdf;
}

* { box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
  margin: 0;
  background: var(--cream);
  color: var(--ink);
  font: 16px/1.7 Inter, system-ui, sans-serif;
}

a {
  color: var(--green2);
  text-underline-offset: 4px;
}

a:hover { color: var(--clay); }

.w {
  width: min(1120px, calc(100% - 40px));
  margin: auto;
}

header {
  background: var(--paper);
  border-bottom: 1px solid var(--line);
}

nav {
  min-height: 80px;
  display: flex;
  align-items: center;
  gap: 26px;
}

nav a {
  text-decoration: none;
  font-weight: 600;
}

nav .logo {
  font: bold 1.3rem Georgia, serif;
  color: var(--green);
  margin-right: auto;
}

h1, h2, h3 {
  font-family: Georgia, serif;
  color: var(--green);
  line-height: 1.2;
}

h1 { font-size: clamp(38px, 5vw, 64px); }

input {
  width: 100%;
  padding: 14px;
  font: inherit;
  border: 1px solid var(--line);
  border-radius: 10px;
}

.list {
  list-style: none;
  padding: 0;
}

.list li {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 22px;
  margin: 15px 0;
}

footer {
  margin-top: 4rem;
  background: var(--green);
  color: white;
  padding: 35px 0;
}

footer a { color: white; }

@media(max-width: 700px) {
  .w { width: calc(100% - 30px); }
  nav { flex-wrap: wrap; padding: 15px 0; }
  nav a { font-size: 13px; }
  h1 { font-size: 38px; }
}
"""

pages = []
def page(path, title, desc, body, crumbs=(), schema=(), index=True):
    url = SITE + path
    data = [{"@context":"https://schema.org","@type":"Organization","name":NAME,"url":SITE+"/"}, *schema]
    trail = ""
    if crumbs:
        items = [("Home","/"), *crumbs]
        trail = '<p class="crumb">' + " / ".join(f'<a href="{u}">{e(n)}</a>' for n,u in items[:-1]) + f" / {e(items[-1][0])}</p>"
        data.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]})
    head = f'<title>{e(title)}</title><meta name="description" content="{e(desc)}">'
    head += f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'
    head += "".join(f'<meta property="og:{k}" content="{e(v)}">' for k,v in [("title",title),("description",desc),("url",url),("type","article" if path.startswith("/blog/") and path!="/blog/" else "website"),("site_name",NAME)])
    if GSC_TOKEN: head += f'<meta name="google-site-verification" content="{GSC_TOKEN}">'
    if GA_ID: head += f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}")</script>'
    head += "".join(f'<script type="application/ld+json">{json.dumps(d)}</script>' for d in data)
    nav = "".join(f'<a href="{u}">{n}</a>' for n,u in [("Blog","/blog/"),("Search","/search/"),("About","/about/"),("Contact","/contact/")])
    out = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{head}<style>{CSS}</style></head><body><header><nav class="w"><a class="logo" href="/">{NAME}</a>{nav}</nav></header><main class="w">{trail}{body}</main><footer class="w"><a href="/privacy/">Privacy Policy</a> and <a href="/terms/">Terms and Conditions</a></footer></body></html>'
    f = OUT + (path + "index.html" if path.endswith("/") else path)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f,"w",encoding="utf-8").write(out)
    if index: pages.append(url)

def listing(arts):
    return '<ul class="list">' + "".join(f'<li><a href="/blog/{a["slug"]}/">{e(a["title"])}</a><br>{e(a["meta"])}</li>' for a in arts) + "</ul>"

shutil.rmtree(OUT, ignore_errors=True)
cats = sorted({a["cat"] for a in ARTICLES})
catlinks = "<h2>Browse by topic</h2><ul>" + "".join(f'<li><a href="/category/{slug(c)}/">{c}</a></li>' for c in cats) + "</ul>"

home = """
<section style="background:#f2f3e9;padding:65px 25px;border-radius:0 0 24px 24px;">
<div style="max-width:1050px;margin:auto;display:flex;flex-wrap:wrap;align-items:center;gap:35px;">
<div style="flex:1;min-width:270px;">
<p style="color:#39704e;font-weight:bold;letter-spacing:3px;font-size:12px;">GROW NATURALLY | LIVE GREENER</p>
<h1 style="font-size:clamp(42px,6vw,65px);margin:15px 0;">Your little space. Your green world.</h1>
<p style="font-size:18px;color:#647269;">Discover simple ways to grow fresh vegetables, herbs and beautiful plants on your balcony, rooftop or at home.</p>
<a href="/blog/" style="display:inline-block;background:#173f32;color:white;padding:13px 25px;border-radius:30px;text-decoration:none;font-weight:bold;margin-top:15px;">Explore Our Guides</a>
<a href="/about/" style="display:inline-block;margin-left:12px;text-decoration:none;font-weight:bold;">Our Story</a>
</div>
<div style="flex:1;min-width:270px;background:#dce8d7;border-radius:25px;min-height:330px;display:flex;align-items:center;justify-content:center;">
<div style="text-align:center;font-size:100px;">
<p style="font-size:28px;font-weight:bold;color:#173f32;">Green Space</p>
<p style="font:italic 20px Georgia;color:#173f32;">Grow where you live.</p>
</div>
</div>
</div>
</section>

<section style="max-width:1050px;margin:65px auto;padding:0 20px;">
<p style="color:#39704e;font-weight:bold;letter-spacing:2px;">WELCOME TO ROOT & ROOFTOP</p>
<h2 style="font-size:38px;">Make Every Space a Growing Space</h2>
<p style="color:#69766d;max-width:650px;">Gardening doesn't require a huge backyard. With the right knowledge, even a small balcony can become a productive green space.</p>
</section>

<section style="max-width:1050px;margin:65px auto;padding:0 20px;">
<h2 style="font-size:35px;">Explore Our Gardening Guides</h2>
<p style="color:#69766d;">Practical advice to help you grow with confidence.</p>
""" + listing(ARTICLES) + """
</section>

<section style="background:#173f32;color:white;padding:45px 25px;text-align:center;margin-top:60px;">
<h2 style="color:white;font-size:35px;">Ready to Grow Something Green?</h2>
<p>Start your gardening journey with simple, practical guides.</p>
<a href="/blog/" style="display:inline-block;background:#f2f3e9;color:#173f32;padding:13px 25px;border-radius:30px;text-decoration:none;font-weight:bold;">Start Exploring →</a>
</section>
"""

page("/", f"{NAME} | Balcony & Rooftop Gardening", "Practical guides to growing vegetables and herbs on balconies and rooftops in hot weather.", home)

page("/blog/", f"Gardening Blog | {NAME}", "All container gardening, vegetable and plant care guides.", "<h1>Blog</h1>"+listing(ARTICLES)+catlinks, [("Blog","/blog/")])
for c in cats:
    p = f"/category/{slug(c)}/"
    page(p, f"{c} Guides | {NAME}", f"{c} articles for gardeners in hot climates.", f"<h1>{c}</h1>"+listing([a for a in ARTICLES if a["cat"]==c]), [("Blog","/blog/"),(c,p)])
for a in ARTICLES:
    p = f'/blog/{a["slug"]}/'
    art = f'<svg viewBox="0 0 600 140" width="100%" role="img" aria-label="Seedlings growing in three terracotta pots"><g fill="#a4512f"><path d="M80 80h80l-12 55H92zM260 80h80l-12 55h-56zM440 80h80l-12 55h-56z"/></g><g stroke="#176b3a" stroke-width="7" fill="none"><path d="M120 80V35q-30-5-35-25 30 0 35 25q10-25 38-22-8 25-38 22M300 80V35q-30-5-35-25 30 0 35 25q10-25 38-22-8 25-38 22M480 80V35q-30-5-35-25 30 0 35 25q10-25 38-22-8 25-38 22"/></g></svg>'
    schema = {"@context":"https://schema.org","@type":"Article","headline":a["title"],"description":a["meta"],"datePublished":a["date"],"author":{"@type":"Organization","name":NAME},"mainEntityOfPage":SITE+p}
    page(p, f'{a["title"]} | {NAME}', a["meta"], f'<article><h1>{a["title"]}</h1><small>Published {a["date"]}</small>{art}{a["body"]}</article>', [("Blog","/blog/"),(a["title"],p)], [schema])

static = {
"about":("About",f"<p>Welcome to {NAME}, a space dedicated to making gardening simple, practical and enjoyable for everyone. We believe you don't need a large garden to grow something beautiful. A balcony, rooftop or even a small corner of your home can become a green space.</p><p>Here, you'll find helpful guides on growing vegetables, herbs and plants, choosing the right containers, improving soil and caring for plants in different weather conditions.</p><p>Our goal is to help beginners learn, experiment and grow with confidence, one plant at a time.</p>"),
"contact":("Contact",f'<p>We would love to hear from you! Whether you have a gardening question, a suggestion, feedback or an idea for our website, feel free to get in touch.</p><p>For questions or corrections, you can <a href="https://github.com/{REPO}/issues/new">contact us through GitHub</a>. Please avoid sharing private or sensitive information in public messages.</p>'),
"privacy":("Privacy Policy",'<p>Your privacy matters to us. This website does not offer user accounts or comment forms. It is hosted on GitHub Pages, which may collect technical information such as visitor IP addresses for security and service operation.</p>'+('<p>We use Google Analytics to understand website traffic and improve our content. Analytics may use cookies. You can manage cookies through your browser settings.</p>' if GA_ID else '<p>We do not currently use Google Analytics or other analytics tracking tools.</p>')),
"terms":("Terms and Conditions","<p>The information on Root & Rooftop is provided for general educational purposes. Gardening results may vary depending on climate, location, soil and growing conditions. We cannot guarantee specific results.</p><p>Always consider safety before gardening, especially when working on balconies and rooftops. Please do not republish our articles without permission. External websites are governed by their own terms and policies.</p>"),
}
for s,(t,b) in static.items():
    page(f"/{s}/", f"{t} | {NAME}", f"{t} for {NAME}, a hot-climate home gardening guide.", f"<h1>{t}</h1>{b}", [(t,f"/{s}/")])

index = [{"t":a["title"],"u":f'/blog/{a["slug"]}/',"x":re.sub("<[^>]+>"," ",a["body"]).lower()+" "+a["title"].lower()} for a in ARTICLES]
page("/search/", f"Search | {NAME}", "Search the gardening guides.", """<h1>Search</h1><label for="q">Search guides</label><input id="q" type="search"><ul id="r" class="list" aria-live="polite"></ul>
<script>fetch('/search.json').then(r=>r.json()).then(d=>{const q=document.getElementById('q'),r=document.getElementById('r');q.oninput=()=>{const v=q.value.trim().toLowerCase();r.replaceChildren();if(!v)return;const m=d.filter(a=>a.x.includes(v));(m.length?m:[{t:'No matches. Try a shorter word.'}]).forEach(a=>{const li=document.createElement('li'),n=document.createElement(a.u?'a':'span');n.textContent=a.t;if(a.u)n.href=a.u;li.append(n);r.append(li)})}})</script>""", index=False)
json.dump(index, open(f"{OUT}/search.json","w"))
page("/404.html", f"Page not found | {NAME}", "Page not found.", '<h1>Page not found</h1><p><a href="/search/">Search the guides</a> or <a href="/">go to the homepage</a>.</p>', index=False)
open(f"{OUT}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc></url>" for u in pages)+"</urlset>")
open(f"{OUT}/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
if os.path.isdir("static"): shutil.copytree("static", OUT, dirs_exist_ok=True)
print(len(pages), "indexable pages built for", SITE)
