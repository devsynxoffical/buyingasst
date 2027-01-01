import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
OUT=sys.argv[1]
G=colors.black; SAGE=colors.HexColor('#999999'); MINT=colors.HexColor('#F2F2F2'); PEACH=colors.black; GREY=colors.black; HEADBG=colors.HexColor('#D9D9D9')
ss=getSampleStyleSheet()
H1=ParagraphStyle('h1',parent=ss['Title'],fontName='Helvetica-Bold',fontSize=22,textColor=colors.black,alignment=0,spaceAfter=4)
SUB=ParagraphStyle('sub',parent=ss['Normal'],fontSize=10.5,textColor=GREY,spaceAfter=10)
H2=ParagraphStyle('h2',parent=ss['Heading2'],fontName='Helvetica-Bold',fontSize=14,textColor=G,spaceBefore=12,spaceAfter=6)
B=ParagraphStyle('b',parent=ss['Normal'],fontSize=9.5,leading=13.5,textColor=colors.black)
C=ParagraphStyle('c',parent=B,fontSize=8.3,leading=10.5)
CH=ParagraphStyle('ch',parent=C,fontName='Helvetica-Bold',textColor=colors.black)
def tbl(head,rows,widths):
    data=[[Paragraph(h,CH) for h in head]]+[[Paragraph(str(c),C) for c in r] for r in rows]
    t=Table(data,colWidths=[w*mm for w in widths],repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HEADBG),('VALIGN',(0,0),(-1,-1),'TOP'),
      ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,MINT]),('GRID',(0,0),(-1,-1),0.3,colors.HexColor('#999999')),
      ('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
    return t
def kpis(items):
    cells=[[Paragraph(f'<font size=18><b>{n}</b></font><br/><font size=8>{l}</font>',ParagraphStyle('k',parent=B,alignment=1,leading=16)) for n,l in items]]
    t=Table(cells,colWidths=[(180/len(items))*mm]*len(items))
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),MINT),('BOX',(0,0),(-1,-1),0.5,SAGE),('INNERGRID',(0,0),(-1,-1),0.5,colors.white),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    return t

def footer(cv,doc):
    cv.saveState(); cv.setFont('Helvetica',7.5); cv.setFillColor(colors.black)
    cv.drawString(15*mm,10*mm,'buyingasst.com  |  Search Console analysis and optimization plan  |  Nov 20, 2026 to Jan 1, 2027'); cv.drawRightString(195*mm,10*mm,f'Page {doc.page}')
    cv.restoreState()
P=lambda t:Paragraph(t,B)
s=[]
s+=[Paragraph('Search Console Analysis and Optimization Plan',H1),Paragraph('Site: buyingasst.com  |  Data: Google Search Console, Nov 20, 2026 to Jan 1, 2027  |  Market: United States',SUB)]
s+=[kpis([('~480','Impressions'),('1','Click'),('133','Query and page pairs'),('3 to 4','Avg position'),('8','Pages with impressions')]),Spacer(1,8)]
s+=[Paragraph('Executive summary',H2),P('The site is new. Its impressions come from 8 pages, almost all with 1 to 10 impressions per query, so CTR numbers are directional, not statistically reliable. Four issues hold growth back: (1) most pages are still "Crawled, currently not indexed"; (2) brand searches (Longchamp, Calpak, Quince, Away) land on generic comparison pages instead of a matching page; (3) several pages target the same keywords (cannibalization), made worse by the broad H1 headings added on Dec 29; (4) many impressions come from conversational, AI style queries where Google shows the site as a source but users rarely click. The plan below fixes these in order of click potential.')]
s+=[Paragraph('Traffic trend',H2),tbl(['Period','Impressions per day','Note'],[
 ['Nov 20 to Dec 22','0 to 6','Site launch, pages not indexed'],
 ['Dec 23 to Dec 28','20 to 98','Growth from the nylon weekender and 3 other comparison pages'],
 ['Dec 29 to Jan 1','0 to 16','Drop: 4 comparison pages went to 0 after the Dec 29 H1 changes and the holiday week']],[45,40,95])]
