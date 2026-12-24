# Money pages built from product data already researched on buyingasst comparisons (brand sites, Nov 30 and Dec 14, 2026).
import json,os,sys
OUT=sys.argv[1]
P=lambda t:f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n'
H2=lambda t:f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->\n\n'
H3=lambda t:f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{t}</h3>\n<!-- /wp:heading -->\n\n'
def UL(items): return '<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)+'</ul>\n<!-- /wp:list -->\n\n'
def TABLE(head,rows):
    h=''.join(f'<th>{c}</th>' for c in head); b=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></figure>\n<!-- /wp:table -->\n\n'
A=lambda h,t:f'<a href="{h}">{t}</a>'
GO=lambda slug,page,pos,t='Check price':f'<a href="/go/{slug}/?sub={page}_{pos}" rel="sponsored nofollow noopener" target="_blank">{t}</a>'
DISC=P('Buying Assistant is '+A('/affiliate-disclosure/','reader supported')+'. When you buy through links on our site, we may earn a commission at no extra cost to you. '+A('/how-we-compare/','Brands cannot pay for a spot on this list')+'.')
FAQ=lambda qa:H2('FAQ')+''.join(H3(q)+P(a) for q,a in qa)
S=json.load(open(sys.argv[2]))
def fits(d,l): return all(x<=y for x,y in zip(sorted(d,reverse=True),sorted(l,reverse=True)))
LIM=[('United, American, Delta, JetBlue, Alaska',(22,14,9)),('Spirit',(22,18,10)),('Allegiant',(22,16,10)),('Southwest, Frontier',(24,16,10))]
pages=[]

# ---------- 1. Best carry-on weekender bags
PG='best-carry-on-weekender-bags'
B=[ # name, dims, pick label, why
 ("Lo & Sons Sherborn Weekender Duffel",(18,13.75,8),"Best overall: fits every carry-on limit","At 18 x 13.75 x 8 inches it is one of only 2 picks in our list that stay inside 22 x 14 x 9 inches on every side, and it is the lightest at 2.31 lb. It has a hidden bottom shoe compartment and a padded pocket for up to a 15 inch laptop."),
 ("Away The Weekender",(20.9,11.8,9.4),"Best for a 16 inch laptop and easy returns","38 liters, a padded pocket for up to a 16 inch laptop and a trolley sleeve. On paper it is 0.4 inch deeper than 9 inches, so it can fail a strict sizer when packed full; it is soft nylon and fits Spirit, Allegiant, Southwest and Frontier limits on paper."),
 ("Quince Italian Leather Triple Compartment Weekender",(20.5,13,6.5),"Best leather carry-on that fits","At 13 x 20.5 x 6.5 inches it fits the 22 x 14 x 9 inch limit on paper, in top grain Italian leather, for $240. The trade off is weight: 4.3 lb before you pack."),
 ("Béis The Weekender",(17.91,15.75,9.84),"Best value for Spirit, Allegiant, Southwest and Frontier","42 liters with a bottom shoe compartment, a 16 inch laptop pocket and a trolley pass-through for $118. At 15.75 inches wide it is over the 14 inch side of the 22 x 14 x 9 inch limit on paper, so it suits airlines with larger limits."),
 ("Quince Voyage Nylon Dual Compartment Weekender",(19.5,14.75,9.5),"Best budget pick with a shoe compartment","$128 with a bottom zip shoe compartment, a padded laptop sleeve and a luggage sleeve. Quince does not list all specs; the 14.75 x 19.5 x 9.5 inch size and about 4 lb come from a Pack Hacker listing."),
 ("Longchamp Le Pliage Original L Travel Bag",(17.7,13.8,9.1),"Best foldable carry-on","Folds flat when empty, so it also works as a spare bag. 30 liters at 17.7 x 13.8 x 9.1 inches, only 0.1 inch over the 9 inch depth on paper. No laptop sleeve."),
 ("Lo & Sons Catalina Deluxe Large Weekender",(18.5,18,9),"Best for packing the most","49 liters with a bottom shoe compartment and a luggage sleeve, at 2.6 lb. At 18 inches tall it only fits the Spirit limit on paper, so it is a bag for road trips or airlines with large bins."),
]
c=P('Prices and specs come from each brand\'s official US site, checked between November 30 and December 14, 2026. Prices change, so check the current price. Airline limits checked on December 24, 2026.')+DISC
c+=P('The short answer: the best carry-on weekender bag for most women is the Lo &amp; Sons Sherborn Weekender Duffel, because it fits the 22 x 14 x 9 inch carry-on limit of United, American, Delta, JetBlue and Alaska on every side, and at 2.31 lb it is the lightest bag in our research. For a 16 inch laptop and easy returns, choose the Away Weekender. For the lowest price with a shoe compartment, choose the Béis Weekender ($118), as long as your airline allows a wider bag.')
c+=P('We compared 7 soft weekender bags against the carry-on limits of 9 US airlines, using each brand\'s own measurements. We have not tested these bags in person yet. Many weekenders are sold as carry-on bags but are wider or deeper than the most common limit, so we show exactly which limits each one fits on paper.')
c+=H2('Compare at a glance')
rows=[]
for i,(n,d,lab,why) in enumerate(B,1):
    s=S[n]; rows.append([f'{i}. {n}',lab.split(':')[0],s['Price'],s['Dimensions'],s['Weight'],s['Laptop fit'],GO(s['go'],PG,f'row{i}')])
