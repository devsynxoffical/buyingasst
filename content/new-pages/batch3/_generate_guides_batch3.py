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
 t16='/16-inch-laptop-tote/',t17='/17-inch-laptop-tote/',trip3='/3-day-trip-packing-list/',luka='/reviews/calpak-luka-duffel-review/',
 cuyana='/reviews/cuyana-system-tote-review/',dakota='/reviews/dagne-dover-dakota-backpack-review/',pihub='/personal-item-size-by-airline/',co='/carry-on-size-by-airline/',
 dvw='/duffle-vs-weekender-bag/',tvb='/laptop-tote-vs-backpack-for-work/',p5='/pack-personal-item-5-days/',measure='/how-to-measure-carry-on-bag/',
 under='/underseat-bag-dimensions/',wsize='/weekender-bag-size/',nvl='/nylon-vs-leather-tote/',ess='/work-bag-essentials/',pvb='/personal-item-bag-vs-backpack/')
CHK='Airline limits checked on each airline\'s website on December 24, 2026. Rules can change, so check your airline before you fly.'
pages=[]

# 1. Underseat bag dimensions
c=P(CHK)+DISC
c+=P('The short answer: an underseat bag should be no bigger than about 16 x 12 x 8 inches to fit the published personal item limit on most US airlines. If you fly United, keep the height at 10 inches or less, because United\'s limit is 9 x 10 x 17 inches.')
c+=H2('Underseat bag size limits by airline')
c+=TABLE(['Airline','Underseat (personal item) limit'],[[A('/united-personal-item-size/','United'),'9 x 10 x 17 in'],[A('/jetblue-personal-item-size/','JetBlue'),'17 x 13 x 8 in'],[A('/american-airlines-personal-item-size/','American'),'18 x 14 x 8 in'],[A('/spirit-personal-item-size/','Spirit'),'18 x 14 x 8 in'],[A('/frontier-personal-item-size/','Frontier'),'14 x 18 x 8 in'],[A('/allegiant-personal-item-size/','Allegiant'),'8 x 14 x 18 in'],[A('/delta-personal-item-size/','Delta'),'No exact size, must fit under the seat'],[A('/southwest-personal-item-size/','Southwest'),'No exact size, must fit under the seat'],[A('/alaska-airlines-personal-item-size/','Alaska'),'No exact size, must fit under the seat']])
c+=P('See every rule in our '+A(L['pihub'],'personal item size chart by airline')+'.')
c+=H2('Why the space under the seat varies')
c+=UL(['Seats on the same plane can have different space. Some seats have a seat box or rails that take up room.','Bulkhead rows have no seat in front of them, so your bag must go in the overhead bin for takeoff and landing.','Exit rows usually require bags to be stowed overhead for takeoff and landing.'])
c+=H2('The 3 numbers that matter')
c+=H3('Height')+P('The most common reason a bag fails. Most US limits are 13 to 14 inches, but United is 10 inches.')
c+=H3('Length')+P('Usually 17 to 18 inches. A bag of 16 inches gives you some room.')
c+=H3('Depth')+P('Usually 8 inches. Soft bags bulge when packed, so measure with the bag full.')
c+=H2('Soft or structured?')
c+=P('A soft bag can squeeze into a tight space or a gate sizer. A structured bag keeps its shape and protects a laptop better, but it cannot flex. For strict budget airlines, soft usually wins.')
c+=P('Compare options in our guide to the '+A(L['pi'],'best personal item bags with a trolley sleeve')+', or read '+A(L['pvb'],'personal item bag vs backpack')+'.')
c+=FAQ([('What size is an underseat bag?','There is no single standard. About 16 x 12 x 8 inches or smaller fits the published limits on most US airlines, except United, where the height limit is 10 inches.'),
 ('Can an underseat bag have wheels?','Yes, as long as the bag with wheels and handle fits the airline\'s personal item size.'),
 ('Where do I put my underseat bag in a bulkhead row?','In the overhead bin for takeoff and landing, because there is no seat in front of you.')])
pages.append((dict(slug='underseat-bag-dimensions',title_h1='Underseat Bag Dimensions: What Size Fits Under an Airplane Seat?',seo_title='Underseat Bag Dimensions: What Size Fits (2026 Guide)',
 meta_description='Underseat bag dimensions for US airlines: the size that fits most planes, United\'s smaller limit, and the 3 numbers to check before you buy.',focus_keyword='underseat bag dimensions',category=11),c))

