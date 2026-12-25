# Batch 2 money pages. Wheeled underseat specs checked on brand sites Dec 25, 2026 (calpaktravel.com, travelpro.com, shop.samsonite.com).
import json,os,sys
OUT=sys.argv[1]; S=json.load(open(sys.argv[2]))
P=lambda t:f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n'
H2=lambda t:f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->\n\n'
H3=lambda t:f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{t}</h3>\n<!-- /wp:heading -->\n\n'
def UL(items): return '<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)+'</ul>\n<!-- /wp:list -->\n\n'
def TABLE(head,rows):
    h=''.join(f'<th>{c}</th>' for c in head); b=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></figure>\n<!-- /wp:table -->\n\n'
A=lambda h,t:f'<a href="{h}">{t}</a>'
EXT=lambda u,t:f'<a href="{u}" rel="sponsored nofollow noopener" target="_blank">{t}</a>'
GO=lambda slug,page,pos,t='Check price':EXT(f'/go/{slug}/?sub={page}_{pos}',t)
DISC=P('Buying Assistant is '+A('/affiliate-disclosure/','reader supported')+'. When you buy through links on our site, we may earn a commission at no extra cost to you. '+A('/how-we-compare/','Brands cannot pay for a spot on this list')+'.')
FAQ=lambda qa:H2('FAQ')+''.join(H3(q)+P(a) for q,a in qa)
def fits(d,l): return all(x<=y for x,y in zip(sorted(d,reverse=True),sorted(l,reverse=True)))
pages=[]

