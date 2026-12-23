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
DISC=P('Buying Assistant is '+A('/affiliate-disclosure/','reader supported')+'. When you buy through links on our site, we may earn a commission at no extra cost to you.')
FAQ=lambda qa:H2('FAQ')+''.join(H3(q)+P(a) for q,a in qa)
L=dict(totes='/best/best-work-totes-for-women/',nylon='/best/nylon-laptop-totes/',bp='/best/work-backpacks-for-women/',pi='/best/personal-item-bags-with-trolley-sleeve/',
 shoe='/best/weekender-bags-with-shoe-compartment/',nwk='/best/nylon-weekender-bags-for-women/',lwk='/best/leather-weekender-bags-for-women/',
 t16='/16-inch-laptop-tote/',trip3='/3-day-trip-packing-list/',delta='/delta-personal-item-size/',luka='/reviews/calpak-luka-duffel-review/',
 cuyana='/reviews/cuyana-system-tote-review/',dakota='/reviews/dagne-dover-dakota-backpack-review/')
pages=[]
# 1. 17 inch laptop tote
c=P('Sizes based on brand specs published on official sites. Check your own laptop model before you buy.')+DISC
c+=P('The short answer: most 17 inch laptops are about 15 to 16 inches wide and 10 to 11 inches deep, so a 17 inch laptop tote needs a laptop pocket of at least about 16.5 x 11.5 inches. Many premium work totes stop at 16 inch laptops, so only buy a tote where the brand clearly says it fits a 17 inch laptop.')
c+=H2('How big is a 17 inch laptop?')
c+=P('The 17 inches is the screen, measured corner to corner. The laptop body is wider than it is tall, and it varies a lot by brand. Thin models are close to a 16 inch laptop in size. Gaming and workstation models are wider, thicker and heavier.')
c+=P('Find your model on the maker\'s website and write down 3 numbers: width, depth and thickness. Add your case or sleeve if you use one.')
c+=H2('17 inch vs 16 inch laptop: why your bag may not fit')
c+=TABLE(['','16 inch laptop','17 inch laptop (typical)'],[['Width','About 14 in (16 inch MacBook Pro: 14.01 in)','About 15 to 16 in'],['Depth','About 9.8 in','About 10 to 11 in'],['Tote pocket you need','At least 14.5 x 10.5 in','At least 16.5 x 11.5 in']])
c+=P('A tote that says "fits up to 16 inch laptops" will usually be too narrow for a 17 inch laptop. See our '+A(L['t16'],'16 inch laptop tote sizing guide')+' for how we measure.')
c+=H2('The 4 things to check on a 17 inch laptop tote')
c+=H3('1. Stated laptop fit')+P('The brand should say 17 inches on the product page. Do not guess from the outside size.')
c+=H3('2. Pocket width')+P('Your laptop width plus about half an inch. More if you use a case.')
c+=H3('3. Total weight')+P('A 17 inch laptop often weighs 3 to 6 lb. Add a 2 to 3 lb tote and the load gets heavy fast. A light nylon tote helps.')
c+=H3('4. Handle drop')+P('With this much weight, carry it on the shoulder. Look for a handle drop of about 9 inches or more.')
c+=H2('Tote or backpack for a 17 inch laptop?')
c+=P('If you walk or take transit with a heavy 17 inch laptop, a backpack is easier on your shoulders. If you mostly drive, a tote looks more polished. Read our '+A('/laptop-tote-vs-backpack-for-work/','laptop tote vs backpack guide')+' to decide.')
c+=P('For 16 inch laptops, see our comparisons of '+A(L['totes'],'work totes with a laptop compartment')+', '+A(L['nylon'],'nylon laptop totes')+' and '+A(L['bp'],'work backpacks for women')+'.')
c+=FAQ([('Will a 17 inch laptop fit in a 16 inch laptop bag?','Usually not. Most 17 inch laptops are about 1 to 2 inches wider than a 16 inch MacBook Pro.'),
 ('What size tote do I need for a 17 inch laptop?','A tote with a laptop pocket of at least about 16.5 x 11.5 inches, or one the brand says fits 17 inch laptops.'),
 ('Is a 17 inch laptop too heavy for a tote?','It can be. Many 17 inch laptops weigh 3 to 6 lb. If you carry it every day, a backpack spreads the weight better.')])
pages.append((dict(slug='17-inch-laptop-tote',title_h1='17 Inch Laptop Tote: What Size Do You Need?',seo_title='17 Inch Laptop Tote: What Size You Need (Sizing Guide)',
 meta_description='17 inch laptop tote sizing: the pocket size you need, why 16 inch totes are too small, and what to check before you buy.',focus_keyword='laptop tote for women 17 inch',category=10),c))