# 2. How to measure a carry-on bag
c=P(CHK)+DISC
c+=P('The short answer: pack the bag, stand it up, and measure the longest point of its height, width and depth with a tape measure, including wheels, handles and outside pockets. Compare the 3 numbers with your airline\'s limit. For most US airlines a carry-on must be 22 x 14 x 9 inches or smaller.')
c+=H2('How to measure a carry-on bag, step by step')
c+=UL(['Pack the bag the way you will fly with it. A soft bag can grow 1 to 2 inches when full.','Stand it upright on the floor.','Height: measure from the floor (bottom of the wheels) to the top of the handle when it is pushed all the way down.','Width: measure the widest point side to side, including side handles and pockets.','Depth: measure front to back at the thickest point, including front pockets.','Write down the 3 numbers and compare them with the '+A(L['co'],'carry-on size chart by airline')+'.'])
c+=H2('What counts toward the size')
c+=P('Every airline in our chart counts wheels and handles. Allegiant also says pockets and decorations count, and Southwest says attachments count. If something sticks out, measure it.')
c+=H2('Linear inches, explained')
c+=P('Some airlines also give a total. Delta and Alaska allow a carry-on up to 45 linear inches, which is height + width + depth added together. A 22 x 14 x 9 inch bag adds up to exactly 45 inches.')
c+=H2('How to measure a personal item')
c+=P('Use the same method. Then compare with the '+A(L['pihub'],'personal item size chart')+'. Height is where most under-seat bags fail, especially on United.')
c+=H2('Tips if your bag is close to the limit')
c+=UL(['Do not overfill outside pockets.','Choose a soft bag that can squeeze into the sizer.','Wear your heaviest shoes and jacket.','Move a laptop or toiletries into your personal item.'])
c+=P('Soft carry-on options: '+A(L['nwk'],'nylon weekender bags')+', '+A(L['lwk'],'leather weekender bags')+' and '+A(L['shoe'],'weekender bags with a shoe compartment')+'.')
c+=FAQ([('Do wheels count in carry-on size?','Yes. Every airline in our chart includes wheels and handles.'),
 ('What does 45 linear inches mean?','Height + width + depth added together. A 22 x 14 x 9 inch bag is 45 linear inches.'),
 ('Should I measure my bag empty or full?','Full. Soft bags bulge when packed, and the airline measures the bag as you bring it.')])
pages.append((dict(slug='how-to-measure-carry-on-bag',title_h1='How to Measure a Carry-On Bag (and a Personal Item)',seo_title='How to Measure a Carry-On Bag: Step by Step (2026)',
 meta_description='How to measure a carry-on bag the way airlines do: height, width and depth with wheels and handles, linear inches explained, and size limits.',focus_keyword='how to measure carry on bag',category=10),c))

# 3. Weekender bag size
c=DISC
c+=P('The short answer: for a 2 or 3 night trip, most people do well with a weekender bag of about 30 to 45 liters. If you want to carry it on a plane, check that it fits the carry-on limit of your airline, which is 22 x 14 x 9 inches on most big US airlines. If it must go under the seat, you need a much smaller bag of about 16 x 12 x 8 inches.')
c+=H2('Weekender bag size by trip length')
c+=TABLE(['Trip','Typical size','Notes'],[['1 night','20 to 30 liters','Can often fit under the seat'],['2 to 3 nights','30 to 45 liters','Most weekender bags'],['4 to 5 nights','45 liters or more','Pack light or use a carry-on suitcase']])
c+=P('These are typical ranges, not rules. How much you fit depends on your clothes, shoes and how well you pack. See our '+A(L['trip3'],'3 day trip packing list')+'.')
c+=H2('Will a weekender bag fit as a carry-on?')
c+=P('Most weekender bags are made to go in the overhead bin. Check the brand\'s dimensions against the '+A(L['co'],'carry-on size chart by airline')+'. Soft weekenders are easier to squeeze into a sizer than hard cases.')
c+=H2('Will a weekender bag fit under the seat?')
c+=P('Only small ones. For example, the brand lists the '+A(L['luka'],'Calpak Luka Duffel')+' at 16 x 12 x 8 inches and the Béis Mini Weekender at 16.14 x 15.75 x 7.87 inches. Both are smaller than a full size weekender, and the Mini Weekender is taller than most personal item limits. Compare with the '+A(L['under'],'underseat bag dimensions guide')+'.')
c+=H2('What else to look for')
c+=UL(['A shoe compartment keeps shoes away from clothes. See '+A(L['shoe'],'weekender bags with a shoe compartment')+'.','A trolley sleeve lets the bag ride on a rolling suitcase.','A laptop sleeve if you travel for work.','Material: nylon is lighter, leather is heavier but ages well. Read '+A(L['nvl'],'nylon vs leather tote')+'.'])
c+=P('Not sure if you need a duffle or a weekender? Read '+A(L['dvw'],'duffle vs weekender bag')+'. Shop our picks for '+A(L['nwk'],'nylon weekender bags')+' and '+A(L['lwk'],'leather weekender bags')+'.')
c+=FAQ([('What size weekender bag do I need for 3 days?','About 30 to 45 liters is typical for 2 to 3 nights.'),
 ('Is a weekender bag a carry-on?','Usually yes, if it fits your airline\'s carry-on limit, which is 22 x 14 x 9 inches on most big US airlines.'),
 ('Can a weekender bag be a personal item?','Only a small one, about 16 x 12 x 8 inches or less on most US airlines.')])