# ---------- 1. Underseat luggage with wheels
PG='best-underseat-luggage-with-wheels'
W=[ # name, url, dims, dims_txt, weight, cap, price, wheels, shell, laptop, extra, label, why
 ("Travelpro Maxlite 5 Rolling Underseat Carry-On","https://travelpro.com/products/maxlite%C2%AE-5-rolling-underseat-carry-on",(17.5,14.5,8.5),"17.5 x 14.5 x 8.5 in overall (with wheels and handle)","5.5 lb","26 L","$135","2 inline wheels","Soft polyester","Padded laptop or tablet sleeve","100 day trial with free returns","Best overall",
  "The best value in our research at $135, with a padded laptop sleeve, a removable wet pocket for toiletries and a 100 day trial with free returns. Travelpro is one of the few brands that publishes the size with wheels and handle included, which is the number airlines measure."),
 ("Samsonite Theorym Softside Underseater","https://shop.samsonite.com/luggage-carry-on-luggage/theorym-softside-underseater/131297XXXX.html",(18,14,9),"18 x 14 x 9 in","5.1 lb","About 37 L","$209.99 on sale (list $349.99)","4 spinner wheels (dual)","Softside","Up to 15.6 in","Limited 10 year global warranty, removable washable lining","Best for the most space and a big laptop",
  "The lightest bag here at 5.1 lb but the roomiest at about 37 liters, with a laptop pocket for up to 15.6 inches and a 10 year warranty. It is also the largest, so it is the most likely to be too deep under a tight seat."),
 ("Calpak Ambeur Mini Carry-On Luggage","https://www.calpaktravel.com/products/ambeur-mini-carry-on-luggage",(16,14,8.5),"16 x 14 x 8.5 in","6 lb","26.3 L","$215","360 degree spinner wheels","Hardshell","Not stated by brand","Calpak lists it as an underseat carry-on for 1 to 2 day trips","Best hardside",
  "A hard shell that protects what is inside, on 4 spinner wheels. At 16 x 14 x 8.5 inches it is the closest pick in our list to the common 18 x 14 x 8 inch personal item limit: only half an inch too deep on paper."),
 ("Calpak Hue Mini Carry-On Luggage","https://www.calpaktravel.com/products/hue-mini-carry-on-luggage",(15.75,13.75,8.75),"15.75 x 13.75 x 8.75 in","6.1 lb","28 L","$111 on sale (list $185)","360 degree spinner wheels","Hardside","Not stated by brand","Calpak lists it as an underseat carry-on","Best budget pick",
  "The cheapest pick while it is on sale, with 28 liters of space in a hardside shell. It is the shortest and narrowest bag here, but at 8.75 inches deep it is still over an 8 inch depth limit on paper."),
 ("Calpak Luka Soft-Sided Mini Carry-On Luggage","https://www.calpaktravel.com/products/luka-mini-carry-on-luggage",(16.25,14.25,9),"16.25 x 14.25 x 9 in","5.6 lb","22 L","$185","360 degree spinner wheels","Soft-sided","Padded laptop compartment","Calpak lists it as an underseat carry-on for 1 to 2 day trips","Best soft-sided with a laptop pocket",
  "A soft bag with a padded laptop compartment and spinner wheels, from the same Luka line as the "+A('/reviews/calpak-luka-duffel-review/','Calpak Luka Duffel')+". Soft sides can squeeze under a seat better than a hard shell."),
]
PIL=[('American, Spirit, Frontier, Allegiant',(18,14,8)),('JetBlue',(17,13,8)),('United',(17,10,9))]
c=P('Prices and specs checked on each brand\'s official US site on December 25, 2026. Prices change often, especially on sale items, so check the current price. Airline limits checked on December 24, 2026.')+DISC
c+=P('The short answer: the best underseat luggage with wheels for most travelers is the Travelpro Maxlite 5 Rolling Underseat Carry-On ($135): it has a laptop sleeve, a 100 day trial and Travelpro publishes its size with the wheels included. For more space and a 15.6 inch laptop, choose the Samsonite Theorym Underseater. For a hard shell, choose the Calpak Ambeur Mini.')
c+=P('One thing most lists do not tell you: none of the 5 wheeled underseat bags we compared fits the common 18 x 14 x 8 inch personal item limit on paper. Wheels add depth, and every one of them is 8.5 to 9 inches deep. They are built for airlines that do not publish an exact size, such as Delta, Southwest and Alaska, and they often still fit under the seat on others when not packed full. But if you fly United, JetBlue or a budget airline that measures at the gate, a '+A('/best/personal-item-bags-with-trolley-sleeve/','soft personal item bag with a trolley sleeve')+' is the safer choice.')
c+=H2('Compare at a glance')
c+=TABLE(['Bag','Best for','Price','Size (brand)','Weight','Capacity','Wheels','Laptop'],[[f'{i}. {w[0]}',w[11],w[6],w[3],w[4],w[5],w[7],w[9]] for i,w in enumerate(W,1)])
c+=H2('Which airlines do they fit?')
c+=P('"Yes" means the brand\'s stated size is within the airline\'s personal item limit on all 3 sides. Delta, Southwest and Alaska do not publish an exact size: the bag only has to fit under the seat. See the '+A('/personal-item-size-by-airline/','personal item size chart by airline')+'.')
c+=TABLE(['Bag']+[f'{l[0]} ({" x ".join(str(x) for x in l[1])} in)' for l in PIL]+['As a carry-on (22 x 14 x 9 in)'],[[w[0]]+['Yes' if fits(w[2],l[1]) else 'Over on paper' for l in PIL]+['Yes' if fits(w[2],(22,14,9)) else 'Over on paper'] for w in W])
c+=P('All 5 fit the 24 x 16 x 10 inch carry-on limit of Southwest and Frontier, so on a fare that includes a carry-on you can always put them in the overhead bin.')
c+=H2('The best underseat luggage with wheels')
for i,w in enumerate(W,1):
    c+=H3(f'{i}. {w[0]}: {w[11]}')+P(w[12])
    c+=UL([f'Price: {w[6]}',f'Size: {w[3]}',f'Weight: {w[4]}',f'Capacity: {w[5]}',f'Wheels: {w[7]}',f'Shell: {w[8]}',f'Laptop: {w[9]}',w[10]])
    c+=P(f'<a href="{w[1]}" rel="nofollow noopener" target="_blank">See the {w[0]} on the brand\'s site</a>')