# 2. duffle vs weekender
c=DISC+P('The short answer: a weekender is a travel bag sized for 2 to 3 nights, usually with a structured shape, a trolley sleeve and often a laptop or shoe compartment. A duffle is a simpler, soft tube or barrel shaped bag used for travel and the gym. Many bags are sold under both names, so judge by size and features, not by the name.')
c+=H2('Weekender vs duffle at a glance')
c+=TABLE(['','Weekender bag','Duffle bag'],[['Main use','2 to 3 night trips','Gym, sports, travel'],['Shape','Structured, flat base','Soft, tube or barrel'],['Typical extras','Trolley sleeve, laptop sleeve, shoe compartment','Few pockets, sometimes a shoe pocket'],['Materials','Leather, canvas, nylon','Nylon, polyester, canvas'],['Look','Polished, good with work clothes','Casual, sporty']])
c+=H2('When to choose a weekender')
c+=UL(['You fly with a carry-on size bag and want it to sit on your suitcase handle.','You travel for work and need a laptop sleeve.','You want separate space for shoes and clean clothes.'])
c+=P('See our comparisons of '+A(L['shoe'],'weekender bags with a shoe compartment')+', '+A(L['nwk'],'nylon weekender bags')+' and '+A(L['lwk'],'leather weekender bags')+'.')
c+=H2('When to choose a duffle')
c+=UL(['You need a gym bag that can also work for a weekend away.','You want the lightest, cheapest option.','You pack soft clothes and do not carry a laptop.'])
c+=H2('What about "personal item" duffels?')
c+=P('Some small duffels are sized to fit under the plane seat, like the '+A(L['luka'],'Calpak Luka Duffel')+' at 16 x 12 x 8 inches. These work as a personal item on many airlines. See our '+A(L['pi'],'best personal item bags with a trolley sleeve')+'.')
c+=H2('What size do you need?')
c+=TABLE(['Trip','Bag size'],[['1 to 2 nights, under the seat','About 20 to 25 L'],['2 to 3 nights, carry-on','About 30 to 45 L'],['3+ nights or bulky clothes','45 L or more, may need to be checked']])
c+=P('Our '+A(L['trip3'],'3 day trip packing list')+' shows exactly what fits in one weekender.')
c+=FAQ([('Is a weekender bag the same as a duffle?','Not exactly. A weekender is usually more structured and has travel features like a trolley sleeve. A duffle is simpler and softer. Brands often use the names for the same bag.'),
 ('Can a weekender bag be a carry-on?','Most weekenders are carry-on size. Check the bag\'s dimensions against your airline\'s carry-on limit.'),
 ('Which is better for a business trip?','A weekender, because it usually has a laptop sleeve and looks more polished.')])
pages.append((dict(slug='duffle-vs-weekender-bag',title_h1='Duffle vs Weekender Bag: What Is the Difference?',seo_title='Duffle vs Weekender Bag: Differences and Which to Buy',
 meta_description='Duffle vs weekender bag: how they differ in shape, size and features, which is better for flights and work trips, and what size you need.',focus_keyword='duffle vs weekender bag',category=10),c))
# 3. pack personal item 5 days
c=DISC+P('The short answer: you can pack for 5 days in one personal item bag of about 20 to 25 liters if you wear your bulkiest outfit on the plane, pack 3 tops and 2 bottoms that mix together, bring one extra pair of shoes at most, and use packing cubes. Check your airline\'s personal item size first, because limits differ a lot.')
c+=H2('Step 1: check your airline\'s size')
c+=P('Most US airlines allow a personal item of about 18 x 14 x 8 inches, but some are smaller and some give no exact size. See our '+A(L['delta'],'Delta personal item guide')+' for an example of how the rules work.')
c+=H2('Step 2: pick the right bag')
c+=UL(['About 20 to 25 L capacity.','Soft sides, so it can flex under the seat.','A trolley sleeve, so it rides on a suitcase or another bag.','A wide opening so you can see everything.'])
c+=P('For example, the '+A(L['luka'],'Calpak Luka Duffel')+' is 16 x 12 x 8 inches and 25 L, with a separate shoe compartment. See more in our '+A(L['pi'],'personal item bag comparison')+'.')
c+=H2('5 day personal item packing list')
c+=H3('Clothes')+UL(['3 tops that match both bottoms','2 bottoms (wear a third on the plane)','1 light layer, like a cardigan','5 sets of underwear and socks','1 sleep outfit'])
c+=H3('Shoes')+UL(['Wear your bulkiest pair','Pack 1 flat pair at most'])
c+=H3('Toiletries')+UL(['Liquids in travel size bottles, in a clear bag that meets TSA rules','Solid options (shampoo bar, solid deodorant) to save liquid space'])
c+=H3('Tech')+UL(['Phone, charger and a short cable','Laptop or tablet only if you need it'])
c+=H2('Step 3: pack it')
c+=UL(['Roll soft clothes and put them in 1 or 2 packing cubes.','Shoes go in the bottom or in the shoe compartment.','Fill shoe gaps with socks.','Put liquids and tech on top so they are easy to take out at security.'])
c+=H2('Step 4: test it at home')
c+=P('Measure the bag fully packed. A soft bag can bulge past the limit when full. If it is over, take out 1 item and try again.')
c+=P('Going for a shorter trip? See our '+A(L['trip3'],'3 day trip packing list')+'.')
c+=FAQ([('Can you really pack for 5 days in a personal item?','Yes, with a bag of about 20 to 25 L, mix and match clothes and wearing your bulkiest items on the plane.'),
 ('What size bag is best for a 5 day personal item trip?','About 20 to 25 L, soft sided, within your airline\'s personal item limit.'),
 ('How many outfits do I need for 5 days?','3 tops and 2 to 3 bottoms that all match give you more than 5 outfits.')])