s+=[Paragraph('Demand already reaching the site, by topic',H2),tbl(['Topic','Impressions','Queries','Landing page now','Correct landing page'],[
 ['Generic weekender and travel bag','about 45','30+','Nylon weekender','Nylon weekender (travel bag, weekender bag)'],
 ['Longchamp','28','21','Nylon weekender','Longchamp Le Pliage travel bag page'],
 ['Calpak','26','18','3 different pages','Calpak Luka Duffel review'],
 ['Work and laptop bags','about 25','14','Laptop totes, work totes, personal item','Work totes / nylon laptop totes'],
 ['Quince','8','4','Nylon weekender','New Quince Voyage page'],
 ['Away','7','7','Nylon weekender','New Away weekender page'],
 ['Men\'s weekenders','6','6','Nylon weekender','New unisex or men\'s page'],
 ['Delta personal item','4','4','Delta guide (pos 42 to 81)','Delta guide']],[36,22,16,46,60])]
s+=[Paragraph('1. High-impression, low-CTR keywords',H2),tbl(['Query','Page','Impr.','Pos.','Why no clicks, and the fix'],[
 ['in tote bags, which brands have the best customer service?','Work totes','10','1','AI answer; page has no customer service section. Add a returns and service table.'],
 ['travel bag','Nylon weekender','8','2.8','Title says "nylon weekender". Add "travel bag" wording to the title.'],
 ['weekender bag','Nylon weekender','7','4.1','Same. Brand names in the title raise CTR.'],
 ['longchamp travel bag','Nylon weekender','5','2.8','Wrong page. Link to and index the Longchamp page.'],
 ['quince weekender bag (4 variants)','Nylon weekender','8','2.5 to 3','No Quince page. Create one.'],
 ['calpak travel bag / calpak duffel','Personal item bags','6','2.7 to 3','Wrong page. Make the Calpak review the target.'],
 ['le pliage travel bag','Nylon weekender','3','2.7','Longchamp page not indexed yet.'],
 ['work bag','Nylon laptop totes','4','3.7 to 5','Title too narrow. Work totes page should target this.']],[52,30,12,14,72])]
s+=[Paragraph('2. Keywords in positions 5 to 20',H2),tbl(['Query','Pos.','Page','Action'],[
 ['weekender bags','5.5','Nylon weekender','Title and H1 wording'],
 ['overnight bags','6','Nylon weekender','Link to the new overnight bags page'],
 ['away luggage','6','Nylon weekender','New Away page'],
 ['best work bags','6','Nylon laptop totes','Point to work totes with an internal link'],
 ['calpak gym bag','6','Personal item bags','Link to gym bags page and Calpak review'],
 ['weekender bag men','8','Nylon weekender','Men\'s or unisex page'],
 ['longchamp weekend bag / expandable travel bag','8','Nylon weekender','Longchamp page sections'],
 ['calpak','8.5','Personal item bags','Calpak review as the single target'],
 ['stylish ladies laptop bags for work','9','Personal item bags','Work totes internal link'],
 ['where to buy calpak','9','Shoe compartment','"Where to buy" section on the Calpak review'],
 ['nylon laptop tote (core keyword)','57','Nylon laptop totes','Answer first intro, restore focused H1'],
 ['nylon weekender bags (core keyword)','67','Nylon weekender','Restore focused H1'],
 ['delta personal item dimensions','42 to 81','Delta guide','Short answer at the top, backpack table, more internal links']],[62,16,36,66])]
s+=[Paragraph('3. Pages losing impressions',H2),tbl(['Page','Dec 15 to 28','Dec 29 to Jan 1','Cause and fix'],[
 ['Nylon weekender','161','0','H1 broadened on Dec 29; restore focused H1'],
 ['Shoe compartment weekenders','46','0','H1 changed Dec 29; restore'],
 ['Personal item bags','35','0','H1 changed Dec 29; restore'],
 ['Nylon laptop totes','29','0','H1 changed to "laptop bags for women"; restore'],
 ['Work totes','22','7','Stable'],
 ['Calpak Luka review','4','22','Rising; not changed on Dec 29']],[50,25,28,77])]