pages.append((dict(slug='weekender-bag-size',title_h1='What Size Weekender Bag Do I Need?',seo_title='Weekender Bag Size: What Size Do You Need? (2026 Guide)',
 meta_description='Weekender bag size guide: liters by trip length, carry-on and under-seat limits, and what to look for before you buy a weekender.',focus_keyword='weekender bag size',category=10),c))

# 4. Nylon vs leather tote
c=DISC
c+=P('The short answer: choose nylon if you want a light, easy care tote that handles rain and travel. Choose leather if you want a more polished look that lasts for years and you do not mind more weight and some care.')
c+=H2('Nylon vs leather tote at a glance')
c+=TABLE(['','Nylon','Leather'],[['Weight','Light','Heavier'],['Rain','Usually water resistant, check the brand','Can stain or mark when wet'],['Care','Wipe clean','Clean and condition from time to time'],['Look','Casual to sporty','Polished, office ready'],['Ages','Can fade or pill at edges','Softens and develops a patina'],['Price','Often lower','Often higher']])
c+=H2('When nylon is the better choice')
c+=UL(['You commute on foot or by transit and carry a laptop every day.','You travel often and want a bag that folds or squeezes.','You want to wipe the bag clean.'])
c+=P('See our picks for '+A(L['nylon'],'nylon laptop totes')+' and '+A(L['nwk'],'nylon weekender bags')+'.')
c+=H2('When leather is the better choice')
c+=UL(['You want a bag that looks right with office clothes.','You want a bag that lasts many years.','You mostly drive, so weight matters less.'])
c+=P('See our picks for '+A(L['totes'],'work totes with a laptop compartment')+' and '+A(L['lwk'],'leather weekender bags')+', or read our '+A(L['cuyana'],'Cuyana System Tote review')+'.')
c+=H2('How to check quality in either material')
c+=UL(['Look for the brand\'s stated material: full grain leather or a named nylon, not just "nylon".','Check the weight on the product page, especially for laptop totes.','Check the warranty and return window before you buy.'])
c+=FAQ([('Is nylon or leather better for a work tote?','Nylon is better if weight and rain matter most. Leather is better if you want a polished look that lasts.'),
 ('Is a nylon tote waterproof?','Many are water resistant, not waterproof. Check the brand\'s product page.'),
 ('Is a leather tote too heavy for a laptop?','It can be. Check the empty weight before you buy, and add the weight of your laptop.')])
pages.append((dict(slug='nylon-vs-leather-tote',title_h1='Nylon vs Leather Tote: Which Is Better for Work and Travel?',seo_title='Nylon vs Leather Tote: Which Is Better? (Work and Travel)',
 meta_description='Nylon vs leather tote: weight, rain, care, looks and price compared, plus when each one is the better choice for work and travel.',focus_keyword='nylon vs leather tote',category=10),c))

# 5. Work bag essentials
c=DISC
c+=P('The short answer: a good work bag holds your laptop and charger, your phone, wallet and keys, a water bottle, a small pouch of daily essentials, and a few things for bad days, such as a snack, pain relief and a spare mask or tissues. Keep it light: the less you carry, the better any bag works.')
c+=H2('Work bag essentials checklist')
c+=H3('Tech')+UL(['Laptop in a padded sleeve or compartment','Laptop charger','Phone charger or small power bank','Earbuds or headphones'])
c+=H3('Everyday')+UL(['Wallet or card holder','Keys','Work badge','Water bottle','Notebook and pen'])
c+=H3('Small pouch')+UL(['Lip balm and hand cream','Tissues','Hair tie or clip','Pain relief','Spare mask'])
c+=H3('For long days')+UL(['A snack','Umbrella','A light layer for cold offices','Flat shoes if you commute in heels'])
c+=H2('How to organize a work bag')
c+=UL(['Use one pouch for small things so you can move it between bags.','Keep the laptop against the back of the bag, closest to your body.','Put the things you grab most (phone, badge, keys) in an outside or top pocket.','Empty the bag once a week.'])
c+=H2('What kind of bag do you need?')
c+=P('If you carry a laptop every day and walk a lot, a backpack is easier on your shoulders. If you drive, a tote looks more polished. Read '+A(L['tvb'],'laptop tote vs backpack for work')+', then compare '+A(L['totes'],'work totes with a laptop compartment')+', '+A(L['nylon'],'nylon laptop totes')+' and '+A(L['bp'],'work backpacks for women')+'.')
c+=P('Check that your laptop fits first: see our '+A(L['t16'],'16 inch')+' and '+A(L['t17'],'17 inch')+' laptop tote sizing guides.')
c+=FAQ([('What should I keep in my work bag?','Laptop and charger, phone charger, wallet, keys, badge, water bottle and a small pouch with daily essentials.'),
 ('How do I keep my work bag light?','Carry one pouch, a small charger instead of a large one, and empty the bag once a week.'),
 ('Is a tote or backpack better for work?','A backpack is better for walking and transit with a laptop. A tote is better if you drive and want a polished look.')])
