# Garam Garden

## Folder structure
build.py (pages and SEO), content.py (articles), check.py (tests), static/ (verification files), .github/workflows/deploy.yml (deployment)

## Put it online
1. Create a free account at github.com.
2. New repository named exactly `YOURUSERNAME.github.io`, set to Public. Any other name will break links.
3. Settings > Pages > Source: **GitHub Actions**.
4. "uploading an existing file": drag in build.py, content.py, check.py, README.md. Commit.
5. Add file > Create new file, name it `.github/workflows/deploy.yml`, paste that file's contents, commit. (Hidden folders often fail to drag in.)
6. Open the Actions tab and wait for a green tick. Visit https://YOURUSERNAME.github.io in a private window to confirm it is public. Check /sitemap.xml and /robots.txt too.

## Google Search Console
1. search.google.com/search-console > Add property > URL prefix > your site address.
2. Choose HTML tag. Copy only the content value into GSC_TOKEN in build.py, commit, wait for the green tick, press Verify.
3. Sitemaps > enter `sitemap.xml` > Submit.
4. URL inspection > paste a page address > Request indexing. Indexing can take days or weeks and is not guaranteed.

## Other free tools
- Analytics: analytics.google.com > create a GA4 web stream > put the G- ID in GA_ID. Check Realtime. If you have visitors from places that require cookie consent, add a consent banner first.
- Bing: bing.com/webmasters > Import from Google Search Console.
- Speed: pagespeed.web.dev. Schema: search.google.com/test/rich-results.

## Practice plan
1. Keywords: type each topic into Google, note autocomplete and "People also ask", and study the top results. Volume and competition for the current keywords have not been measured.
2. Titles: after 4 weeks, find pages with impressions but few clicks in Performance, rewrite one title, and compare after 4 more weeks.
3. Internal links: every new article links to two old ones and gets one link back.
4. Content: add your own garden photos (with alt text) and first-hand results.
5. Audit monthly: Pages report, PageSpeed, python3 check.py.
6. Backlinks: share helpful answers with gardening groups, ask local nurseries or clubs for a mention. Do not buy or swap links in bulk.
7. Local SEO: a blog with no real business does not qualify for a Google Business Profile. Practise with city-specific guides; do not invent an address.

## Add an article
Copy a block in content.py, give it a new slug, title, meta and body, then commit.
