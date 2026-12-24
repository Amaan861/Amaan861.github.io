import os, re, json, shutil
from html import escape as e
from content import ARTICLES

NAME = "Root & Rooftop"
SITE = f"https://{os.getenv('GITHUB_REPOSITORY_OWNER','amaan861').lower()}.github.io"
GA_ID = ""          # Google Analytics 4 ID
GSC_TOKEN = "yuaWQXzUNMmHLssZvbaTXMTNiXK6wmq1sf8uA9y94mQ"      # Search Console HTML tag value
WEB3FORMS_KEY = "b41f0b9d-f091-43d8-bb23-b164d461b8d5"  # free access key from web3forms.com; enables email delivery
OUT = "public"
ISSUES = "https://github.com/Amaan861/Amaan861.github.io/issues/new"

def img(path, w=900):
    return f"https://images.pexels.com/photos/{path}?auto=compress&cs=tinysrgb&w={w}"
HERO = "31033691/pexels-photo-31033691/free-photo-of-charming-urban-balcony-with-lush-greenery.jpeg"
HANG = "33062435/pexels-photo-33062435/free-photo-of-beautiful-hanging-basket-of-greenery-in-sunlit-garden.jpeg"
HERB = "16386051/pexels-photo-16386051/free-photo-of-plant-in-a-pot.jpeg"
CAN = "4750270/pexels-photo-4750270.jpeg"
VEG = "17903072/pexels-photo-17903072/free-photo-of-man-watering-a-vegetable-garden-using-a-hose.jpeg"
SOIL = "11534104/pexels-photo-11534104.jpeg"
PICS = {"balcony-vegetable-garden-beginners": (HERB, "Potted herb on a sunny windowsill"),
  "summer-vegetables-pakistan": (VEG, "Man watering a vegetable garden with a hose"),
  "watering-plants-hot-weather": (CAN, "Woman watering plants with a metal watering can"),
  "potting-mix-for-containers": (SOIL, "Gardener watering young plants in soil")}
CATS = {"Container Gardening": (HANG, "Pots, drainage and soil for balconies and terraces."),
  "Vegetables": (VEG, "What to grow, and when, in a warm climate."),
  "Plant Care": (CAN, "Watering and looking after plants through the heat.")}
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def pic(p, alt, w=900, eager=False):
    return f'<img src="{img(p,w)}" srcset="{img(p,480)} 480w, {img(p,w)} {w}w, {img(p,w*3//2)} {w*3//2}w" sizes="{"100vw" if w>900 else "(max-width:760px) 100vw, 560px"}" alt="{e(alt)}" width="{w}" height="{w*2//3}" loading="{"eager" if eager else "lazy"}">'
def cards(arts, cls=""):
    return f'<div class="grid {cls}">' + "".join(
      f'<article class="card" data-cat="{e(a["cat"])}">{pic(*PICS.get(a["slug"],(HANG,"Garden plants")),700)}<p class="cat">{a["cat"]}</p><h3><a href="/blog/{a["slug"]}/">{e(a["title"])}</a></h3><p>{e(a["meta"])}</p></article>' for a in arts) + "</div>"
def band(title, text, label, url):
    return f'<section class="band"><div class="w"><h2>{title}</h2><p>{text}</p><a class="btn light" href="{url}">{label}</a></div></section>'
def intro(title, text):
    return f'<div class="w intro"><h1>{title}</h1><p class="lead">{text}</p></div>'