c+=H2('Wheels or no wheels?')
c+=UL(['Wheels save your shoulders through big airports, but add depth and weight. Travelpro\'s case is 8 inches deep but 8.5 inches with wheels, and the bags in this list weigh 5.1 to 6.1 lb empty, against 2 lb for the soft Calpak Luka Duffel.','A soft bag without wheels, such as a duffel with a trolley sleeve, is lighter and squeezes into tight spaces and gate sizers.','If you also bring a rolling carry-on, skip the wheels and use a trolley sleeve. See our '+A('/best-travel-totes-with-trolley-sleeve/','travel totes with a trolley sleeve')+'.'])
c+=P('Before you buy, read our '+A('/underseat-bag-dimensions/','underseat bag dimensions guide')+' and '+A('/how-to-measure-carry-on-bag/','how to measure a bag')+'.')
c+=H2('How we chose')
c+=P('We looked for wheeled bags that brands sell specifically as underseat luggage, from brands with official US sites that publish dimensions, weight and capacity. We compared each brand\'s stated size with the personal item limits on US airline websites. We have not tested these bags in person yet; when we do, we will say so on this page. Read '+A('/how-we-compare/','how we compare')+'.')
c+=FAQ([('What is the best underseat luggage with wheels?','In our research, the Travelpro Maxlite 5 Rolling Underseat Carry-On: $135, 5.5 lb, a padded laptop sleeve and a 100 day trial.'),
 ('Does underseat luggage with wheels fit under every airline seat?','Not on paper. The wheeled bags we compared are 8.5 to 9 inches deep, over the 8 inch depth limit of American, Spirit, Frontier, Allegiant and JetBlue. They suit Delta, Southwest and Alaska, which only require the bag to fit under the seat.'),
 ('Do wheels count in the personal item size?','Yes. Airlines measure the whole bag, including wheels and handles.'),
 ('Is a wheeled underseat bag a personal item or a carry-on?','It is meant as a personal item. If it is too big for the personal item limit, the airline can count it as a carry-on.')])
pages.append((dict(slug=PG,title_h1='Best Underseat Luggage With Wheels: 5 Picks and Which Airlines They Fit',seo_title='Best Underseat Luggage With Wheels: 5 Picks (2026)',
 meta_description='Best underseat luggage with wheels from Travelpro, Samsonite and Calpak, compared by size, weight and price, plus which airline limits they really fit.',focus_keyword='underseat luggage with wheels',category=11),c))

# ---------- 2. Work bags under $200
PG='best-work-bags-under-200'
B=[("Dagne Dover Dakota Backpack Large","Best overall","A neoprene backpack that fits most laptops up to 16 inches, at 2 lb 11 oz. Read our full "+A('/reviews/dagne-dover-dakota-backpack-review/','Dagne Dover Dakota review')+"."),
   ("Béis The Commuter Tote","Best tote","A nylon tote with a 13 inch padded laptop pocket, a hidden phone pocket, a bottle pocket, a key leash and a trolley pass-through, at 2 lb."),
   ("Béis The Travel Backpack","Best for work and travel","A 28 liter backpack with a padded compartment for up to a 16 inch laptop. Big enough for an overnight trip, at 2.56 lb."),
   ("Baggallini La Paz Tote","Best budget pick","The lightest and cheapest pick: water resistant nylon at 1 lb 1 oz, with a quick access phone pocket. Baggallini says it fits a mid-size laptop but does not state the size.")]