c+=TABLE(['Bag','Best for','Price','Dimensions','Weight','Laptop fit','Shop'],rows)
c+=H2('Which carry-on limits does each bag fit?')
c+=P('"Yes" means the brand\'s stated size is within the airline\'s limit on all 3 sides. A soft bag that is a little over can still squeeze into a sizer when it is not packed full, but the airline decides at the gate. See the '+A('/carry-on-size-by-airline/','carry-on size chart by airline')+' for each rule.')
c+=TABLE(['Bag']+[l[0]+f' ({" x ".join(str(x) for x in l[1])} in)' for l in LIM],[[n]+['Yes' if fits(d,l[1]) else 'Over on paper' for l in LIM] for n,d,_,_ in B])
c+=H2('The best carry-on weekender bags')
for i,(n,d,lab,why) in enumerate(B,1):
    s=S[n]
    c+=H3(f'{i}. {n}: {lab.split(": ")[0]}')
    c+=P(why)
    c+=UL([f'Price: {s["Price"]}',f'Size: {s["Dimensions"]}',f'Weight: {s["Weight"]}',f'Laptop: {s["Laptop fit"]}',f'Pockets: {s.get("Pockets") or s.get("Material")}'])
    c+=P(GO(s['go'],PG,f'pick{i}',f'Check the {n} price'))
