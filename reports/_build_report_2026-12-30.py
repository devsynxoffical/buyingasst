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
    cv.saveState(); cv.setFont('Helvetica',7.5); cv.setFillColor(GREY)
    cv.drawString(15*mm,10*mm,'buyingasst.com  |  Weekly SEO report  |  Dec 24 to Dec 30, 2026'); cv.drawRightString(195*mm,10*mm,f'Page {doc.page}')
    cv.setStrokeColor(PEACH); cv.setLineWidth(1); cv.line(15*mm,287*mm,195*mm,287*mm); cv.restoreState()

s=[]
s+=[Paragraph('Weekly SEO Report: buyingasst.com',H1),Paragraph('Reporting week: December 24 to December 30, 2026  |  Submitted: Wednesday, December 30, 2026  |  Market: United States  |  Prepared by: SEO team',SUB)]
s+=[kpis([('29','New pages published'),('11','Pages upgraded'),('50+','Pages linked from new hub'),('25+','Target keywords'),('10','Priority URLs sent to Google')]),Spacer(1,8)]
s+=[Paragraph('Summary',H2),Paragraph('This week we published 29 new pages (airline size guides, buying guides, money pages and brand pages), upgraded 11 existing pages, fixed the site structure so Google can reach every page, and added real, free-licensed photos to the new airline and bag pages. All new pages target keywords chosen from OpenSEO data: high US search volume and low keyword difficulty. Our pages are improving: the site now appears in the top 5 Google positions (average position 3 to 4) for searches such as "longchamp travel bag", "le pliage travel bag", "calpak duffel", "best travel bag" and "laptop bag", and the Calpak Luka review started ranking this week.',B)]
s+=[Paragraph('1. New pages published this week',H2)]
s+=[tbl(['Page','URL','Target keyword','US searches / month'],[
 ['Frontier Carry-On Size','/frontier-carry-on-size/','frontier carry on size','22,200 (KD 14)'],
 ['Spirit Carry-On Size','/spirit-carry-on-size/','spirit carry on size','8,100 (KD 0)'],
 ['United Carry-On Size','/united-carry-on-size/','united carry on size','Airline cluster'],
 ['American Airlines Carry-On Size','/american-airlines-carry-on-size/','american airlines carry on size','Airline cluster'],
 ['Carry-On Size by Airline (chart)','/carry-on-size-by-airline/','carry on size by airline','Airline cluster'],
 ['JetBlue Personal Item Size','/jetblue-personal-item-size/','jetblue personal item size','Airline cluster'],
 ['Allegiant Personal Item Size','/allegiant-personal-item-size/','allegiant personal item size','Airline cluster'],
 ['Alaska Airlines Personal Item Size','/alaska-airlines-personal-item-size/','alaska airlines personal item size','Airline cluster'],
 ['Longchamp Le Pliage Travel Bag','/longchamp-le-pliage-travel-bag/','longchamp le pliage / longchamp travel bag','49,500 (KD 4) / 4,400 (KD 8)'],
 ['Best Gym Bags for Women','/best-gym-bags-for-women/','gym bag women','22,200 (KD 0)'],
 ['Best Overnight Bags for Women','/best-overnight-bags-for-women/','overnight bag / overnight bag women','9,900 (KD 7) / 2,400 (KD 0)'],
 ['Béis Mini Weekender','/beis-mini-weekender/','beis mini weekender','4,400'],
 ['Béis Weekender','/beis-weekender/','beis weekender','4,400 (KD 11)'],
 ['Béis Travel Backpack','/beis-travel-backpack/','beis travel backpack','2,400 (KD 9)'],
 ['Béis Commuter Tote','/beis-commuter-tote/','beis commuter tote','1,900 (KD 0)'],
 ['Away Everywhere Bag','/away-everywhere-bag/','away everywhere bag','2,900'],
 ['MZ Wallace Metro Tote','/mz-wallace-metro-tote/','mz wallace metro tote','1,900 (KD 0)'],
 ['Monos Metro Backpack','/monos-metro-backpack/','monos metro backpack','1,600'],
 ['Best Carry-On Weekender Bags','/best-carry-on-weekender-bags/','carry on weekender bag','Money page'],
 ['Best Travel Totes With Trolley Sleeve','/best-travel-totes-with-trolley-sleeve/','travel tote with trolley sleeve','Money page'],
 ['Best Underseat Luggage With Wheels','/best-underseat-luggage-with-wheels/','underseat luggage','5,400'],
 ['Best Work Bags Under $200','/best-work-bags-under-200/','work bags under 200','Money page'],
 ['Underseat Bag Dimensions','/underseat-bag-dimensions/','underseat bag dimensions','Guide'],
 ['How to Measure a Carry-On Bag','/how-to-measure-carry-on-bag/','how to measure carry on bag','Guide'],
 ['Weekender Bag Size','/weekender-bag-size/','weekender bag size','Guide'],
 ['Nylon vs Leather Tote','/nylon-vs-leather-tote/','nylon vs leather tote','Guide'],
 ['Work Bag Essentials','/work-bag-essentials/','work bag essentials','Guide'],
 ['Personal Item Bag vs Backpack','/personal-item-bag-vs-backpack/','personal item bag vs backpack','Guide'],
 ['All Guides (hub)','/all-guides/','site hub','Links 50+ pages']],[50,52,48,30])]