s+=[Paragraph('4. Pages with ranking potential',H2),tbl(['Page','Why','Keyword volume (US, per month)'],[
 ['Calpak Luka Duffel review','Rising, 18 Calpak queries already reach the site','calpak luka duffel 27,100 (KD 0)'],
 ['Longchamp Le Pliage travel bag','21 Longchamp queries at positions 1 to 8','longchamp le pliage 49,500 (KD 4); longchamp travel bag 4,400'],
 ['Nylon weekender','Largest impression source before the drop','travel bag 49,500; weekender bag 40,500'],
 ['Work totes','Position 1 AI answer, stable','work tote bag 22,200; work totes for women 14,800'],
 ['Gym bags, overnight bags (new)','Queries already shown on other pages','gym bag women 22,200 (KD 0); overnight bag 9,900']],[48,62,70])]
s+=[Paragraph('5. Queries that deserve a dedicated landing page',H2),tbl(['New page','Evidence','Priority'],[
 ['Quince Voyage Weekender review','4 Quince queries, 8 impressions, positions 2.5 to 3','High'],
 ['Away weekender bag guide','7 Away queries at positions 4 to 6','High'],
 ['Best weekender bags for men (or unisex)','6 men\'s queries at positions 2 to 8','Medium'],
 ['Tote brands with the best returns and customer service','Position 1 AI query with 10 impressions, vegan work bag query','Medium (as a section first)'],
 ['Longchamp expandable travel bag','2 queries at positions 1 and 8','Low (section on the Longchamp page)']],[62,88,30])]
s+=[Paragraph('6. Content gaps and cannibalization',H2),tbl(['Issue','Pages involved','Fix'],[
 ['Calpak queries split','Personal item bags, shoe compartment, Calpak review','Calpak review is the target; other pages link to it with "Calpak Luka Duffel" anchors'],
 ['Longchamp queries on wrong page','Nylon weekender vs Longchamp page','Shorten the Longchamp section on the weekender page and link to the Longchamp page'],
 ['"Weekender bags for women" H1','Nylon, leather, shoe compartment weekenders, overnight bags','Each page keeps one focused H1'],
 ['"Laptop bags for women" H1','Nylon laptop totes, work totes, work backpacks','Same'],
 ['Title and H1 target different keywords','4 comparison pages','Match H1 and SEO title'],
 ['Gaps','No Quince, Away, men\'s or general travel bag page; no Calpak sizes or where to buy; no returns by brand','New pages and sections listed above']],[45,60,75])]
