# Batch 14: United and American carry-on size, MZ Wallace Metro Tote sizes, Dakota review airline fit.
# Reuses the helpers and bag list from batch 13. Airline limits checked Dec 23, 2026.
import json,os,sys
OUT=sys.argv[1]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','batch13','_generate_batch13.py')).read()
exec(src[src.find('P=lambda'):src.find('def carry(')])
def carry(key,name,full,co,co_txt,pi,pi_txt,inc,rules,url,kw,extra_faq=()):
    pg=f'{key}-carry-on-size'; pis=' x '.join(str(x) for x in pi)
    c=P(f'Rules checked on {full}\'s website on December 23, 2026. Airline rules change, so check {EXT(url,name+"\'s carry-on page")} before you fly.')+DISC
    c+=P(f'The short answer: the {name} carry-on size limit is {co_txt}, including handles and wheels. {inc} Your free personal item must be {pi_txt} or smaller.')
    c+=H2(f'{name} carry-on size and rules')+UL([f'Carry-on limit: {co_txt}, handles and wheels included.',f'Personal item limit: {pi_txt}.']+rules)
    c+=H2(f'Which bags fit the {name} carry-on limit?')+P(f'Here is how popular weekenders and underseat bags compare with the {name} limits, using each brand\'s stated size. "Over on paper" means at least one side is larger than the limit.')
    c+=T(['Bag','Brand size',f'{name} carry-on ({" x ".join(str(x) for x in co)} in)',f'{name} personal item ({pis} in)'],[[b[0],b[1],'Yes' if fits(b[2],co) else 'Over on paper','Yes' if fits(b[2],pi) else 'Over on paper'] for b in BAGS])
    ok=[b[0] for b in BAGS if fits(b[2],pi)]
    if not ok: txt=f'On paper, none of these bags fit the {name} personal item limit of {pis} inches. The closest is Away The Everywhere Bag at 16.3 x 10.2 x 7.3 inches, 0.2 inches over the 10 inch side, so a soft bag that compresses a little may still pass.'
    elif len(ok)==1: txt=f'On paper, only {ok[0]} fits the {name} personal item limit.'
    else: txt=f'On paper, {", ".join(ok[:-1])} and {ok[-1]} fit the {name} personal item limit.'
    c+=P(txt+' Soft bags can squeeze a little, but measure yours packed. See '+A('/how-to-measure-carry-on-bag/','how to measure a carry-on')+'.')
    c+=H2(f'Tips for flying {name} with carry-on bags')+UL(['Measure your bag packed, with wheels and handles, before you leave home.','Soft bags fit the sizer more easily than hard shells.','Put the heaviest items in the personal item you keep under the seat.','See the '+A('/best/personal-item-bags-with-trolley-sleeve/','best personal item bags')+' and the '+A('/best-underseat-luggage-with-wheels/','best underseat luggage with wheels')+'.'])
    c+=H2('Compare with other airlines')+P('See the '+A('/carry-on-size-by-airline/','carry-on size chart by airline')+', the '+A('/personal-item-size-by-airline/','personal item size chart')+' and the '+A(f'/{key}-personal-item-size/',f'{name} personal item size guide')+'.')
    c+=FAQ([(f'What is the {name} carry-on size?',f'{co_txt}, including handles and wheels.'),(f'Is a carry-on free on {name}?',inc),(f'What is the {name} personal item size?',f'{pi_txt}. It must fit under the seat in front of you.'),
            (f'Will a 22 inch suitcase fit {name}\'s carry-on limit?',f'A 22 x 14 x 9 inch carry-on suitcase matches {name}\'s limit exactly on paper, as long as the 22 inches includes the wheels and handle.')]+list(extra_faq))
    pages.append((dict(slug=pg,title_h1=f'{name} Carry-On Size: Limits, Rules and Bags That Fit (2026)',seo_title=(f'{name} Carry-On Size 2026: Limits and Bags That Fit' if len(name)<12 else f'{name} Carry-On Size 2026: Bags That Fit'),
      meta_description=f'{name} carry-on size is {co_txt.split(" (")[0]}, wheels and handles included. See the rules, the personal item limit and which bags fit.',focus_keyword=kw,category=11),c))
pages=[]
carry('united','United','United Airlines',(22,14,9),'9 x 14 x 22 inches (22 x 35 x 56 cm)',(17,10,9),'9 x 10 x 17 inches (22 x 25 x 43 cm)',
  'On most fares, yes. On most Basic Economy fares you can bring only the personal item, not a full size carry-on bag, so check your fare rules.',
  ['You get 1 free personal item on every fare.','On most Basic Economy fares only the personal item is allowed on board.','The personal item must fit under the seat in front of you.'],
  'https://www.united.com/en/us/fly/baggage/carry-on-bags.html','united carry on size',
  [('Can I bring a carry-on on United Basic Economy?','On most Basic Economy fares, no: only the personal item is included. Check your fare rules before you fly.')])
carry('american-airlines','American Airlines','American Airlines',(22,14,9),'22 x 14 x 9 inches (56 x 36 x 23 cm)',(18,14,8),'18 x 14 x 8 inches (45 x 35 x 20 cm)',
  'Yes. You can bring 1 personal item and 1 carry-on bag on board.',
  ['You can bring 1 personal item and 1 carry-on bag on board.','The personal item must fit under the seat in front of you.','Your carry-on bag must fit in the airport sizer.'],
  'https://www.aa.com/web/i18n/travel-info/baggage/carry-on-baggage.html','american airlines carry on size')
