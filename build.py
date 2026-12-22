import os, re, json, shutil, html
from content import ARTICLES

NAME = "Garam Garden"
OWNER = os.getenv("GITHUB_REPOSITORY_OWNER", "example").lower()
REPO = os.getenv("GITHUB_REPOSITORY", f"{OWNER}/{OWNER}.github.io")
SITE = f"https://{OWNER}.github.io"
GA_ID = ""      # Google Analytics 4 ID, e.g. G-XXXXXXX
GSC_TOKEN = ""  # Search Console "HTML tag" content value
OUT = "public"
e = html.escape
slug = lambda s: s.lower().replace(" ", "-")

CSS = """*{box-sizing:border-box}body{margin:0;font:18px/1.7 system-ui,sans-serif;color:#17261d;background:#fff}
.w{max-width:44rem;margin:auto;padding:0 1.2rem}a{color:#176b3a}a:focus-visible,input:focus-visible{outline:3px solid #e2a400}
header{border-bottom:4px solid #176b3a}nav{display:flex;flex-wrap:wrap;gap:1rem;padding-top:.8rem;padding-bottom:.8rem}nav a{text-decoration:none}nav .logo{font:700 1.3rem Georgia,serif;margin-right:auto}
h1,h2,h3{font-family:Georgia,serif;line-height:1.25}h1{font-size:clamp(1.9rem,6vw,2.6rem)}li{margin:.3rem 0}.list{list-style:none;padding:0}.list li{border-top:1px solid #d9e5dc;padding:1rem 0}
input{width:100%;font:inherit;padding:.6rem;border:1px solid #789}.crumb,small{font-size:.85rem}footer{margin-top:3rem;border-top:1px solid #d9e5dc;padding:1rem 0}"""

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
page("/", f"{NAME}: Home Gardening in Hot Climates", "Practical guides to growing vegetables and herbs on balconies and rooftops in hot weather.",
     "<h1>Grow food on a hot balcony or rooftop</h1><p>Plain guides to pots, soil, water and crops for warm climates like Pakistan's.</p><h2>Guides</h2>"+listing(ARTICLES)+catlinks)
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
"about":("About",f"<p>{NAME} publishes beginner guides to growing food in containers in hot climates. It is also a learning project for practising search engine optimisation.</p><p>Gardening conditions vary, so check local advice before acting.</p>"),
"contact":("Contact",f'<p>Send a question or correction by <a href="https://github.com/{REPO}/issues/new">opening a message on GitHub</a>. You need a free GitHub account, and messages are public, so leave out private details.</p>'),
"privacy":("Privacy Policy",'<p>This site has no accounts or comment forms. It is hosted on GitHub Pages, and GitHub may log visitor IP addresses for security. Messages you send through GitHub are public and covered by GitHub\'s privacy statement.</p>'+('<p>We use Google Analytics, which sets cookies to measure visits. You can block cookies in your browser.</p>' if GA_ID else '<p>This site does not currently run analytics.</p>')),
"terms":("Terms and Conditions","<p>Content is general information, provided without any guarantee of results. You are responsible for how you use it, including balcony load safety. Do not republish articles without permission. External sites have their own terms.</p>"),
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
