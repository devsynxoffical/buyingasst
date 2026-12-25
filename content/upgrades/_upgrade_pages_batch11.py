# Batch 11: add unique data sections (airline fit matrices, laptop fit charts) to low-ranking pages.
# Dimensions come from content/new-pages/money/product-specs-from-site.json (brand specs). Airline limits checked Dec 23-24, 2026.
import json,sys
S=json.load(open(sys.argv[1]))
P=lambda t:f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n'
H2=lambda t:f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->\n\n'
H3=lambda t:f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{t}</h3>\n<!-- /wp:heading -->\n\n'
A=lambda h,t:f'<a href="{h}">{t}</a>'
def UL(items): return '<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)+'</ul>\n<!-- /wp:list -->\n\n'
def TABLE(head,rows):
    h=''.join(f'<th>{c}</th>' for c in head); b=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></figure>\n<!-- /wp:table -->\n\n'
fits=lambda d,l: all(x<=y for x,y in zip(sorted(d,reverse=True),sorted(l,reverse=True)))
PI=[('American, Spirit, Frontier, Allegiant',(18,14,8)),('JetBlue',(17,13,8)),('United',(17,10,9))]
CO=[('Most US airlines (22 x 14 x 9 in)',(22,14,9)),('Southwest, Frontier (24 x 16 x 10 in)',(24,16,10))]
def matrix(bags,limits,note):
    head=['Bag','Brand size']+[f'{n} {"" if "in)" in n else "("+" x ".join(str(x) for x in l)+" in)"}'.strip() for n,l in limits]
    rows=[[n,txt]+(['Yes' if fits(d,l) else 'Over on paper' for _,l in limits] if d else ['Size not stated']*len(limits)) for n,txt,d in bags]
    return TABLE(head,rows)+P(note)
AIR=('Limits from each airline\'s website, checked December 23 and 24, 2026. "Yes" means the brand\'s stated size is within the limit on all 3 sides; soft bags can often squeeze a little, but gate agents measure the bag as it is. See the '
     +A('/personal-item-size-by-airline/','personal item size chart')+' and the '+A('/carry-on-size-by-airline/','carry-on size chart')+'.')
U={}
# 238 work backpacks: personal item fit
bp=[('Dagne Dover Dakota Backpack Large','13.25 x 5.25 x 17.5 in',(17.5,13.25,5.25)),('Béis The Travel Backpack','13.39 x 18.11 x 7.09 in',(18.11,13.39,7.09)),
    ('Monos Metro Backpack','16.5 x 11.2 x 6 in',(16.5,11.2,6)),('Lo & Sons Rowledge 2 Laptop Backpack','12.5 x 6.75 x 17 in',(17,12.5,6.75)),('Lo & Sons Melrose Laptop Backpack','16.25 x 13.5 x 6.75 in',(16.25,13.5,6.75))]
U[('cw_comparison',238)]=H2('Can you fly with these backpacks as a personal item?')+P('A work backpack that also fits under an airplane seat saves you a bag fee on budget airlines. Here is how each backpack\'s stated size compares with the personal item limits that US airlines publish.')+matrix(bp,PI,AIR)+P('The Béis Travel Backpack is 18.11 inches tall, just over the 18 inch limit on paper, so the Dakota, Monos Metro or a Lo &amp; Sons backpack is the safer choice on Spirit or Frontier. On Delta, Southwest and Alaska there is no exact personal item size: the bag only has to fit under the seat. Read '+A('/personal-item-bag-vs-backpack/','personal item bag vs backpack')+'.')
# 282 nylon weekenders
nw=[('Away The Weekender','20.9 x 11.8 x 9.4 in',(20.9,11.8,9.4)),('Quince Voyage Nylon Weekender','14.75 x 19.5 x 9.5 in (Pack Hacker listing)',(19.5,14.75,9.5)),
    ('Lo & Sons Sherborn Weekender Duffel','18 x 13.75 x 8 in',(18,13.75,8)),('MZ Wallace Large Metro Travel Tote','14.6 x 11 x 14.2 in',(14.6,14.2,11)),('Longchamp Le Pliage Original L Travel Bag','17.7 x 13.8 x 9.1 in',(17.7,13.8,9.1))]