# MZ Wallace Metro Tote sizes page
slug='mz-wallace-metro-tote'
c=P('Specs and prices are the brand figures from our work tote and weekender comparisons (December 2026). Prices change, so check the current price. This is a research based guide: we have not tested these bags in person yet.')+DISC
c+=P('The short answer: for a 15 inch laptop, get the MZ Wallace Large Metro Tote Deluxe ($295, 2.0 lb). For a 13 inch laptop and the lightest bag, get the Medium Metro Tote Deluxe ($275, 1.8 lb). For overnight trips, the Large Metro Travel Tote ($345) adds 3 detachable pouches and 2 bottle pockets.')
c+=H2('MZ Wallace Metro Tote sizes compared')+T(['Model','Price','Laptop fit','Weight','Pockets and extras'],[
 ['Large Metro Tote Deluxe','$295','Up to 15 in, padded sleeve','2.0 lb','9 in handles plus crossbody strap, recycled quilted nylon, Italian leather trim'],
 ['Medium Metro Tote Deluxe','$275','Up to 13 in','1.8 lb','6 interior, 5 exterior pockets, 1 removable pouch, luggage sleeve'],
 ['Large Metro Travel Tote','$345','Up to 14 in','Not stated by brand','14.6 x 11 x 14.2 in, 6 interior and 9 exterior pockets, 2 bottle pockets, 3 detachable pouches, luggage sleeve']])
c+=P(GO('mz-wallace-large-metro-tote-deluxe',slug,'Check the Large Metro Tote Deluxe price')+' · '+GO('mz-wallace-medium-metro-tote-deluxe',slug,'Check the Medium price')+' · '+GO('mz-wallace-large-metro-travel-tote',slug,'Check the Travel Tote price'))
c+=H2('Which MZ Wallace Metro Tote should you buy?')+UL(['<strong>Large Metro Tote Deluxe:</strong> the best all-round work tote if you carry a 14 or 15 inch laptop. At 2.0 lb it is one of the lightest totes with a padded 15 inch sleeve we compared.','<strong>Medium Metro Tote Deluxe:</strong> for a 13 inch laptop or tablet, and the lightest option at 1.8 lb.','<strong>Large Metro Travel Tote:</strong> for overnight trips. At 14.6 x 11 x 14.2 inches it is over the 8 inch depth of 18 x 14 x 8 inch personal item limits on paper when full, so it suits airlines without a set size, such as Delta and Southwest.'])
c+=H2('What we like')+UL(['Quilted recycled nylon is light and water repellent.','Luggage sleeve on the Medium and the Travel Tote for rolling suitcases.','Lots of pockets and removable pouches.'])+H2('Watch out for')+UL(['Pricier than most nylon totes: see '+A('/best-work-bags-under-200/','work bags under $200')+'.','Only the Large Deluxe takes a 15 inch laptop in its sleeve.'])
c+=H2('Alternatives')+UL(['Lo &amp; Sons O.G. 2: a shoe pocket and trolley sleeve for work plus gym.','Monos Metro Tote ($245): structured vegan leather.','Cuyana System Tote: '+A('/reviews/cuyana-system-tote-review/','read our review')+'.'])+P('Full comparisons: '+A('/best/best-work-totes-for-women/','best work totes for women')+' and '+A('/best/nylon-laptop-totes/','best nylon laptop totes')+'.')
c+=FAQ([('What size laptop fits the MZ Wallace Metro Tote?','The Large Metro Tote Deluxe fits up to a 15 inch laptop in its padded sleeve. The Medium is sized for up to 13 inches, and the Large Metro Travel Tote for up to 14 inches.'),('How much does the MZ Wallace Metro Tote weigh?','The Large Deluxe weighs 2.0 lb and the Medium Deluxe 1.8 lb. MZ Wallace does not state a weight for the Large Metro Travel Tote.'),('Is the MZ Wallace Metro Tote worth it?','If you want a light nylon tote with many pockets and a padded laptop sleeve, yes. If you mainly need a cheap laptop bag, a tote under $200 does the job.')])
pages.append((dict(slug=slug,title_h1='MZ Wallace Metro Tote: Sizes, Laptop Fit and Which to Buy (2026)',seo_title='MZ Wallace Metro Tote Sizes 2026: Large vs Medium vs Travel',meta_description='MZ Wallace Metro Tote sizes compared: Large Deluxe, Medium Deluxe and Large Metro Travel Tote, with laptop fit, weight, pockets and price.',focus_keyword='mz wallace metro tote',category=10),c))
for m,c in pages:
    open(os.path.join(OUT,m['slug']+'.html'),'w').write(c); json.dump(m,open(os.path.join(OUT,m['slug']+'.json'),'w'),indent=1,ensure_ascii=False); print(m['slug'],len(m['seo_title']),len(m['meta_description']))
dak=H2('Is the Dagne Dover Dakota Backpack a personal item?')+P('Dagne Dover lists the Large Dakota at 13.25 x 5.25 x 17.5 inches. Here is how that compares with each US airline\'s published limits, checked December 23, 2026.')+airfit((17.5,13.25,5.25))+P('On paper the Large fits as a personal item on Spirit, Frontier, American, Allegiant and JetBlue. On United it is 13.25 inches wide, over the 10 inch limit. Comparing work backpacks? See the '+A('/monos-metro-backpack/','Monos Metro Backpack')+' and our '+A('/best/work-backpacks-for-women/','work backpacks for women comparison')+'.')
open(os.path.join(OUT,'_dakota_section.html'),'w').write(dak)
