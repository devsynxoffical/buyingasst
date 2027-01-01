import re,subprocess,json,collections,html,hashlib,sys
from urllib.parse import urljoin,urlparse
B='https://buyingasst.com'
def get(u):
    r=subprocess.run(['curl','-s','-m','40','-o','-','-w','\n__CODE__%{http_code}__%{redirect_url}','-A','Mozilla/5.0 (compatible; SEOAudit)',u],capture_output=True,text=True)
    body,_,tail=r.stdout.rpartition('\n__CODE__'); code,_,red=tail.partition('__'); return int(code or 0),red.strip('_'),body
def norm(u):
    p=urlparse(u); 
    if p.netloc not in ('buyingasst.com','www.buyingasst.com',''): return None
    path=p.path or '/'
    if re.search(r'\.(jpg|jpeg|png|webp|gif|svg|css|js|xml|txt|pdf|ico|woff2?)$',path,re.I): return None
    if path.startswith(('/wp-','/go/','/feed','/comments/feed','/xmlrpc')) or '/feed/' in path: return None
    return B+path
seen={};depth={B+'/':0};q=[B+'/'];inl=collections.defaultdict(set);nav=set()
while q:
    u=q.pop(0)
    if u in seen: continue
    code,red,body=get(u+('' if '?' in u else ''))
    info=dict(code=code,red=red)
    if code==200:
        info['title']=html.unescape((re.search(r'<title>(.*?)</title>',body,re.S) or [None,''])[1]).strip()
        info['canon']=(re.search(r'<link rel="canonical" href="([^"]+)"',body) or [None,''])[1]
        rb=re.search(r'<meta name="robots" content="([^"]+)"',body); info['robots']=rb[1] if rb else ''
        info['h1']=len(re.findall(r'<h1[\s>]',body))
        main=re.sub(r'(?s)<header.*?</header>|<footer.*?</footer>|<nav.*?</nav>','',body)
        txt=re.sub(r'(?s)<script.*?</script>|<style.*?</style>|<[^>]+>',' ',main); info['words']=len(txt.split())
        info['hash']=hashlib.md5(' '.join(txt.split()).encode()).hexdigest()
        allinks={norm(urljoin(u,h)) for h in re.findall(r'href="([^"#]+)',body)}-{None}
        mainlinks={norm(urljoin(u,h)) for h in re.findall(r'href="([^"#]+)',main)}-{None}
        for l in allinks:
            l=l.split('?')[0]
            inl[l].add(u)
            if l not in depth: depth[l]=depth[u]+1; q.append(l)
        info['content_out']=len(mainlinks)
    seen[u]=info
    print(len(seen),code,u,file=sys.stderr)
json.dump(dict(seen=seen,depth=depth,inl={k:sorted(v) for k,v in inl.items()}),open('crawl/crawl.json','w'),indent=0)
