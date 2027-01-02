import re,subprocess,json,html,sys,collections
from urllib.parse import urljoin,urlparse
from concurrent.futures import ThreadPoolExecutor
B='https://buyingasst.com'
def get(u,ua='Mozilla/5.0 (compatible; SEOAudit)'):
    r=subprocess.run(['curl','-s','-m','40','-A',ua,'-w','\n__S%{http_code} %{redirect_url}',u],capture_output=True,text=True)
    body,_,tail=r.stdout.rpartition('\n__S'); c,_,loc=tail.partition(' '); return int(c or 0),loc.strip(),body
def norm(u):
    p=urlparse(u)
    if p.netloc not in ('buyingasst.com','www.buyingasst.com',''): return None
    path=p.path or '/'
    if re.search(r'\.(jpg|jpeg|png|webp|gif|svg|css|js|xml|txt|pdf|ico|woff2?|avif)$',path,re.I): return None
    if path.startswith(('/wp-','/go/','/feed','/xmlrpc')) or '/feed/' in path: return None
    return B+path+('?'+p.query if p.query else '')
def txt(s): return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s))).strip()
# sitemap urls
sm=set(); smlast={}
_,_,idx=get(B+'/sitemap_index.xml')
for s in re.findall(r'<loc>([^<]+)',idx):
    _,_,x=get(s)
    for u,lm in re.findall(r'<url>\s*<loc>([^<]+)</loc>(?:\s*<lastmod>([^<]+))?',x): sm.add(u); smlast[u]=lm
def parse(u):
    c,loc,b=get(u)
    d=dict(url=u,status=c,location=loc,in_sitemap=u in sm,lastmod=smlast.get(u,''))
    if c!=200: return d,[]
    hd=b[:b.find('</head>')]
    g=lambda p:(re.search(p,hd,re.S|re.I) or [None,''])[1]
    d['title']=txt(g(r'<title>(.*?)</title>'))
    d['desc']=html.unescape(g(r'<meta name="description" content="([^"]*)"'))
    d['robots']=g(r'<meta name="robots" content="([^"]*)"')
    d['canonical']=g(r'<link rel="canonical" href="([^"]*)"')
    d['h1']=[txt(x) for x in re.findall(r'<h1[^>]*>(.*?)</h1>',b,re.S)]
    d['h2']=[txt(x) for x in re.findall(r'<h2[^>]*>(.*?)</h2>',b,re.S)]
    d['schema']=sorted(set(re.findall(r'"@type":\s*"([A-Za-z]+)"',b)))
    d['faq_schema']='FAQPage' in d['schema']
    m=re.search(r'(?s)<main.*?</main>',b); main=m.group(0) if m else b
    main=re.sub(r'(?s)<script.*?</script>|<style.*?</style>','',main)
    words=re.findall(r"[A-Za-z0-9$'’.-]+",txt(main)); d['words']=len(words); d['uniq_words']=len({w.lower() for w in words})
    d['words_list']=[w.lower() for w in words]
    imgs=re.findall(r'<img [^>]*>',main)
    d['img']=len(imgs); d['img_noalt']=sum(1 for i in imgs if not re.search(r'alt="[^"]+"',i))
    d['img_nodim']=sum(1 for i in imgs if not (re.search(r'width=',i) and re.search(r'height=',i)))
    d['img_notwebp']=sum(1 for i in imgs if re.search(r'src="[^"]+\.(jpe?g|png)"',i,re.I))
    gos=re.findall(r'<a [^>]*href="[^"]*/go/[^"]*"[^>]*>',b); d['aff_links']=len(gos)
    d['aff_bad_rel']=sum(1 for a in gos if not ('sponsored' in a and 'nofollow' in a))
    d['disclosure']=bool(re.search(r'reader supported|may earn a commission',txt(main),re.I))
    d['updated']=bool(re.search(r'Updated\s+[A-Z][a-z]+\s+20\d\d|Last updated',txt(main)))
    d['jsonld_ok']=True
    for j in re.findall(r'(?s)<script type="application/ld\+json"[^>]*>(.*?)</script>',b):
        try: json.loads(j)
        except Exception: d['jsonld_ok']=False
    ml=[]
    for a in re.finditer(r'<a [^>]*href="([^"#]+)"[^>]*>(.*?)</a>',main,re.S):
        n=norm(urljoin(u,a[1]))
        if n and n.split('?')[0]!=u: ml.append((n,txt(a[2])[:90]))
    d['main_links']=ml
    allk=sorted({norm(urljoin(u,h)) for h in re.findall(r'href="([^"#]+)',b)}-{None})
    d['all_links']=allk
    d['ext']=sorted({h for h in re.findall(r'href="(https?://[^"#]+)',main) if 'buyingasst.com' not in h})
    return d,allk
seen={}; q=list(sm)+[B+'/']; todo=set(q)
while q:
    with ThreadPoolExecutor(8) as ex: res=list(ex.map(parse,q))
    q=[]
    for d,links in res:
        seen[d['url']]=d
        for l in links:
            if l not in todo: todo.add(l); q.append(l)
    print(len(seen),len(q),file=sys.stderr)
json.dump(seen,open('crawl.json','w'))
