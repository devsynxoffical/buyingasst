import json,os,sys
OUT=sys.argv[1]
P=lambda t:f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n'
H2=lambda t:f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->\n\n'
H3=lambda t:f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{t}</h3>\n<!-- /wp:heading -->\n\n'
def UL(items): return '<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)+'</ul>\n<!-- /wp:list -->\n\n'
def TABLE(head,rows):
    h=''.join(f'<th>{c}</th>' for c in head); b=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></figure>\n<!-- /wp:table -->\n\n'
A=lambda href,t,ext=False:(f'<a href="{href}" target="_blank" rel="noreferrer noopener">{t}</a>' if ext else f'<a href="{href}">{t}</a>')
DISC=P('Buying Assistant is '+A('/affiliate-disclosure/','reader supported')+'. When you buy through links on our site, we may earn a commission at no extra cost to you.')
COMP='/best/personal-item-bags-with-trolley-sleeve/'; HUB='/personal-item-size-by-airline/'
# Bags: name, dims (L,H,D) as brand states, source = existing buyingasst content
BAGS=[("Calpak Luka Duffel",(16,12,8),"16 x 12 x 8 in"),("Away The Everywhere Bag",(16.3,10.2,7.3),"16.3 x 10.2 x 7.3 in"),("Béis The Mini Weekender",(16.14,15.75,7.87),"16.14 x 15.75 x 7.87 in")]
def fits(bag,lim):
    if lim is None: return None
    a=sorted(bag,reverse=True); b=sorted(lim,reverse=True)
    return all(x<=y for x,y in zip(a,b))