s+=[Spacer(1,4),Paragraph('Every page has an SEO title, meta description, focus keyword, a short answer block, comparison or fit tables, an FAQ section with FAQPage schema, and internal links. The new airline and bag pages also have a real, free-licensed featured photo. Airline rules were checked on each airline website and prices on each brand store.',C)]
s+=[Paragraph('2. Existing pages upgraded',H2)]
s+=[tbl(['Page','What we added','Keywords now targeted (US searches / month)'],[
 ['Best Weekender Bags for Women (nylon)','New H1, keyword intro, FAQs, airline fit table','travel bag 49,500; weekender bag 40,500; weekender bags for women 14,800'],
 ['Best Work Tote Bags for Women','New H1, keyword intro, FAQs, laptop fit chart','work tote bag 22,200; work totes for women 14,800'],
 ['Best Laptop Bags for Women (nylon totes)','New H1, keyword intro, FAQs, laptop fit chart','laptop bag for women 14,800 (KD 0); computer bags 8,100; nylon tote bag 4,400'],
 ['Best Personal Item Bags','New H1, FAQs, Calpak airline fit section','personal item bag 8,100 (KD 0); underseat luggage 5,400'],
 ['Best Work and Laptop Backpacks for Women','New H1, keyword intro, FAQs, airline fit table','travel backpack women 22,200'],
 ['Best Leather Weekender Bags','New H1, intro, FAQs, airline fit table','leather weekender bag 4,400'],
 ['Best Weekender Bags With Shoe Compartment','New H1, intro, FAQs, airline fit table','gym and weekender use'],
 ['Calpak Luka Duffel review','Airline fit table for 9 airlines','calpak luka duffel 27,100 (KD 0)'],
 ['Dagne Dover Dakota review','Airline fit table','dagne dover dakota backpack 4,400 (KD 0)'],
 ['Delta Personal Item Size','New section, new SEO title and description','delta personal item size'],
 ['Personal Item Size by Airline (chart)','JetBlue, Allegiant and Alaska rows, link to carry-on chart','personal item size 22,200']],[52,60,68])]
s+=[Paragraph('3. Technical and indexing work',H2)]
s+=[tbl(['Fix','Result'],[
 ['Found that 35 of 45 content pages had no link from the homepage or Guides page','Fixed with the new All Guides hub that links every page'],
 ['Footer menu on every page','Now links Carry-On Size Chart, Personal Item Size Chart and All Guides'],
 ['Internal links','Airline pages, brand pages and comparisons now link to each other in topic clusters'],
 ['Priority URLs sent to Google Search Console for indexing','First 10 URLs sent; next 10 scheduled'],
 ['Real photos','Free-licensed photos with credit captions and alt text on the new airline and bag pages'],
 ['Fact checks before publishing','Bag sizes checked against every airline limit; 3 wrong fit claims corrected before going live']],[90,90])]
s+=[Paragraph('4. Search visibility this week',H2)]
s+=[tbl(['Search term','Our Google position'],[
 ['longchamp travel bag small','1'],['casual travel bag','1'],['calpak duffel','2'],['longchamp travel','2'],['cute travel bag','2'],
 ['duffle bag for travelling','2'],['laptop bag with compartments for women','2'],['calpak','2.5'],['laptop bag','2.5'],
 ['le pliage travel bag','2.7'],['best travel bag','3'],['longchamp travel bag','3'],['away weekender bag','4']],[120,60])]
s+=[Spacer(1,4),Paragraph('Source: Google Search Console, December 2026. Average position across the site stayed between 3 and 4.',C)]
s+=[Paragraph('5. Plan for next week',H2)]
s+=[tbl(['Task','Type'],[
 ['Continue indexing requests for the remaining priority URLs (10 per day)','Technical'],
 ['Paste the new Yoast SEO titles on 6 comparison pages','On-page'],
 ['Backlinks: Pinterest pins per page, Reddit and Quora answers on carry-on and personal item sizes','Off-page'],
 ['Deepen the pages that already rank instead of adding many new pages','Content'],
 ['Upload the IndexNow key file for Bing and Yahoo','Technical'],
 ['Add affiliate links for the 5 wheeled underseat bags','Monetization']],[140,40])]
doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=16*mm,bottomMargin=16*mm,title='Weekly SEO Report buyingasst.com Dec 24 to 30 2026',author='SEO team')
doc.build(s,onFirstPage=footer,onLaterPages=footer)
