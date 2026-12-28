# Creates /all-guides/ (an HTML hub linking every guide, comparison and review) and adds footer links to it
# and to the two size charts, so every content page is two clicks from any page.
import json,subprocess,re,html
def wp(m,p,d=None):
    c=['curl','-s','-m','120','-X',m,'https://buyingasst.com/wp-json/wp/v2/'+p]
    if d is not None: c+=['-H','Content-Type: application/json','--data-binary',json.dumps(d)]
    return json.loads(subprocess.run(c,capture_output=True,text=True).stdout)
items=[]
for typ in ('posts','cw_comparison','cw_review'):
    for p in wp('GET',f'{typ}?per_page=100&status=publish&_fields=link,title'):
        items.append((html.unescape(re.sub('<[^>]+>','',p['title']['rendered'])),p['link']))
G={'Airline size rules':lambda t,u:any(k in u for k in ('-size','size-by-airline','measure','underseat-bag-dimensions')),
   'Best bags compared':lambda t,u:'/best' in u,
   'Bag reviews and guides':lambda t,u:'/reviews/' in u or any(k in u for k in ('everywhere','mini-weekender','metro-backpack','metro-tote')),
   'Packing and buying guides':lambda t,u:True}
seen=set(); out='<!-- wp:paragraph -->\n<p>Every Buying Assistant guide, comparison and review in one place. Start with the <a href="/carry-on-size-by-airline/">carry-on size chart</a> or the <a href="/personal-item-size-by-airline/">personal item size chart</a> if you are checking a bag for a flight.</p>\n<!-- /wp:paragraph -->\n\n'
for g,f in G.items():
    li=[(t,u) for t,u in sorted(items) if u not in seen and f(t,u)]
    if not li: continue
    seen.update(u for _,u in li)
    out+=f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{g}</h2>\n<!-- /wp:heading -->\n\n<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item -->\n<li><a href="{u}">{html.escape(t)}</a></li>\n<!-- /wp:list-item -->' for t,u in li)+'</ul>\n<!-- /wp:list -->\n\n'
ex=wp('GET','pages?slug=all-guides&status=publish,draft&context=edit&_fields=id')
d={'title':'All Guides, Size Charts and Bag Comparisons','slug':'all-guides','status':'publish','content':out,
   'meta':{'_yoast_wpseo_title':'All Bag Guides and Airline Size Charts | Buying Assistant','_yoast_wpseo_metadesc':'Every Buying Assistant guide in one place: airline carry-on and personal item size rules, best bag comparisons and bag reviews.'}}
r=wp('POST',f"pages/{ex[0]['id']}" if ex else 'pages',d); print('hub',r.get('id'),r.get('link'),len(items),'links')
have={x['url'] for x in wp('GET','menu-items?per_page=100&menus=14&_fields=url')}
for i,(t,u) in enumerate([('Carry-On Size Chart','https://buyingasst.com/carry-on-size-by-airline/'),('Personal Item Size Chart','https://buyingasst.com/personal-item-size-by-airline/'),('All Guides','https://buyingasst.com/all-guides/')]):
    if u in have: print('menu has',u); continue
    m=wp('POST','menu-items',{'title':t,'url':u,'menus':14,'status':'publish','menu_order':10+i}); print('menu',m.get('id'),t)