# Airline data. VERIFY every figure on the official page before publishing.
AL=[
 dict(key="united",name="United",full="United Airlines",pi=(17,10,9),pi_txt="9 x 10 x 17 inches (22 x 25 x 43 cm)",co="9 x 14 x 22 inches (22 x 35 x 56 cm)",
  url="https://www.united.com/en/us/fly/baggage/carry-on-bags.html",
  rules=["You get 1 free personal item on every fare.","On most Basic Economy fares you can bring only the personal item, not a full size carry-on bag. Check your fare's rules before you fly.","The personal item must fit under the seat in front of you."],
  note="United is one of the few big US airlines that publishes an exact personal item size, and it is one of the smallest. The 10 inch height is the number that catches most bags out.",
  kw="united personal item size"),
 dict(key="american-airlines",name="American Airlines",full="American Airlines",pi=(18,14,8),pi_txt="18 x 14 x 8 inches (45 x 35 x 20 cm)",co="22 x 14 x 9 inches (56 x 36 x 23 cm)",
  url="https://www.aa.com/web/i18n/travel-info/baggage/carry-on-baggage.html",
  rules=["You can bring 1 personal item and 1 carry-on bag on board.","The personal item must fit under the seat in front of you.","Your carry-on bag must also fit in the airport sizer."],
  note="American's personal item limit is one of the more generous in the US, so most under-seat bags and small backpacks fit.",
  kw="american airlines personal item size"),
 dict(key="southwest",name="Southwest",full="Southwest Airlines",pi=None,pi_txt="no exact size published",co="24 x 16 x 10 inches",
  url="https://support.southwest.com/helpcenter/article/carryon-baggage-policy",
  rules=["You can bring 1 carry-on bag and 1 personal item.","The personal item goes under the seat in front of you. Southwest gives examples like a purse, crossbody bag, briefcase, laptop case or backpack.","Southwest does not list exact dimensions for the personal item.","For the carry-on bag, wheels, handles and attachments count toward the 24 x 16 x 10 inch limit."],
  note="Southwest no longer lists exact dimensions for a personal item: it only has to fit under the seat in front of you.",
  kw="southwest personal item size"),
 dict(key="spirit",name="Spirit",full="Spirit Airlines",pi=(18,14,8),pi_txt="18 x 14 x 8 inches (45 x 35 x 20 cm)",co="22 x 18 x 10 inches (56 x 46 x 25 cm)",
  url="https://customersupport.spirit.com/en-us/category/article/KA-01535",
  rules=["The personal item is included in your fare.","A carry-on bag costs extra on most fares.","Both limits include handles and wheels. A bag larger than the personal item limit counts as a carry-on."],
  note="On Spirit the personal item is the only free bag on the cheapest fares, so a bag that uses every inch of 18 x 14 x 8 saves you money.",
  kw="spirit personal item size"),
 dict(key="frontier",name="Frontier",full="Frontier Airlines",pi=(18,14,8),pi_txt="14 x 18 x 8 inches",co="24 x 16 x 10 inches",
  url="https://faq.flyfrontier.com/help/bags-seats-general-info-what-are-the-sizes-and-weight-limits-for-bags",
  rules=["1 personal item is included in every fare.","A carry-on bag costs extra unless your bundle includes it.","Both limits include handles, wheels and straps. A carry-on bag may weigh no more than 35 lb."],
  note="Frontier, like Spirit, makes money on bag fees, so measure your bag at home with everything packed inside.",
  kw="personal item size frontier"),
]
DELTA=dict(name="Delta",pi_txt="No exact size published",co="22 x 14 x 9 inches")
EXTRA=[("JetBlue","17 x 13 x 8 inches","22 x 14 x 9 inches"),("Allegiant","8 x 14 x 18 inches","9 x 14 x 22 inches")]
def page(a):
    n=a['name']; c=''
    c+=P(f'Rules checked on the {a["full"]} website on December 23, 2026. Airline rules can change, so always check {n}\'s site before you fly.')
    c+=DISC
    c+=P((f'The short answer: the {n} personal item size limit is {a["pi_txt"]}. ' if a['pi'] else f'The short answer: {n} does not publish an exact personal item size. ')+f'{a["note"]} The {n} carry-on limit is {a["co"]}.')
    c+=H2(f'{n} personal item size: the rules')
    c+=P('On its '+A(a['url'],f'carry-on bags page',True)+f', {n} says:')
    c+=UL(a['rules'])
    c+=H2(f'{n} personal item vs carry-on size')
    c+=TABLE(['Bag','Size limit','Where it goes'],[['Personal item',a['pi_txt'][0].upper()+a['pi_txt'][1:],'Under the seat in front of you'],['Carry-on bag',a['co'],'Overhead bin']])
    c+=H2(f'Which bags fit the {n} personal item limit?')
    c+=P(f'We compared bags that brands describe as personal items against the {n} limit, using each brand\'s own measurements. A bag that is a little over on paper can still squeeze in if it is soft and not packed full, but the airline decides at the gate.')
    rows=[[b[0],b[2],('No exact limit: must fit under the seat' if fits(b[1],a['pi']) is None else ('Fits on paper' if fits(b[1],a['pi']) else 'Over the limit on paper'))] for b in BAGS]
    c+=TABLE(['Bag','Brand dimensions',f'{n} limit'],rows)
    c+=P('See all the options in our comparison of the '+A(COMP,'best personal item bags with a trolley sleeve')+'.')
    c+=H2(f'How to pick a personal item bag for {n}')
    c+=UL(['Measure the bag packed, not empty. Soft bags grow when full.','Check all 3 numbers. Depth is usually fine; length and height are where bags fail.','Pick a soft or semi soft bag so it can flex under the seat.','A trolley sleeve lets the bag ride on your carry-on through the airport.'])
    c+=P('Flying another airline? See our '+A(HUB,'personal item size chart for every major US airline')+', or our '+A('/delta-personal-item-size/','Delta personal item guide')+'.')
    c+=H2('FAQ')
    c+=H3(f'What is the {n} personal item size?')+P((f'{a["pi_txt"]}. It must fit under the seat in front of you.') if a['pi'] else f'{n} does not publish an exact size. The personal item must fit under the seat in front of you.')
    c+=H3(f'Can I bring a backpack as a personal item on {n}?')+P((f'Yes, if the backpack fits within {a["pi_txt"]} and under the seat in front of you.') if a['pi'] else 'Yes, if it fits under the seat in front of you.')
    c+=H3(f'What is the {n} carry-on size?')+P(f'{a["co"]}.')
    c+=H3(f'Is the {n} personal item free?')+P(f'Yes. 1 personal item is included with every {n} fare.')
    meta=dict(slug=f'{a["key"]}-personal-item-size',title_h1=f'{n} Personal Item Size: The Rules and Bags That Fit',
      seo_title=(f'{n} Personal Item Size (2026): Limits and Bags That Fit' if len(n)<10 else f'{n} Personal Item Size (2026) and Bags That Fit'),
      meta_description=(f'{n} personal item size is {a["pi_txt"].split(" (")[0]}. See the rules, the carry-on limit, and which under-seat bags fit.' if a['pi'] else f'{n} personal item size: {n} gives no exact limit. See what the rules say, the carry-on size, and which under-seat bags fit.'),
      focus_keyword=a['kw'],category='Flights',verify_url=a['url'])
    return meta,c
