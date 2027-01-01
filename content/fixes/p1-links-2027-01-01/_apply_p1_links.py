import json,subprocess,sys
bk=json.load(open('p1/backup_p1.json'));A='https://buyingasst.com/wp-json/wp/v2/'
# (slug, unique existing text to append after, text to insert)
E=[
('pack-personal-item-5-days','See more in our <a href="/best/personal-item-bags-with-trolley-sleeve/">personal item bag comparison</a>.',
 ' Prefer to roll it? Our guide to <a href="/best-underseat-luggage-with-wheels/">wheeled underseat bags</a> shows which airlines each one fits, because wheels add depth.'),
('16-inch-laptop-tote','If you walk a lot, a lighter tote or a backpack may be more comfortable.',
 ' On a budget, two of our <a href="/best-work-bags-under-200/">work bags under $200 with a laptop pocket</a> fit up to a 16 inch laptop.'),
('laptop-tote-vs-backpack-for-work','<li>You meet clients and want a polished bag.</li>\n<!-- /wp:list-item -->',
 '\n\n<!-- wp:list-item -->\n<li>You fly for work: <a href="/best-travel-totes-with-trolley-sleeve/">totes with a trolley sleeve for work trips</a> slide over your suitcase handle.</li>\n<!-- /wp:list-item -->'),
('best-overnight-bags-for-women','<li>Packing shoes: Calpak Luka, Béis Mini or Lo & Sons Sherborn.</li>\n<!-- /wp:list-item -->',
 '\n\n<!-- wp:list-item -->\n<li>Staying longer with shoes to pack: compare <a href="/best/weekender-bags-with-shoe-compartment/">weekenders with a shoe compartment</a>.</li>\n<!-- /wp:list-item -->'),
('best-carry-on-weekender-bags','See the <a href="/carry-on-size-by-airline/">carry-on size chart by airline</a> for each rule.',
 ' Only away for a night or two? Our <a href="/best-overnight-bags-for-women/">smaller overnight bags</a> include two that fit 18 x 14 x 8 personal item limits on paper.'),
('calpak-luka-duffel-review','so you can keep dirty soles away from clean clothes.',
 ' That also makes it a popular gym bag: see how it compares in our <a href="/best-gym-bags-for-women/">gym bags for women</a>.'),
('carry-on-size-by-airline','<li>If you are close to the limit, a soft weekender or duffel squeezes into a sizer more easily than a hard case.</li>\n<!-- /wp:list-item -->',
 '\n\n<!-- wp:list-item -->\n<li>Want wheels without paying for a carry-on? Check our <a href="/best-underseat-luggage-with-wheels/">wheeled bags that fit under the seat</a>, and which airlines each one fits.</li>\n<!-- /wp:list-item -->'),
('personal-item-size-by-airline','For overhead bin bags, see our <a href="/carry-on-size-by-airline/">carry-on size chart by airline</a>.',
 ' Want wheels? See our <a href="/best-underseat-luggage-with-wheels/">underseat bags with wheels</a>: wheels add depth, so check the airline table on that page first.'),
('frontier-personal-item-size','<li>A trolley sleeve lets the bag ride on your carry-on through the airport.</li>\n<!-- /wp:list-item -->',
 '\n\n<!-- wp:list-item -->\n<li>Thinking of a wheeled bag? Wheels add depth: none of the <a href="/best-underseat-luggage-with-wheels/">small wheeled underseat bags</a> we compared fits Frontier\'s 14 x 18 x 8 limit on paper, so a soft bag is safer here.</li>\n<!-- /wp:list-item -->'),
('spirit-personal-item-size','<li>A trolley sleeve lets the bag ride on your carry-on through the airport.</li>\n<!-- /wp:list-item -->',
 '\n\n<!-- wp:list-item -->\n<li>Thinking of a wheeled bag? None of the <a href="/best-underseat-luggage-with-wheels/">wheeled underseat bags</a> we compared fits Spirit\'s 18 x 14 x 8 limit on paper, because wheels add depth.</li>\n<!-- /wp:list-item -->'),
('17-inch-laptop-tote','and <a href="/best/work-backpacks-for-women/">work backpacks for women</a>.',
 ' On a budget, see our <a href="/best-work-bags-under-200/">work bags under $200</a>: the largest fit up to 16 inch laptops.'),
('personal-item-bag-vs-backpack','or read our <a href="/reviews/dagne-dover-dakota-backpack-review/">Dagne Dover Dakota backpack review</a>.',
 ' Want one backpack for the office and the plane? See the <a href="/beis-travel-backpack/">Béis Travel Backpack as a personal item</a>: it holds a 16 inch laptop and is 0.11 inches over the 18 x 14 x 8 limit on paper.'),
]
dry='--apply' not in sys.argv
for s,anchor,ins in E:
    b=bk[s]; raw=b['raw']; n=raw.count(anchor)
    if n!=1: print('SKIP',s,'anchor count',n); continue
    new=raw.replace(anchor,anchor+ins)
    if dry: print('OK',s); continue
    r=subprocess.run(['curl','-s','-X','POST',f"{A}{b['type']}/{b['id']}",'-H','Content-Type: application/json','--data-binary',json.dumps({'content':new})],capture_output=True,text=True).stdout
    d=json.loads(r); print(s, 'saved' if d.get('id')==b['id'] and ins.strip()[:30] in d['content']['raw'] else 'FAIL '+r[:200])