pages.append((dict(slug='pack-personal-item-5-days',title_h1='How to Pack a Personal Item for 5 Days',seo_title='How to Pack a Personal Item for 5 Days (Packing List)',
 meta_description='How to pack a personal item for 5 days: the bag size you need, a full packing list, and how to make it all fit under the seat.',focus_keyword='how to pack a personal item for 5 days',category=11),c))
# 4. tote vs backpack
c=DISC+P('The short answer: choose a backpack if you walk, cycle or take transit with a heavy laptop, because it spreads the weight across both shoulders. Choose a tote if you mostly drive, want a more polished look, or carry a light laptop. A convertible tote backpack gives you both, but usually does each job less well.')
c+=H2('Laptop tote vs backpack at a glance')
c+=TABLE(['','Laptop tote','Work backpack'],[['Comfort with a heavy laptop','Lower, all on one shoulder','Higher, on both shoulders'],['Look in the office','More polished','More casual, depends on material'],['Access','Easy, open from the top','Take it off to reach things'],['Security','Often open or magnetic top','Usually zips shut'],['Travel','Good with a trolley sleeve','Good, hands free']])
c+=H2('Choose a tote if...')
c+=UL(['You drive or your walk is short.','Your laptop weighs under about 3.5 lb.','You meet clients and want a polished bag.'])
c+=P('A zip top is worth it for security. The '+A(L['cuyana'],'Cuyana System Zipper Tote')+' fits a 15 to 16 inch laptop and weighs 2.5 lb. See our '+A(L['totes'],'best work totes for women')+' and '+A(L['nylon'],'lighter nylon laptop totes')+'.')
c+=H2('Choose a backpack if...')
c+=UL(['You walk or take transit every day.','You carry a 16 inch laptop or larger (a 16 inch MacBook Pro is 4.7 lb).','You want both hands free.'])
c+=P('The '+A(L['dakota'],'Dagne Dover Dakota Backpack')+' fits most laptops up to 16 inches in its Large size. See our '+A(L['bp'],'best work backpacks for women')+'.')
c+=H2('What about convertible tote backpacks?')
c+=P('A convertible tote backpack has handles and hideaway straps. It is useful if your days change a lot. The trade off: straps are often thinner than on a real backpack, and the bag can look less tidy as a tote.')
c+=H2('Your shoulders matter')
c+=P('Weigh everything you carry: laptop, charger, bag, lunch. If the total is over about 7 lb and you carry it for more than 20 minutes, a backpack is usually the more comfortable choice.')
c+=FAQ([('Is a backpack or tote better for a laptop?','A backpack is better for comfort and protection. A tote is better for a polished look and quick access.'),
 ('Can a tote bag hurt your shoulder?','Carrying a heavy tote on one shoulder every day can be uncomfortable. Keep the total weight down or switch shoulders often.'),
 ('Are work backpacks professional?','Leather and neoprene work backpacks in plain colors look professional in most offices.')])
pages.append((dict(slug='laptop-tote-vs-backpack-for-work',title_h1='Laptop Tote vs Backpack for Work: Which Is Better?',seo_title='Laptop Tote vs Backpack for Work: Which Is Better?',
 meta_description='Laptop tote vs backpack for work: comfort, look, security and weight compared, so you can choose the right work bag for your commute.',focus_keyword='laptop tote vs backpack',category=10),c))
for m,c in pages:
    open(os.path.join(OUT,m['slug']+'.html'),'w').write(c); open(os.path.join(OUT,m['slug']+'.json'),'w').write(json.dumps(m,indent=1))
    import re; print(m['slug'],len(re.sub('<[^>]+>',' ',c).split()),'words',len(m['seo_title']),len(m['meta_description']))