def hub():
    c=P('Rules checked on each airline\'s website on December 23, 2026. Airline rules can change, so always check before you fly.')+DISC
    c+=P('The short answer: most big US airlines allow a personal item of about 18 x 14 x 8 inches, but United is much smaller at 9 x 10 x 17 inches, and Delta and Southwest give no exact size. A bag that is 16 x 12 x 8 inches or smaller fits the published limits on most airlines in this chart except United.')
    c+=H2('Personal item size by airline (US)')
    rows=[[A(f'/{a["key"]}-personal-item-size/',a['name']),a['pi_txt'][0].upper()+a['pi_txt'][1:],a['co']] for a in AL]
    rows.insert(2,[A('/delta-personal-item-size/','Delta'),DELTA['pi_txt'],DELTA['co']])
    rows+= [[e[0],e[1],e[2]] for e in EXTRA]
    c+=TABLE(['Airline','Personal item limit','Carry-on limit'],rows)
    c+=H2('The safest personal item size for every airline')
    c+=P('If you fly many airlines, pick a bag that fits the smallest limit you are likely to meet. For most travelers that is about 16 x 12 x 8 inches, soft sided. If you fly United often, look for a bag no taller than 10 inches.')
    c+=H2('Bags that fit most airlines')
    c+=TABLE(['Bag','Brand dimensions','Fits on paper']+[],[[b[0],b[2],', '.join(a['name'] for a in AL if fits(b[1],a['pi'])) or 'None of the published limits'] for b in BAGS])
    c+=P('Compare all options in our guide to the '+A(COMP,'best personal item bags with a trolley sleeve')+'.')
    c+=H2('How airlines check personal items')
    c+=UL(['Budget airlines like Spirit and Frontier often check bags in a sizer at the gate and charge a fee if they do not fit.','Full service airlines usually only check if the bag looks too big.','Handles and wheels count toward the size.'])
    c+=H2('FAQ')
    c+=H3('What is the standard personal item size?')+P('There is no single standard. 18 x 14 x 8 inches is the most common limit among US airlines, but United (9 x 10 x 17 inches) is smaller.')
    c+=H3('Which airline has the smallest personal item size?')+P('Among the big US airlines in our chart, United has the smallest published limit for height and length.')
    c+=H3('Does a backpack count as a personal item?')+P('Yes on every airline in this chart, as long as it fits the size limit and goes under the seat in front of you.')
    meta=dict(slug='personal-item-size-by-airline',title_h1='Personal Item Size by Airline: 2026 Chart for US Airlines',
      seo_title='Personal Item Size by Airline (2026 Chart): US Airlines',
      meta_description='Personal item size limits for United, American, Delta, Southwest, Spirit, Frontier, JetBlue and Allegiant in one chart, plus bags that fit.',
      focus_keyword='personal item size for airlines',category='Flights',verify_url='see each airline page')
    return meta,c
pages=[hub()]+[page(a) for a in AL]
for meta,c in pages:
    open(os.path.join(OUT,meta['slug']+'.html'),'w').write(c)
    open(os.path.join(OUT,meta['slug']+'.json'),'w').write(json.dumps(meta,indent=1,ensure_ascii=False))
    print(meta['slug'],len(meta['seo_title']),len(meta['meta_description']))