pages = []
def page(path, title, desc, body, crumbs=(), schema=(), image=HERO, index=True):
    url = SITE + path
    data = [{"@context":"https://schema.org","@type":"Organization","name":NAME,"url":SITE+"/"}, *schema]
    trail = ""
    if crumbs:
        items = [("Home","/"), *crumbs]
        trail = '<nav class="w crumbs" aria-label="Breadcrumb">' + " / ".join(f'<a href="{u}">{e(n)}</a>' for n,u in items[:-1]) + f' / <span>{e(items[-1][0])}</span></nav>'
        data.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]})
    meta = f'<title>{e(title)}</title><meta name="description" content="{e(desc)}">'
    meta += f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'
    kind = "article" if schema and schema[0]["@type"]=="Article" else "website"
    for k,v in [("title",title),("description",desc),("url",url),("type",kind),("site_name",NAME),("image",img(image,1200))]:
        meta += f'<meta property="og:{k}" content="{e(v)}">'
    meta += '<meta name="twitter:card" content="summary_large_image">'
    if GSC_TOKEN: meta += f'<meta name="google-site-verification" content="{GSC_TOKEN}">'
    if GA_ID: meta += f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}")</script>'
    meta += "".join(f'<script type="application/ld+json">{json.dumps(d)}</script>' for d in data)
    links = "".join(f'<a href="{u}"{' aria-current="page"' if u==path else ' aria-current="true"' if u=="/blog/" and path.startswith(("/blog/","/category/")) else ""}>{n}</a>' for n,u in [("Home","/"),("Blog","/blog/"),("About Us","/about/"),("Contact Us","/contact/")])
    topics = "".join(f'<a href="/category/{slug(c)}/">{c}</a>' for c in CATS)
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{meta}
<meta name="theme-color" content="#1f4532"><link rel="icon" href="/favicon.svg"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600&family=Fraunces:opsz,wght@9..144,500&display=swap"><link rel="stylesheet" href="/style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="w bar"><a class="logo" href="/">{NAME}</a><button aria-expanded="false" aria-controls="menu" onclick="this.setAttribute('aria-expanded',document.getElementById('menu').classList.toggle('open'))">Menu</button>
<div id="menu"><nav aria-label="Main">{links}</nav><form action="/blog/" role="search"><input type="search" name="q" placeholder="Search guides" aria-label="Search guides"></form></div></div></header>
<main id="main" tabindex="-1">{trail}{body}</main>
<footer><div class="w cols"><div><a class="logo" href="/">{NAME}</a><p>Practical gardening for balconies, rooftops and small homes in warm climates.</p></div>
<div><h2>Quick links</h2>{links}</div><div><h2>Topics</h2>{topics}</div><div><h2>Legal</h2><a href="/privacy/">Privacy Policy</a><a href="/terms/">Terms and Conditions</a></div></div><p class="w">© 2026 {NAME}</p></footer><script>addEventListener("keydown",e=>{{const m=document.getElementById("menu"),b=document.querySelector(".bar>button");if(e.key=="Escape"&&m.classList.contains("open")){{m.classList.remove("open");b.setAttribute("aria-expanded",false);b.focus()}}}})</script>
<script>
(() => {{
  const style = document.createElement("style");
  style.textContent = `
    .scroll-reveal {{
      opacity: 0 !important;
      transform: translateY(28px);
      animation: none !important;
      transition: opacity 0.7s ease, transform 0.7s ease;
    }}
    .scroll-reveal.is-visible {{
      opacity: 1 !important;
      transform: translateY(0);
    }}
    @media (prefers-reduced-motion: reduce) {{
      .scroll-reveal {{
        opacity: 1 !important;
        transform: none;
        transition: none;
      }}
    }}
  `;
  document.head.appendChild(style);

  const elements = document.querySelectorAll(
    ".card, .topic, main > section:not(:first-child)"
  );

  if (!("IntersectionObserver" in window)) {{
    elements.forEach(el => el.classList.add("is-visible"));
    return;
  }}

  const observer = new IntersectionObserver((entries, obs) => {{
    entries.forEach(entry => {{
      if (entry.isIntersecting) {{
        entry.target.classList.add("is-visible");
        obs.unobserve(entry.target);
      }}
    }});
  }}, {{ threshold: 0.12 }});

  elements.forEach(el => {{
    el.classList.add("scroll-reveal");
    observer.observe(el);
  }});
}})();
</script>
</body></html>'''
    f = OUT + path + ("index.html" if path.endswith("/") else "")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f,"w",encoding="utf-8").write(html)
    if index: pages.append(url)

shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
topics = '<div class="grid">' + "".join(f'<a class="topic" href="/category/{slug(c)}/">{pic(p,c,700)}<h3>{c}</h3><p>{t}</p></a>' for c,(p,t) in CATS.items()) + "</div>"

page("/", f"{NAME} | Balcony and Rooftop Gardening", "Practical guides to growing vegetables and herbs on balconies and rooftops in hot weather.", f'''
<section class="w hero"><div><h1>Grow a garden where you live</h1><p class="lead">Clear, practical advice for growing herbs, vegetables and greenery on balconies and rooftops, even under a strong sun.</p><a class="btn" href="/blog/">Read the guides</a> <a class="btn line" href="/about/">About us</a></div>{pic(HERO,"City balcony filled with green plants",1100,True)}</section>
<section class="w split">{pic(HANG,"Hanging basket of greenery in sunlight")}<div><h2>Small spaces can be productive</h2><p>You don’t need a backyard. {NAME} helps beginners choose containers, mix soil and care for plants one season at a time.</p><a href="/about/">Read our story</a></div></section>
<section class="w"><h2>Featured guides</h2>{cards([ARTICLES[0],ARTICLES[3]],"two")}</section>
<section class="tint"><div class="w"><h2>Popular categories</h2>{topics}</div></section>
<section class="w"><h2>Latest articles</h2>{cards(ARTICLES[1:3],"two")}</section>
<section class="w tips"><h2>Three habits for hot weather</h2><ul><li><strong>Check before watering.</strong> Push a finger into the mix; water if it is dry.</li><li><strong>Water early.</strong> Morning watering is usually best.</li><li><strong>Cover the soil.</strong> Dry leaves or straw slow evaporation.</li></ul></section>
{band("Start with a few pots","Learn how your space behaves, then add more.","Read the beginner guide","/blog/balcony-vegetable-garden-beginners/")}''', schema=[{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":SITE+"/"}])

chips = "".join(f'<button class="chip" data-c="{c}">{c}</button>' for c in ["All",*CATS])
page("/blog/", f"Gardening Blog | {NAME}", "All container gardening, vegetable and plant care guides.", intro("Gardening blog","Search the guides or pick a topic.") + f'''
<section class="w"><input id="q" type="search" placeholder="Search articles" aria-label="Search articles"><div class="chips" role="group" aria-label="Filter by category">{chips}</div>{cards(ARTICLES)}<p id="none" role="status" hidden>No articles match. Try another word or choose All.</p><p id="count" class="sr" role="status"></p></section>
<script>let c="All";const q=document.getElementById("q");q.value=new URLSearchParams(location.search).get("q")||"";
function f(){{let n=0;document.querySelectorAll(".card").forEach(x=>{{const s=(c=="All"||x.dataset.cat==c)&&x.textContent.toLowerCase().includes(q.value.toLowerCase().trim());x.hidden=!s;n+=s}});document.getElementById("none").hidden=n>0;document.getElementById("count").textContent=n+" articles shown";
document.querySelectorAll(".chip").forEach(b=>b.setAttribute("aria-pressed",b.dataset.c==c))}}
q.oninput=f;document.querySelectorAll(".chip").forEach(b=>b.onclick=()=>{{c=b.dataset.c;f()}});f()</script>''', [("Blog","/blog/")])

for c,(p,t) in CATS.items():
    u=f"/category/{slug(c)}/"
    page(u, f"{c} Guides | {NAME}", f"{c}: {t}", intro(c,t)+f'<section class="w">{cards([a for a in ARTICLES if a["cat"]==c])}</section>', [("Blog","/blog/"),(c,u)], image=p)

for a in ARTICLES:
    u=f'/blog/{a["slug"]}/'; p,alt=PICS.get(a["slug"],(HANG,"Garden plants")); toc=[]
    def mark(m):
        toc.append((slug(m[1]),m[1])); return f'<h2 id="{slug(m[1])}">{m[1]}</h2>'
    text=re.sub(r"<h2>(.*?)</h2>",mark,a["body"])
    side='<aside aria-label="Table of contents"><h2>In this guide</h2>'+"".join(f'<a href="#{i}">{t}</a>' for i,t in toc)+'</aside>'
    rel=sorted([x for x in ARTICLES if x is not a], key=lambda x:x["cat"]!=a["cat"])[:3]
    schema={"@context":"https://schema.org","@type":"Article","headline":a["title"],"description":a["meta"],"image":img(p,1200),"datePublished":a["date"],"dateModified":a["date"],"publisher":{"@type":"Organization","name":NAME},"author":{"@type":"Organization","name":NAME},"mainEntityOfPage":SITE+u}
    page(u, f'{a["title"]} | {NAME}', a["meta"], f'''<article><div class="w intro"><h1>{e(a["title"])}</h1><p><a href="/category/{slug(a["cat"])}/">{a["cat"]}</a>, published <time>{a["date"]}</time></p></div><div class="w feature">{pic(p,alt,1200,True)}</div><div class="w post">{side}<div class="prose">{text}</div></div></article>
