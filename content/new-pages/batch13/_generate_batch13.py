# Batch 13: high-volume, low-difficulty keywords from OpenSEO (Dec 25, 2026).
# Airline limits from the airline pages checked Dec 23, 2026. Prices checked on brand stores Dec 25, 2026.
import json,os,sys
OUT=sys.argv[1]
P=lambda t:f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n'
H2=lambda t:f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->\n\n'
H3=lambda t:f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{t}</h3>\n<!-- /wp:heading -->\n\n'
A=lambda h,t:f'<a href="{h}">{t}</a>'
EXT=lambda u,t:f'<a href="{u}" rel="nofollow noopener" target="_blank">{t}</a>'
GO=lambda s,pg,t='Check the price':f'<a href="/go/{s}/?sub={pg}" rel="sponsored nofollow noopener" target="_blank">{t}</a>'
def UL(i): return '<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item -->\n<li>{x}</li>\n<!-- /wp:list-item -->' for x in i)+'</ul>\n<!-- /wp:list -->\n\n'
def T(h,rows):
    return '<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>'+''.join(f'<th>{c}</th>' for c in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></figure>\n<!-- /wp:table -->\n\n'
fits=lambda d,l: all(x<=y for x,y in zip(sorted(d,reverse=True),sorted(l,reverse=True)))
DISC=P('Buying Assistant is '+A('/affiliate-disclosure/','reader supported')+'. When you buy through links on our site, we may earn a commission at no extra cost to you.')
FAQ=lambda qa:H2('FAQ')+''.join(H3(q)+P(a) for q,a in qa)
BAGS=[('Calpak Luka Duffel','16 x 12 x 8 in',(16,12,8),'calpak-luka-duffel'),('Away The Everywhere Bag','16.3 x 10.2 x 7.3 in',(16.3,10.2,7.3),'away-the-everywhere-bag'),
 ('Béis The Mini Weekender','16.14 x 15.75 x 7.87 in',(16.14,15.75,7.87),'beis-the-mini-weekender'),('Lo & Sons Sherborn Weekender Duffel','18 x 13.75 x 8 in',(18,13.75,8),'lo-sons-sherborn-weekender-duffel'),
 ('Travelpro Maxlite 5 Rolling Underseat','17.5 x 14.5 x 8.5 in',(17.5,14.5,8.5),None),('Samsonite Theorym Underseater','18 x 14 x 9 in',(18,14,9),None),
 ('Longchamp Le Pliage Original L Travel Bag','17.7 x 13.8 x 9.1 in',(17.7,13.8,9.1),'longchamp-le-pliage-original-l-travel-bag'),('Béis The Weekender','17.91 x 15.75 x 9.84 in',(17.91,15.75,9.84),'beis-the-weekender'),
 ('Quince Voyage Nylon Weekender','19.5 x 14.75 x 9.5 in',(19.5,14.75,9.5),'quince-voyage-nylon-dual-compartment-weekender'),('Away The Weekender','20.9 x 11.8 x 9.4 in',(20.9,11.8,9.4),'away-the-weekender'),
 ('Quince Italian Leather Weekender','20.5 x 13 x 6.5 in',(20.5,13,6.5),'quince-italian-leather-triple-compartment-weekender'),('Lo & Sons Catalina Deluxe Large','18.5 x 18 x 9 in',(18.5,18,9),'lo-sons-catalina-deluxe-large-weekender')]
AIR=[('Spirit',(18,14,8),(22,18,10),'/spirit-personal-item-size/'),('Frontier',(18,14,8),(24,16,10),'/frontier-personal-item-size/'),('American Airlines',(18,14,8),(22,14,9),'/american-airlines-personal-item-size/'),
 ('Allegiant',(18,14,8),(22,16,10),'/allegiant-personal-item-size/'),('JetBlue',(17,13,8),(22,14,9),'/jetblue-personal-item-size/'),('United',(17,10,9),(22,14,9),'/united-personal-item-size/'),
 ('Delta',None,(22,14,9),'/delta-personal-item-size/'),('Southwest',None,(24,16,10),'/southwest-personal-item-size/'),('Alaska Airlines',None,(22,14,9),'/alaska-airlines-personal-item-size/')]
def airfit(d):
    rows=[]
    for n,pi,co,u in AIR:
        p='No exact size (must fit under the seat)' if pi is None else ('Yes' if fits(d,pi) else 'Over on paper')
        rows.append([A(u,n),p,'Yes' if fits(d,co) else 'Over on paper'])
    return T(['Airline','As a personal item','As a carry-on'],rows)
pages=[]
def carry(key,name,full,co,co_txt,pi_txt,inc,rules,url,kw,cat=11):
    pg=f'{key}-carry-on-size'; L=(co); c=P(f'Rules checked on {full}\'s website on December 23, 2026. Airline rules change, so check {EXT(url,name+"\'s bag page")} before you fly.')+DISC
    c+=P(f'The short answer: the {name} carry-on size limit is {co_txt}, including handles and wheels. {inc} Your free personal item must be {pi_txt} or smaller.')
    c+=H2(f'{name} carry-on size and rules')+UL([f'Carry-on limit: {co_txt}, handles and wheels included.',f'Personal item limit: {pi_txt}.']+rules)
    c+=H2(f'Which bags fit the {name} carry-on limit?')+P(f'Here is how popular weekenders and underseat bags compare with the {name} limits, using each brand\'s stated size. "Over on paper" means at least one side is larger than the limit.')
    c+=T(['Bag','Brand size',f'{name} carry-on ({" x ".join(str(x) for x in co)} in)',f'{name} personal item (18 x 14 x 8 in)'],[[b[0],b[1],'Yes' if fits(b[2],co) else 'Over on paper','Yes' if fits(b[2],(18,14,8)) else 'Over on paper'] for b in BAGS])
    ok_pi=[b[0] for b in BAGS if fits(b[2],(18,14,8))]
    c+=P(f'On paper, {", ".join(ok_pi[:-1])} and {ok_pi[-1]} fit the free personal item limit, so you can skip the carry-on fee with them. Soft bags can squeeze a little, but measure yours packed. See '+A('/how-to-measure-carry-on-bag/','how to measure a carry-on')+'.')
    c+=H2(f'How to avoid paying for a carry-on on {name}')+UL(['Pack into one personal item that fits 18 x 14 x 8 inches. See the '+A('/best/personal-item-bags-with-trolley-sleeve/','best personal item bags')+'.','Choose a soft bag, not a hard shell: it fits the sizer more easily.','Wear your bulkiest shoes and jacket on the plane.','Read '+A('/pack-personal-item-5-days/','how to pack a personal item for 5 days')+'.'])
    c+=H2('Compare with other airlines')+P('See the '+A('/carry-on-size-by-airline/','carry-on size chart by airline')+' and the '+A('/personal-item-size-by-airline/','personal item size chart')+'.')
    c+=FAQ([(f'What is the {name} carry-on size?',f'{co_txt}, including handles and wheels.'),(f'Is a carry-on free on {name}?',inc),(f'What is the {name} personal item size?',f'{pi_txt}. It must fit under the seat in front of you.'),
            (f'Will a 22 inch suitcase fit {name}\'s carry-on limit?','A typical 22 x 14 x 9 inch carry-on suitcase is within '+name+'\'s '+co_txt.split(' (')[0]+' limit on paper, as long as the 22 inches includes the wheels and handle.')])
    pages.append((dict(slug=pg,title_h1=f'{name} Carry-On Size: Limits, Fees and Bags That Fit (2026)',seo_title=f'{name} Carry-On Size 2026: Limits and Bags That Fit',
      meta_description=f'{name} carry-on size is {co_txt.split(" (")[0]}, wheels and handles included. See the fee rules, the personal item limit and which bags fit.',focus_keyword=kw,category=cat),c))
carry('frontier','Frontier','Frontier Airlines',(24,16,10),'24 x 16 x 10 inches','14 x 18 x 8 inches','A carry-on bag costs extra unless your bundle includes it, and it may weigh no more than 35 lb.',
      ['A carry-on bag may weigh no more than 35 lb.','Limits include handles, wheels and straps.','1 personal item is included in every fare.'],'https://faq.flyfrontier.com/help/bags-seats-general-info-what-are-the-sizes-and-weight-limits-for-bags','frontier carry on size')
carry('spirit','Spirit','Spirit Airlines',(22,18,10),'22 x 18 x 10 inches (56 x 46 x 25 cm)','18 x 14 x 8 inches (45 x 35 x 20 cm)','A carry-on bag costs extra on most fares.',
      ['Limits include handles and wheels.','A bag larger than the personal item limit counts as a carry-on.','The personal item is included in your fare.'],'https://customersupport.spirit.com/en-us/category/article/KA-01535','spirit carry on size')
def product(slug,name,short,price_txt,store,specs,dims,go,src_link,src_name,pros,cons,alts,kw,faq):
    c=P(f'Price checked on {store} on December 25, 2026, and specs from the brand. This is a research based guide: we have not tested this bag in person yet.')+DISC+P('The short answer: '+short)
    c+=H2(f'{name} specs')+T(['Spec','Brand figure'],[[k,v] for k,v in specs])+P(GO(go,slug,f'Check the {name} price'))
    c+=H2(f'Is the {name} a personal item or a carry-on?')+P(f'At {dims[1]}, here is how the {name} compares with each US airline\'s published limits. Airline limits checked December 23, 2026.')+airfit(dims[0])
    c+=H2('What we like')+UL(pros)+H2('Watch out for')+UL(cons)
    c+=H2('Alternatives to consider')+UL(alts)+P(f'We compare the {name} with similar bags in {A(src_link,src_name)}.')
    c+=FAQ(faq)
    pages.append((dict(slug=slug,title_h1=f'{name}: Size, Specs and Airline Fit (2026)',seo_title=f'{name}: Size, Specs and Airline Fit (2026)'[:60],meta_description=None,focus_keyword=kw,category=10),c))
product('beis-mini-weekender','Béis Mini Weekender','the Béis Mini Weekender ($108) is a 32 liter soft weekender with a bottom shoe compartment, a padded pocket for up to a 16 inch laptop and a trolley pass-through. It is under 8 inches deep, but at 15.75 inches wide it is over the 14 inch side of most strict personal item limits on paper.',
  '$108','beistravel.com',[('Price','$108'),('Size','16.14 x 15.75 x 7.87 in'),('Capacity','32 L'),('Weight','3.11 lb'),('Laptop','Up to 16 in, padded pocket'),('Pockets','Bottom compartment for shoes, laptop pocket, trolley pass-through')],
  ((16.14,15.75,7.87),'16.14 x 15.75 x 7.87 inches'),'beis-the-mini-weekender','/best/weekender-bags-with-shoe-compartment/','our weekender bags with a shoe compartment comparison',
  ['A bottom compartment keeps shoes away from clothes.','Fits a laptop up to 16 inches.','Trolley pass-through for rolling luggage.','$10 less than the full size Béis Weekender.'],
  ['15.75 inches wide: over the 14 inch side of the Spirit, Frontier, American and Allegiant personal item limits on paper.','3.11 lb empty, heavier than the 2 lb Calpak Luka Duffel.'],
  [A('/reviews/calpak-luka-duffel-review/','Calpak Luka Duffel')+' ($138): 16 x 12 x 8 in, fits the 18 x 14 x 8 in limits on paper, no laptop sleeve.','Béis The Weekender ($118): 42 L, for longer trips in the overhead bin.',A('/away-everywhere-bag/','Away The Everywhere Bag')+': smaller, with a 16 inch laptop pocket.'],
  'beis mini weekender',[('Is the Béis Mini Weekender a personal item?','Béis sells it as a personal item, but at 16.14 x 15.75 x 7.87 inches it is over the 14 inch width of the 18 x 14 x 8 inch limits on paper. It suits airlines with no exact size, such as Delta, Southwest and Alaska.'),('How big is the Béis Mini Weekender?','16.14 x 15.75 x 7.87 inches and 32 liters, according to Béis.'),('Does the Béis Mini Weekender fit a laptop?','Yes. Béis says the padded pocket fits up to a 16 inch laptop.')])
product('away-everywhere-bag','Away Everywhere Bag','the Away Everywhere Bag ($198, some colors $138 on sale) is a 20 liter personal item bag with a padded pocket for up to a 16 inch laptop and a trolley sleeve. At 16.3 x 10.2 x 7.3 inches it fits every published US personal item limit we checked on paper.',
  '$198','awaytravel.com',[('Price','$198 ($138 in some colors on sale)'),('Size','16.3 x 10.2 x 7.3 in'),('Capacity','20 L'),('Weight','2.25 lb (2.75 lb with strap)'),('Laptop','Up to 16 in, padded exterior pocket'),('Pockets','Laptop pocket with magnetic zipper, zip and slip pockets, water bottle pocket, key clip, trolley sleeve')],
  ((16.3,10.2,7.3),'16.3 x 10.2 x 7.3 inches'),'away-the-everywhere-bag','/best/personal-item-bags-with-trolley-sleeve/','our personal item bags with a trolley sleeve comparison',
  ['Fits every published US personal item limit we checked, including United\'s tight 17 x 10 x 9 inches, on paper.','Padded pocket for up to a 16 inch laptop.','Trolley sleeve and water bottle pocket.'],['20 liters is small for more than a night or two.','No separate shoe compartment.'],
  [A('/reviews/calpak-luka-duffel-review/','Calpak Luka Duffel')+' ($138): adds a shoe compartment, no laptop sleeve.',A('/beis-mini-weekender/','Béis Mini Weekender')+' ($108): 32 L, but wider than strict limits.'],
  'away everywhere bag',[('Is the Away Everywhere Bag a personal item?','Yes on paper. At 16.3 x 10.2 x 7.3 inches it is within the personal item limits of United, American, Spirit, Frontier, JetBlue and Allegiant.'),('Does the Away Everywhere Bag fit a laptop?','Away says the padded exterior pocket fits up to a 16 inch laptop.'),('How much does the Away Everywhere Bag weigh?','2.25 lb, or 2.75 lb with the strap, according to Away.')])
product('monos-metro-backpack','Monos Metro Backpack','the Monos Metro Backpack ($182.75 on sale, list $215) is a slim 14 liter work backpack that fits up to a 15 inch laptop. At 16.5 x 11.2 x 6 inches it doubles as a personal item on most US airlines on paper, but not on United.',
  '$182.75','monos.com',[('Price','$182.75 on sale (list $215)'),('Size','16.5 x 11.2 x 6 in'),('Capacity','14 L'),('Weight','2.68 lb (nylon), 3.10 lb (vegan leather)'),('Laptop','Up to 15 in'),('Material','Nylon twill with vegan leather accents, or all vegan leather')],
  ((16.5,11.2,6),'16.5 x 11.2 x 6 inches'),'monos-metro-backpack','/best/work-backpacks-for-women/','our work backpacks for women comparison',
  ['Slim, polished shape for the office.','Fits up to a 15 inch laptop.','Works as a personal item on Spirit, Frontier, American, Allegiant and JetBlue on paper.'],['14 liters: a work bag, not a weekend bag.','11.2 inches wide: over United\'s 10 inch personal item width on paper.'],
  [A('/reviews/dagne-dover-dakota-backpack-review/','Dagne Dover Dakota Backpack')+' ($175): fits most laptops up to 16 inches.','Béis The Travel Backpack ($118): 28 L for overnight trips.'],
  'monos metro backpack',[('Is the Monos Metro Backpack a personal item?','On paper yes for Spirit, Frontier, American, Allegiant and JetBlue. It is 11.2 inches wide, over United\'s 10 inch limit.'),('What size laptop fits the Monos Metro Backpack?','Monos says up to 15 inches.'),('How big is the Monos Metro Backpack?','16.5 x 11.2 x 6 inches and 14 liters.')])
for m,c in pages:
    if not m['meta_description']: m['meta_description']=f"{m['title_h1'].split(':')[0]} size, weight, laptop fit and price, plus whether it fits each US airline's personal item and carry-on limits."
    open(os.path.join(OUT,m['slug']+'.html'),'w').write(c); json.dump(m,open(os.path.join(OUT,m['slug']+'.json'),'w'),indent=1,ensure_ascii=False)
    print(m['slug'],len(m['seo_title']),len(m['meta_description']))
# Luka review upgrade section
luka=H2('Is the Calpak Luka Duffel a personal item on every airline?')+P('Calpak lists the Luka Duffel at 16 x 12 x 8 inches. Here is how that compares with each US airline\'s published limits, checked December 23, 2026. The price was $138 on calpaktravel.com on December 25, 2026.')+airfit((16,12,8))+P('On paper it fits as a personal item on Spirit, Frontier, American, Allegiant and JetBlue. On United it is 12 inches wide, over the 10 inch limit, so it may count as a carry-on there. For more options see '+A('/away-everywhere-bag/','the Away Everywhere Bag')+' and '+A('/beis-mini-weekender/','the Béis Mini Weekender')+'.')
open(os.path.join(OUT,'_luka_section.html'),'w').write(luka)