s+=[PageBreak(),Paragraph('Page by page optimization plan (in priority order)',H2)]
PL=[
 ('1. Nylon weekender','/best/nylon-weekender-bags-for-women/','Best Nylon Weekender Bag for Women: 5 Picks (2026)','Nylon Weekender Bags for Women: Away vs Quince vs Longchamp','We compared the Away, Quince Voyage and Longchamp Le Pliage nylon weekenders by weight, laptop fit, shoe space and returns. Prices checked Dec 2026.','Best Nylon Weekender Bags for Women (2026)','Add an "Away vs Quince vs Longchamp at a glance" table near the top. Shorten the Longchamp section to 2 lines and link to the Longchamp page. Keep the new FAQs.'),
 ('2. Calpak Luka Duffel review','/reviews/calpak-luka-duffel-review/','Calpak Luka Duffel Review: Shoe Compartment, Size, Returns','Calpak Luka Duffel Review 2026: Size, Airline Fit, Worth It?','Is the Calpak Luka Duffel worth $138? 2 lb, a shoe compartment and it fits 18 x 14 x 8 under-seat limits on paper. Airline fit, sizes and the final sale catch.','Keep current H1','Add a Luka Duffel vs Luka Large size table, a "Where to buy and does Calpak have sales" section and a gym bag paragraph. Other pages link here for Calpak.'),
 ('3. Work totes','/best/best-work-totes-for-women/','Best Work Tote for Women: 5 Laptop Totes Compared (2026)','Best Work Tote Bags for Women (2026): 5 Laptop Totes Compared','MZ Wallace, Lo & Sons, Cuyana and more: 5 work totes compared by laptop fit (13 to 16 in), weight, zip top and return policy.','Best Work Totes for Women With a Laptop Compartment','Add "Which tote brands have the best returns and customer service?": a one-sentence answer, then a table of return window, free returns and warranty by brand.'),
 ('4. Longchamp Le Pliage travel bag','/longchamp-le-pliage-travel-bag/','Longchamp Le Pliage Travel Bag: Size and Carry-On Fit','Longchamp Le Pliage Travel Bag: Sizes, Price, Carry-On Fit','Le Pliage travel bag S, M and L compared: size, price, strap or no strap, and whether each fits US carry-on and personal item limits.','Keep current H1','Add sections: expandable travel bag, travel bag with strap, small vs large, weekend bag use. Request indexing again.'),
 ('5. Nylon laptop totes','/best/nylon-laptop-totes/','Best Nylon Laptop Tote for Women: 5 Light Picks (2026)','Best Nylon Laptop Totes for Women (2026): 5 Light Picks','Keep current','Best Nylon Laptop Totes for Women: Light, Water Resistant Picks','Open with a 2 sentence answer naming the top pick and the laptop size it fits. Link "work bag" mentions to work totes.'),
 ('6. Personal item bags','/best/personal-item-bags-with-trolley-sleeve/','Best Personal Item Bag With Trolley Sleeve: 5 Picks (2026)','Best Personal Item Bags 2026: 5 That Fit Under the Seat','Keep current','Best Personal Item Bags With a Trolley Sleeve','Shorten the Calpak section and link to the Calpak review. Link to the personal item size chart near the top.'),
 ('7. Shoe compartment weekenders','/best/weekender-bags-with-shoe-compartment/','Best Weekender Bag With Shoe Compartment: 5 Picks (2026)','Keep current','Calpak, Béis and Lo & Sons weekenders with a shoe compartment, compared by size, weight, laptop fit and return policy. Prices checked Dec 2026.','Best Weekender Bags With a Shoe Compartment','Link Calpak mentions to the review and gym use to the gym bags page.'),
 ('8. Delta personal item size','/delta-personal-item-size/','Delta Personal Item Size 2026: Rules, Backpacks and Bags That Fit','Keep current','Keep current','Keep current','Short answer under the H1: Delta publishes no size; a bag within about 18 x 14 x 9 in that fits under the seat is safe. Add a backpack yes or no table. Link from both size charts with the anchor "Delta personal item size".'),
]
for n,u,ct,nt,md,h1,cc in PL:
    s+=[KeepTogether([Paragraph(f'<b>{n}</b>  ({u})',B),tbl(['Element','Recommendation'],[['Current title',ct],['New title',nt],['Meta description',md],['H1',h1],['Content changes',cc]],[35,145]),Spacer(1,6)])]
s+=[Paragraph('New pages, after the fixes above are indexed',H2),tbl(['Page','Title','Meta description'],[
 ['Quince Voyage weekender','Quince Voyage Weekender Review: Size, Weight, Carry-On Fit','The Quince Voyage nylon weekender for $128: size, weight, shoe compartment, laptop fit and whether it fits US carry-on limits.'],
 ['Away weekender','Away Weekender Bag: Sizes, Price and Carry-On Fit (2026)','Away The Weekender and Everywhere Bag compared: size, weight, laptop pocket, price and airline fit.'],
 ['Men\'s weekender','Best Weekender Bags for Men (2026): 5 Carry-On Picks','Weekender bags for men compared by size, weight, laptop fit, shoe compartment and airline carry-on fit.']],[35,70,75])]
s+=[Paragraph('Action plan',H2),tbl(['When','Action','Owner'],[
 ['Day 1','Restore focused H1s on 4 comparison pages; add Calpak and Longchamp internal links','SEO team'],
 ['Day 1','Paste new Yoast titles and descriptions on comparison and review pages (not editable via API)','Site owner'],
 ['Days 2 to 3','Calpak review sections, work totes returns table, Longchamp sections, Delta short answer','SEO team'],
 ['Days 3 to 7','Request indexing for the 8 updated pages','Site owner'],
 ['Week 2','Quince and Away pages; backlinks from Pinterest, Reddit and Quora','SEO team'],
 ['Week 3','Measure: impressions, CTR and positions per page against this baseline','SEO team']],[25,125,30])]
doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=16*mm,bottomMargin=16*mm,title='Search Console analysis buyingasst.com',author='SEO team')
doc.build(s,onFirstPage=footer,onLaterPages=footer)