<section class="w"><h2>Related articles</h2>{cards(rel)}</section>''', [("Blog","/blog/"),(a["title"],u)], [schema], p)

page("/about/", f"About Us | {NAME}", "Why Root & Rooftop exists: simple, practical gardening help for small spaces.", intro("About Root & Rooftop","Making gardening simple, practical and enjoyable for people without a large garden.")+f'''
<section class="w split">{pic(HERB,"Herb growing in a pot")}<div><h2>Our story</h2><p>A balcony, rooftop or a corner of your home can become a green space. {NAME} was made to help beginners learn, experiment and grow with confidence, one plant at a time.</p></div></section>
<section class="tint"><div class="w cols"><div><h2>Our mission</h2><p>To explain gardening in plain language, with advice suited to hot weather and small spaces.</p></div><div><h2>Our vision</h2><p>More homes where something useful and green is growing.</p></div></div></section>
<section class="w split"><div><h2>What we offer</h2><ul><li>Guides to growing vegetables and herbs</li><li>Help choosing containers and improving soil</li><li>Plant care advice for changing weather</li></ul></div>{pic(CAN,"Watering a home garden")}</section>
{band("Ready to grow something?","Browse all our guides.","Visit the blog","/blog/")}''', [("About Us","/about/")])

if WEB3FORMS_KEY:
    action = f'action="https://api.web3forms.com/submit" method="post"'
    hidden = f'<input type="hidden" name="access_key" value="{WEB3FORMS_KEY}"><input type="checkbox" name="botcheck" hidden tabindex="-1">'
    email, note = 'Email<input type="email" name="email" autocomplete="email" required>', "Your message is emailed to us through Web3Forms."
else:
    action = f'onsubmit="event.preventDefault();const d=new FormData(this);open(\'{ISSUES}?title=\'+encodeURIComponent(d.get(\'subject\'))+\'&body=\'+encodeURIComponent(d.get(\'name\')+\': \'+d.get(\'message\')),\'_blank\')"'
    hidden = ""
    email, note = 'Email (not included in the public issue)<input type="email" name="email" autocomplete="email">', "Sending opens a public GitHub issue (a GitHub account is needed). Please don’t write private details."
page("/contact/", f"Contact Us | {NAME}", "Send a gardening question, correction or idea to Root & Rooftop.", intro("Contact us","Ask a gardening question, report a correction or suggest a topic.")+f'''
<section class="w contact"><div><h2>Before you write</h2><p>Tell us what you are growing, the pot size, how much sun it gets and your city.</p><h2>Contact information</h2><p><a href="{ISSUES}">Message us on GitHub</a></p></div>
<form {action}>{hidden}<label>Name<input name="name" autocomplete="name" required></label><label>{email}</label><label>Subject<input name="subject" required></label><label>Message<textarea name="message" rows="6" required></textarea></label><p>{note}</p><button class="btn">Send message</button></form></section>''', [("Contact Us","/contact/")])

for key,title,text in [("privacy","Privacy Policy",("This website has no user accounts or comments. GitHub Pages may collect technical data such as IP addresses. Fonts load from Google and photos from Pexels, so those services receive your request. "+("We use Google Analytics, which may use cookies." if GA_ID else "We do not use analytics tracking.")+(" Contact form messages are processed by Web3Forms." if WEB3FORMS_KEY else " The contact form opens a public GitHub issue."))),
  ("terms","Terms and Conditions","Information on Root & Rooftop is for general education. Results vary with climate, soil and conditions and cannot be guaranteed. Take care on balconies and rooftops. Please do not republish our articles without permission.")]:
    page(f"/{key}/", f"{title} | {NAME}", f"{title} for {NAME}.", intro(title,text), [(title,f"/{key}/")])

page("/404.html", f"Page not found | {NAME}", "This page does not exist.", intro("Page not found",'Try the <a href="/blog/">blog</a> or the <a href="/">home page</a>.'), index=False)
os.makedirs(OUT+"/search")
open(OUT+"/search/index.html","w",encoding="utf-8").write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Search | {NAME}</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="1;url=/blog/"><script>location.replace("/blog/"+location.search)</script></head><body><h1>Search</h1><p><a href="/blog/">Search the guides on the blog</a></p></body></html>')
shutil.copy("favicon.svg", OUT); shutil.copy("style.css", OUT)
open(OUT+"/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open(OUT+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc></url>" for u in pages)+"</urlset>")