U[('cw_comparison',282)]=H2('Which nylon weekenders fit as a carry-on or personal item?')+P('Brands call these bags carry-on size, but on paper most are a little over the common 22 x 14 x 9 inch limit. Here is each bag\'s stated size against airline limits.')+matrix(nw,CO+PI[:1],AIR)+P('The Lo &amp; Sons Sherborn is the only bag that fits every limit in this table on paper, including the 18 x 14 x 8 inch personal item limit. The Away Weekender, Quince Voyage and Longchamp L are 9.1 to 9.5 inches deep, just over 9, but within the 24 x 16 x 10 inch limit of Southwest and Frontier. The Longchamp Le Pliage L and MZ Wallace Large Metro Travel Tote are soft and fold flat, but their stated sizes are over that limit. For overhead bin rules, see '+A('/best-carry-on-weekender-bags/','the best carry-on weekender bags')+'.')
# 151 shoe compartment
sc=[('Béis The Weekender','17.91 x 15.75 x 9.84 in',(17.91,15.75,9.84)),('Lo & Sons Catalina Deluxe Large Weekender','18.5 x 18 x 9 in',(18.5,18,9)),('Calpak Luka Duffel','16 x 12 x 8 in',(16,12,8)),('Béis The Mini Weekender','16.14 x 15.75 x 7.87 in',(16.14,15.75,7.87))]
U[('cw_comparison',151)]=H2('Do these shoe compartment weekenders fit airline limits?')+P('A shoe compartment takes space, so check the bag\'s size against your airline before you pack it.')+matrix(sc,CO+PI[:2],AIR)+P('The Calpak Luka Duffel fits every personal item limit in this table on paper. The Béis Mini Weekender is under 8 inches deep but 15.75 inches wide, over the 14 inch width limit. The Lo &amp; Sons Catalina Deluxe Large is 18 inches high, over the 14 inch side of a 22 x 14 x 9 inch carry-on limit, and over the 16 inch side of a 24 x 16 x 10 inch limit too, so treat it as a car trip or checked bag. See '+A('/weekender-bag-size/','what size weekender bag you need')+'.')
# 185 leather
lw=[('Quince Italian Leather Triple Compartment Weekender','13 x 20.5 x 6.5 in',(20.5,13,6.5)),('Leatherology Harwood Weekender','Not stated by brand',None),('Beckett Simonon Birch Weekender Bag','Not stated by brand',None),('Tecovas Bartlett Large Weekender','21 x 11 x 11.5 in',(21,11.5,11)),('Von Baer Weekender','21.7 x 11.8 x 9.2 in',(21.7,11.8,9.2))]
U[('cw_comparison',185)]=H2('Which leather weekenders fit in the overhead bin?')+P('Leather does not squeeze like nylon, so the stated size matters more. Here is each bag against the two most common US carry-on limits.')+matrix(lw,CO,AIR)+P('The Quince leather weekender is within the common 22 x 14 x 9 inch limit. The Von Baer is 9.2 inches deep, slightly over 9 on paper, but within 24 x 16 x 10 inches. The Tecovas Bartlett Large is 11 by 11.5 inches on its short sides, over both limits, so treat it as a car or checked bag. Leatherology and Beckett Simonon do not state a size, so ask the brand before you fly. Read '+A('/nylon-vs-leather-tote/','nylon vs leather')+'.')
# 131 work totes: laptop fit chart
Y,N,M='Yes','No','Main compartment only'
lt=[('Cuyana System Zipper Tote 16-inch',[Y,Y,Y,Y],'15 to 16 in'),('MZ Wallace Large Metro Tote Deluxe',[Y,Y,Y,N],'Up to 15 in, padded sleeve'),('Lo & Sons O.G. 2 Laptop Tote',[Y,M,M,N],'13 in sleeve, some 14 to 15 in fit the main compartment'),
    ('Monos Metro Tote',[Y,Y,N,N],'14 in'),('Lo & Sons Trinity Laptop Tote (Large)',[Y,Y,Y,N],'Up to 15 in (Large)')]