c+=H2('How to choose a carry-on weekender')
c+=UL(['Check your airline first. 22 x 14 x 9 inches is the most common limit, but Southwest and Frontier allow 24 x 16 x 10 inches.','Measure the bag packed. Soft bags grow 1 to 2 inches when full. Our guide on '+A('/how-to-measure-carry-on-bag/','how to measure a carry-on bag')+' shows how.','A shoe compartment keeps shoes away from clothes. See our '+A('/best/weekender-bags-with-shoe-compartment/','weekender bags with a shoe compartment')+'.','A trolley sleeve lets the bag ride on a rolling suitcase.','Pick the size for your trip. Read '+A('/weekender-bag-size/','what size weekender bag you need')+'.'])
c+=P('More picks: '+A('/best/nylon-weekender-bags-for-women/','nylon weekender bags')+', '+A('/best/leather-weekender-bags-for-women/','leather weekender bags')+' and, for under the seat, the '+A('/best/personal-item-bags-with-trolley-sleeve/','best personal item bags')+'.')
c+=H2('How we chose')
c+=P('We started with the weekender bags in our nylon, leather and shoe compartment comparisons, then kept the soft bags that brands sell for travel and that list their dimensions. We compared each brand\'s stated size with the carry-on limits on 9 US airline websites. Prices and specs come from the brands\' official US sites. We have not tested these bags in person yet; when we do, we will say so on this page. Read '+A('/how-we-compare/','how we compare')+'.')
c+=FAQ([('What is the best carry-on weekender bag for women?','In our research, the Lo &amp; Sons Sherborn Weekender Duffel, because it fits the 22 x 14 x 9 inch carry-on limit on every side and weighs 2.31 lb.'),
 ('Is a weekender bag a carry-on?','Usually, but check the size. Several popular weekenders are wider or deeper than 22 x 14 x 9 inches on paper.'),
 ('Which weekender bags fit United\'s carry-on limit?','Of our picks, the Lo &amp; Sons Sherborn and the Quince Italian Leather Weekender fit 22 x 14 x 9 inches on paper. The Away Weekender and Longchamp Le Pliage L are just under half an inch over in depth.'),
 ('What size weekender is allowed on Southwest?','Up to 24 x 16 x 10 inches. Every pick except the Lo &amp; Sons Catalina Deluxe Large fits that on paper.')])
pages.append((dict(slug=PG,title_h1='Best Carry-On Weekender Bags for Women: 7 Picks That Fit the Overhead Bin',seo_title='Best Carry-On Weekender Bags for Women: 7 Picks (2026)',
 meta_description='Best carry-on weekender bags for women, checked against 9 US airline size limits. See which bags really fit 22 x 14 x 9 inches and which do not.',focus_keyword='carry on weekender bag',category=11),c))

# ---------- 2. Best travel totes with a trolley sleeve
PG='best-travel-totes-with-trolley-sleeve'
T=[
 ("MZ Wallace Large Metro Tote Deluxe","Best overall","The lightest tote in our list at 2.0 lb, with a padded sleeve for up to a 15 inch laptop, 9 inch handles plus a crossbody strap, and a trolley sleeve. Recycled quilted nylon with Italian leather trim, $295."),
 ("Lo & Sons O.G. 2 Laptop Tote","Best for work plus travel","A nylon tote with a separate shoe pocket and a trolley sleeve, so it works for the office and for a flight. The padded sleeve is 13 inches; Lo &amp; Sons says some 14 to 15 inch laptops fit the main compartment. $378."),
 ("Béis The Commuter Tote","Best value","$138 with a 13 inch padded laptop pocket, a hidden phone pocket, a bottle pocket, a key leash and a trolley pass-through. Weighs 2 lb."),
 ("Monos Metro Tote","Best structured tote","Vegan leather that keeps its shape, a 14 inch laptop sleeve and a trolley sleeve. 2.7 lb, $245."),
 ("MZ Wallace Medium Metro Tote Deluxe","Best for small laptops","Smaller and lighter at 1.8 lb, with a luggage sleeve, 6 interior and 5 exterior pockets and a removable pouch. Fits up to a 13 inch laptop, $275."),
 ("MZ Wallace Large Metro Travel Tote","Best for an overnight trip","A larger travel tote at 14.6 x 11 x 14.2 inches, with 6 interior and 9 exterior pockets, 2 bottle pockets, 3 detachable pouches and a luggage sleeve. Fits up to a 14 inch laptop, $345."),
]
c=P('Prices and specs come from each brand\'s official US site, checked between November 30 and December 14, 2026. Prices change, so check the current price.')+DISC
c+=P('The short answer: the best travel tote with a trolley sleeve for most women is the MZ Wallace Large Metro Tote Deluxe: it is the lightest at 2.0 lb, fits up to a 15 inch laptop and has a crossbody strap. For one tote that works at the office and on a plane, choose the Lo &amp; Sons O.G. 2, which adds a shoe pocket. For the lowest price, choose the Béis Commuter Tote ($138).')
c+=P('We compared 6 travel totes that have a trolley sleeve or pass-through, using each brand\'s own weight, laptop fit and pockets. We have not tested these totes in person yet.')
c+=H2('Compare at a glance')
c+=TABLE(['Tote','Best for','Price','Weight','Laptop fit','Shop'],[[f'{i}. {n}',lab,S[n]['Price'],S[n]['Weight'],S[n]['Laptop fit'],GO(S[n]['go'],PG,f'row{i}')] for i,(n,lab,_) in enumerate(T,1)])
c+=H2('The best travel totes with a trolley sleeve')
for i,(n,lab,why) in enumerate(T,1):
    s=S[n]; c+=H3(f'{i}. {n}: {lab}')+P(why)
    c+=UL([f'Price: {s["Price"]}',f'Weight: {s["Weight"]}',f'Laptop: {s["Laptop fit"]}']+([f'Material: {s["Material"]}'] if s.get('Material') else [])+([f'Pockets: {s["Pockets"]}'] if s.get('Pockets') else []))
    c+=P(GO(s['go'],PG,f'pick{i}',f'Check the {n} price'))
