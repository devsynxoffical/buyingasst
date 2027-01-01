# Builds the /sitemap/ page: a detailed HTML sitemap with every published page, grouped by topic, each link with
# its one-line description (the page's meta description), plus links to the XML sitemaps. Rerun after each batch.
import json,subprocess,re,html
def wp(m,p,d=None):
    c=['curl','-s','-m','120','-X',m,'https://buyingasst.com/wp-json/wp/v2/'+p]
    if d is not None: c+=['-H','Content-Type: application/json','--data-binary',json.dumps(d)]
    return json.loads(subprocess.run(c,capture_output=True,text=True).stdout)
clean=lambda s:html.unescape(re.sub('<[^>]+>','',s or '')).strip()
items=[]
for typ in ('posts','cw_comparison','cw_review','pages'):
    for p in wp('GET',f'{typ}?per_page=100&status=publish&_fields=link,title,yoast_head_json,slug'):
        if p['slug'] in ('sitemap',) or p['link'].rstrip('/')=='https://buyingasst.com': continue
        y=p.get('yoast_head_json') or {}
        items.append(dict(t=clean(p['title']['rendered']),u=p['link'],d=clean(y.get('description')),typ=typ,robots=(y.get('robots') or {}).get('index','index')))
items=[i for i in items if i['robots']!='noindex']
P=lambda u:u.replace('https://buyingasst.com','')
G=[('Size charts and measuring','Start here if you are checking whether a bag fits on a flight.',lambda i:any(k in i['u'] for k in ('size-by-airline','measure','underseat-bag-dimensions','weekender-bag-size'))),
   ('Personal item size by airline','The free under-seat bag: each airline\'s limit and the bags that fit.',lambda i:'personal-item-size' in i['u']),
   ('Carry-on size by airline','Overhead bin limits, fees and the bags that fit for each airline.',lambda i:'carry-on-size' in i['u']),
   ('Best bag comparisons','Side by side comparisons with specs, prices and return policies.',lambda i:i['typ']=='cw_comparison'),
   ('Best bag lists','Shortlists for one need, such as the gym, one night away or a budget.',lambda i:P(i['u']).startswith('/best-')),
   ('Bag reviews','In-depth reviews of individual bags.',lambda i:i['typ']=='cw_review'),
   ('Brand and model guides','Sizes, laptop fit and airline fit for popular bags.',lambda i:i['typ']=='posts' and any(k in i['u'] for k in ('beis','away-','monos','mz-wallace','longchamp','calpak','dagne','cuyana'))),
   ('Packing and buying guides','How to choose, compare and pack a work or travel bag.',lambda i:i['typ']=='posts'),
   ('About Buying Assistant','Who we are, how we compare bags and our policies.',lambda i:True)]
seen=set(); n=0
out='<!-- wp:paragraph -->\n<p>This sitemap lists every page on Buying Assistant, grouped by topic, with a one-line summary of each. For the fastest answer on bag sizes, use the <a href="/carry-on-size-by-airline/">carry-on size chart</a> or the <a href="/personal-item-size-by-airline/">personal item size chart</a>. Main sections: <a href="/">Home</a>, <a href="/best/">all bag comparisons</a>, <a href="/reviews/">all bag reviews</a>, <a href="/guides/">latest guides</a> and <a href="/all-guides/">All Guides</a>.</p>\n<!-- /wp:paragraph -->\n\n'
toc=[]; body=''
for k,(g,intro,f) in enumerate(G):
    li=sorted([i for i in items if i['u'] not in seen and f(i)],key=lambda i:i['t'].lower())
    if not li: continue
    seen.update(i['u'] for i in li); n+=len(li); a=f's{k}'
    toc.append(f'<li><a href="#{a}">{g}</a> ({len(li)})</li>')
    body+=f'<!-- wp:heading -->\n<h2 class="wp-block-heading" id="{a}">{g}</h2>\n<!-- /wp:heading -->\n\n<!-- wp:paragraph -->\n<p>{intro}</p>\n<!-- /wp:paragraph -->\n\n<!-- wp:list -->\n<ul class="wp-block-list">'
    body+=''.join(f'<!-- wp:list-item -->\n<li><a href="{P(i["u"])}">{html.escape(i["t"])}</a>'+(f': {html.escape(i["d"])}' if i['d'] else '')+'</li>\n<!-- /wp:list-item -->' for i in li)+'</ul>\n<!-- /wp:list -->\n\n'
out+='<!-- wp:heading -->\n<h2 class="wp-block-heading">Sections</h2>\n<!-- /wp:heading -->\n\n<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item -->\n{t}\n<!-- /wp:list-item -->' for t in toc)+'</ul>\n<!-- /wp:list -->\n\n'+body
out+='<!-- wp:heading -->\n<h2 class="wp-block-heading">XML sitemaps</h2>\n<!-- /wp:heading -->\n\n<!-- wp:paragraph -->\n<p>For search engines: the <a href="/sitemap_index.xml">sitemap index</a> links the <a href="/post-sitemap.xml">guides</a>, <a href="/cw_comparison-sitemap.xml">comparisons</a>, <a href="/cw_review-sitemap.xml">reviews</a>, <a href="/page-sitemap.xml">pages</a> and <a href="/category-sitemap.xml">categories</a> sitemaps.</p>\n<!-- /wp:paragraph -->\n'
ex=wp('GET','pages?slug=sitemap&status=publish,draft&context=edit&_fields=id')
d={'title':'Sitemap: Every Buying Assistant Page','slug':'sitemap','status':'publish','content':out,
   'meta':{'_yoast_wpseo_title':'Sitemap | Buying Assistant','_yoast_wpseo_metadesc':'Every Buying Assistant page by topic: airline carry-on and personal item sizes, bag comparisons, reviews, brand guides and packing guides.'}}
r=wp('POST',f"pages/{ex[0]['id']}" if ex else 'pages',d); print('sitemap',r.get('id'),r.get('link'),n,'links')
for g,_,_ in G: pass
have={x['url'] for x in wp('GET','menu-items?per_page=100&menus=16&_fields=url')}
if 'https://buyingasst.com/sitemap/' not in have:
    m=wp('POST','menu-items',{'title':'Sitemap','url':'https://buyingasst.com/sitemap/','menus':16,'status':'publish','menu_order':20}); print('menu',m.get('id'))