U[('cw_comparison',131)]=H2('Laptop fit chart: which tote fits your laptop?')+P('Brands describe laptop fit in different ways. We turned each brand\'s stated fit into one chart. Measure your laptop with its case: a 14 inch screen is often a 12.5 to 13 inch wide body.')+TABLE(['Tote','13 in','14 in','15 in','16 in','Brand says'],[[n]+v+[b] for n,v,b in lt])+P('If you carry a 16 inch laptop, only the Cuyana System Zipper Tote 16-inch is made for it. For more options, see the '+A('/16-inch-laptop-tote/','16 inch laptop tote guide')+' and the '+A('/17-inch-laptop-tote/','17 inch laptop tote guide')+'.')
# 251 nylon laptop totes
nl=[('MZ Wallace Large Metro Tote Deluxe',[Y,Y,Y,N],'Up to 15 in, padded sleeve','2.0 lb'),('Lo & Sons O.G. 2 Laptop Tote',[Y,M,M,N],'13 in sleeve, some 14 to 15 in fit the main compartment','2.6 lb (M)'),
    ('Béis The Commuter Tote',[Y,N,N,N],'13 in padded pocket','2 lb'),('MZ Wallace Medium Metro Tote Deluxe',[Y,N,N,N],'Up to 13 in','1.8 lb'),('Baggallini La Paz Tote',['Not stated']*4,'Mid-size laptop, size not stated','1 lb 1 oz')]
U[('cw_comparison',251)]=H2('Nylon laptop tote fit and weight chart')+P('The point of a nylon laptop tote is a light bag. Here is each tote\'s stated laptop fit next to its empty weight, so you can see what you give up for a lighter bag.')+TABLE(['Tote','13 in','14 in','15 in','16 in','Brand says','Empty weight'],[[n]+v+[b,w] for n,v,b,w in nl])+P('For a 15 inch laptop, the MZ Wallace Large Metro Tote Deluxe is the lightest stated fit at 2 lb. For a 13 inch laptop, the MZ Wallace Medium is the lightest at 1.8 lb. On a budget, see our '+A('/best-work-bags-under-200/','work bags under $200')+'. Comparing materials? Read '+A('/nylon-vs-leather-tote/','nylon vs leather tote')+'.')
# 202 Delta guide
U[('posts',202)]=H2('Is a backpack a personal item on Delta?')+P('Yes, if it is small. Delta lists a small backpack as a personal item, and it must fit under the seat in front of you. Delta does not give a size, so a backpack that fits the strictest US personal item limits is the safest choice. Here is how some popular work and travel bags compare:')+TABLE(['Bag','Brand size','Under 18 x 14 x 8 in?','Under 22 x 14 x 9 in (Delta carry-on)?'],
 [[n,t,'Yes' if fits(d,(18,14,8)) else 'No','Yes' if fits(d,(22,14,9)) else 'No'] for n,t,d in [bp[0],bp[2],bp[4],bp[1],('Away The Everywhere Bag','16.3 x 10.2 x 7.3 in',(16.3,10.2,7.3)),('Calpak Luka Duffel','16 x 12 x 8 in',(16,12,8))]])+P('The 18 x 14 x 8 inch column is not a Delta rule. It is the limit American, Spirit, Frontier and Allegiant publish, and a useful guide for a bag that should fit under most seats. Flying Delta Connection on a plane with 50 seats or less? Only personal items go on board, so keep the bag small.')
for k,v in U.items(): print(k,len(v))
json.dump({f'{t}/{i}':v for (t,i),v in U.items()},open(sys.argv[2],'w'),ensure_ascii=False)
