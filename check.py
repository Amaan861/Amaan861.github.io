import glob, os, re, json, sys, xml.dom.minidom
bad=[]; titles=[]
for f in glob.glob("public/**/*.html", recursive=True):
    s=open(f,encoding="utf-8").read()
    titles.append(re.search("<title>(.*?)</title>",s).group(1))
    if len(re.findall("<h1",s))!=1: bad.append(f+": H1 count")
    for j in re.findall(r'ld\+json">(.*?)</script>',s): json.loads(j)
    for u in re.findall(r'href="(/[^"]*)"',s):
        if not os.path.exists("public"+u+("index.html" if u.endswith("/") else "")): bad.append(f+": broken "+u)
if len(titles)!=len(set(titles)): bad.append("duplicate titles")
xml.dom.minidom.parse("public/sitemap.xml")
print("pages:",len(titles),"problems:",bad or "none"); sys.exit(bool(bad))
