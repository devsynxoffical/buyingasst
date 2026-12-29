# Publishes batch 13 pages as posts with Yoast meta and FAQ JSON-LD, adds the Luka airline-fit section and internal links.
import json,subprocess,re,html,glob,os,sys
D=os.path.dirname(os.path.abspath(__file__))
def wp(m,p,d=None):
    c=['curl','-s','-m','120','-X',m,'https://buyingasst.com/wp-json/wp/v2/'+p]
    if d is not None: c+=['-H','Content-Type: application/json','--data-binary',json.dumps(d)]
    return json.loads(subprocess.run(c,capture_output=True,text=True).stdout)
def faq_ld(c):
    f=c.split('>FAQ</h2>')[1]; qa=re.findall(r'<h3[^>]*>(.*?)</h3>.*?<p>(.*?)</p>',f,re.S)
    strip=lambda s:html.unescape(re.sub('<[^>]+>','',s))
    ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in qa]}
    return '<!-- wp:html -->\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n<!-- /wp:html -->\n'
FEAT=json.load(open(sys.argv[1])) if len(sys.argv)>1 else {}
ex={p['slug']:p['id'] for p in wp('GET','posts?per_page=100&status=publish,draft&_fields=id,slug&context=edit')}
out={}
for jf in sorted(glob.glob(os.path.join(D,'*.json'))):
    m=json.load(open(jf)); c=open(jf[:-5]+'.html').read(); c+=faq_ld(c) if "FAQPage" not in c else ""
    d={'title':m['title_h1'],'slug':m['slug'],'status':'publish','content':c,'categories':[m['category']],
       'meta':{'_yoast_wpseo_title':m['seo_title'],'_yoast_wpseo_metadesc':m['meta_description'],'_yoast_wpseo_focuskw':m['focus_keyword']}}
    if m['slug'] in FEAT: d['featured_media']=FEAT[m['slug']]
    r=wp('POST',f"posts/{ex[m['slug']]}" if m['slug'] in ex else 'posts',d); out[m['slug']]=r.get('id'); print(m['slug'],r.get('id'),r.get('link'),r.get('featured_media'))
json.dump(out,open(os.path.join(D,'_published.json'),'w'),indent=1)