c+=H2('Will a travel tote fit under the seat?')
c+=P('Most of these totes are sold as work and travel bags, not as personal items with a set size, so check your airline. A soft tote packed lightly usually fits under the seat on airlines with an 18 x 14 x 8 inch limit. United is stricter at 9 x 10 x 17 inches. See the '+A('/personal-item-size-by-airline/','personal item size chart by airline')+' and our '+A('/underseat-bag-dimensions/','underseat bag dimensions guide')+'.')
c+=H2('How to choose a travel tote')
c+=UL(['Trolley sleeve: a strap or pocket on the back that slides over a suitcase handle.','Zip top: keeps things in place in the overhead bin or under the seat.','Laptop fit: check the brand\'s stated size against your laptop. See our '+A('/16-inch-laptop-tote/','16 inch laptop tote guide')+'.','Weight: nylon is lighter than leather. Read '+A('/nylon-vs-leather-tote/','nylon vs leather tote')+'.'])
c+=P('More picks: '+A('/best/best-work-totes-for-women/','work totes with a laptop compartment')+', '+A('/best/nylon-laptop-totes/','nylon laptop totes')+' and the '+A('/best/personal-item-bags-with-trolley-sleeve/','best personal item bags with a trolley sleeve')+'.')
c+=H2('How we chose')
c+=P('We looked at the totes in our work tote and nylon tote comparisons and kept those that brands list with a trolley sleeve, luggage sleeve or pass-through. Prices and specs come from the brands\' official US sites. We have not tested these totes in person yet; when we do, we will say so on this page. Read '+A('/how-we-compare/','how we compare')+'.')
c+=FAQ([('What is a trolley sleeve on a tote?','A strap or pocket on the back of the bag that slides over the handle of a rolling suitcase, so the tote rides on top.'),
 ('What is the best travel tote with a trolley sleeve?','In our research, the MZ Wallace Large Metro Tote Deluxe: 2.0 lb, up to a 15 inch laptop and a crossbody strap.'),
 ('Is a travel tote a personal item?','Yes, if it fits your airline\'s personal item size and goes under the seat in front of you.')])
pages.append((dict(slug=PG,title_h1='Best Travel Totes With a Trolley Sleeve: 6 Picks for Work and Flights',seo_title='Best Travel Tote With Trolley Sleeve: 6 Picks (2026)',
 meta_description='Best travel totes with a trolley sleeve for women, compared by weight, laptop fit, pockets and price. Picks from MZ Wallace, Lo & Sons, Béis and Monos.',focus_keyword='travel tote with trolley sleeve',category=11),c))

for meta,c in pages:
    open(os.path.join(OUT,meta['slug']+'.html'),'w').write(c)
    open(os.path.join(OUT,meta['slug']+'.json'),'w').write(json.dumps(meta,indent=1,ensure_ascii=False))
    print(meta['slug'],len(meta['seo_title']),len(meta['meta_description']))