c=P('Prices and specs come from each brand\'s official US site, checked on November 30, 2026. Prices change, so check the current price.')+DISC
c+=P('The short answer: the best work bag under $200 for most women is the Dagne Dover Dakota Backpack Large ($175), because it fits most laptops up to 16 inches. If you prefer a tote, the Béis Commuter Tote ($138) has a trolley pass-through for travel days but fits only a 13 inch laptop. The cheapest pick is the Baggallini La Paz Tote ($88).')
c+=P('We picked the 4 bags under $200 from our comparisons of '+A('/best/best-work-totes-for-women/','work totes')+', '+A('/best/nylon-laptop-totes/','nylon laptop totes')+' and '+A('/best/work-backpacks-for-women/','work backpacks')+', using each brand\'s own specs. We have not tested these bags in person yet.')
c+=H2('Compare at a glance')
c+=TABLE(['Bag','Best for','Price','Laptop fit','Weight','Material','Shop'],[[f'{i}. {n}',lab,S[n]['Price'],S[n]['Laptop fit'],S[n]['Weight'],S[n].get('Material',''),GO(S[n]['go'],PG,f'row{i}')] for i,(n,lab,_) in enumerate(B,1)])
c+=H2('The best work bags under $200')
for i,(n,lab,why) in enumerate(B,1):
    s=S[n]; c+=H3(f'{i}. {n}: {lab}')+P(why)
    c+=UL([f'Price: {s["Price"]}',f'Laptop: {s["Laptop fit"]}',f'Weight: {s["Weight"]}']+([f'Size: {s["Dimensions"]}'] if s.get('Dimensions') else [])+([f'Material: {s["Material"]}'] if s.get('Material') else []))
    c+=P(GO(s['go'],PG,f'pick{i}',f'Check the {n} price'))
c+=H2('Tote or backpack?')
c+=P('A backpack spreads the weight of a laptop over both shoulders, which matters if you walk or take transit. A tote looks more polished and is easier to reach into at your desk. Read '+A('/laptop-tote-vs-backpack-for-work/','laptop tote vs backpack for work')+'.')
c+=H2('What to check before you buy')
c+=UL(['Laptop fit: check the brand\'s stated size against your laptop, with its case. See our '+A('/16-inch-laptop-tote/','16 inch laptop tote guide')+'.','Weight: the bag adds to your laptop\'s weight every day.','Material: nylon is lighter and handles rain. Read '+A('/nylon-vs-leather-tote/','nylon vs leather tote')+'.','What you carry: see our '+A('/work-bag-essentials/','work bag essentials checklist')+'.'])
c+=H2('How we chose')
c+=P('We took every bag under $200 from our work tote, nylon tote and work backpack comparisons and kept those with a laptop pocket. Prices and specs come from the brands\' official US sites. We have not tested these bags in person yet; when we do, we will say so on this page. Read '+A('/how-we-compare/','how we compare')+'.')
c+=FAQ([('What is the best work bag for women under $200?','In our research, the Dagne Dover Dakota Backpack Large ($175), which fits most laptops up to 16 inches.'),
 ('What is the best work tote under $200?','The Béis Commuter Tote ($138), with a 13 inch padded laptop pocket and a trolley pass-through.'),
 ('Is there a good work bag under $100?','The Baggallini La Paz Tote ($88) is light and water resistant, but Baggallini does not state the exact laptop size it fits.')])
pages.append((dict(slug=PG,title_h1='Best Work Bags for Women Under $200: 4 Picks With a Laptop Pocket',seo_title='Best Work Bags for Women Under $200: 4 Picks (2026)',
 meta_description='Best work bags for women under $200, from a $88 nylon tote to a 16 inch laptop backpack. Compared by laptop fit, weight, material and price.',focus_keyword='work bag for women under 200',category=10),c))

for meta,c in pages:
    open(os.path.join(OUT,meta['slug']+'.html'),'w').write(c)
    open(os.path.join(OUT,meta['slug']+'.json'),'w').write(json.dumps(meta,indent=1,ensure_ascii=False))
    print(meta['slug'],len(meta['seo_title']),len(meta['meta_description']))