pages.append((dict(slug='work-bag-essentials',title_h1='Work Bag Essentials: What to Keep in Your Work Bag (Checklist)',seo_title='Work Bag Essentials: The Checklist for Your Work Bag',
 meta_description='Work bag essentials checklist: tech, everyday items and a small pouch, plus how to organize your work bag and which bag type suits you.',focus_keyword='work bag essentials',category=10),c))

# 6. Personal item bag vs backpack
c=P(CHK)+DISC
c+=P('The short answer: a backpack is the easiest personal item if you walk a lot and want your hands free. A personal item bag, such as a small duffel or travel tote with a trolley sleeve, is easier to pack and unpack and rides on your suitcase handle. Either works as a personal item if it fits your airline\'s size limit and goes under the seat.')
c+=H2('Personal item bag vs backpack at a glance')
c+=TABLE(['','Personal item bag (duffel or tote)','Backpack'],[['Carry','Shoulder or trolley sleeve','Both shoulders, hands free'],['Packing','Wide opening, easy to see everything','Can be deep, harder to reach the bottom'],['Under the seat','Soft bags squeeze in well','Fits well if not overfilled'],['Best for','Trips with a rolling suitcase','Trips with lots of walking or transit']])
c+=H2('Does a backpack count as a personal item?')
c+=P('Yes, on every airline in our '+A(L['pihub'],'personal item size chart')+', as long as it fits the size limit and goes under the seat in front of you. On United, the limit is 9 x 10 x 17 inches, which many backpacks are over.')
c+=H2('When to choose a personal item bag')
c+=UL(['You fly with a rolling carry-on and want a trolley sleeve.','You want to pack clothes flat and see everything at once.','You also want a bag that works as a weekend bag.'])
c+=P('See our picks for the '+A(L['pi'],'best personal item bags with a trolley sleeve')+', or read our '+A(L['luka'],'Calpak Luka Duffel review')+'.')
c+=H2('When to choose a backpack')
c+=UL(['You fly with only a personal item and walk a lot.','You carry a laptop and want the weight on both shoulders.','You want the same bag for work and travel.'])
c+=P('See our picks for '+A(L['bp'],'work backpacks for women')+', or read our '+A(L['dakota'],'Dagne Dover Dakota backpack review')+'.')
c+=P('Packing for a longer trip in just a personal item? Read '+A(L['p5'],'how to pack a personal item for 5 days')+'.')
c+=FAQ([('Is a backpack a good personal item?','Yes, if it fits your airline\'s size limit. It keeps your hands free and spreads the weight.'),
 ('Can I bring a backpack and a personal item?','On most airlines the backpack is your personal item. You can add a carry-on bag if your fare includes one.'),
 ('What is better for basic economy, a backpack or a duffel?','Either works if it fits the personal item size. A soft bag that does not bulge is safest at the gate.')])
pages.append((dict(slug='personal-item-bag-vs-backpack',title_h1='Personal Item Bag vs Backpack: Which Is Better for Flying?',seo_title='Personal Item Bag vs Backpack: Which Is Better? (2026)',
 meta_description='Personal item bag vs backpack: how they carry, pack and fit under the seat, plus which one to choose for your next flight.',focus_keyword='personal item bag vs backpack',category=11),c))

for meta,c in pages:
    open(os.path.join(OUT,meta['slug']+'.html'),'w').write(c)
    open(os.path.join(OUT,meta['slug']+'.json'),'w').write(json.dumps(meta,indent=1,ensure_ascii=False))
    print(meta['slug'],len(meta['seo_title']),len(meta['meta_description']))
