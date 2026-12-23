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
    cv.drawString(15*mm,10*mm,'buyingasst.com  |  Weekly SEO report  |  Dec 17 to Dec 23, 2026'); cv.drawRightString(195*mm,10*mm,f'Page {doc.page}')
    cv.setStrokeColor(PEACH); cv.setLineWidth(1); cv.line(15*mm,287*mm,195*mm,287*mm); cv.restoreState()
s=[]
s+=[Paragraph('Weekly SEO Report: buyingasst.com',H1),Paragraph('Reporting week: December 17 to December 23, 2026  |  Market: United States  |  Prepared by: SEO team',SUB)]
s+=[kpis([('4','New pages published'),('6','Pages in final review'),('9','Meta descriptions fixed'),('16','Pages with new schema'),('5','Internal link fixes')]),Spacer(1,8)]
s+=[Paragraph('Summary',H2),Paragraph('This week we completed a full technical and on-page audit of all 27 indexable URLs, fixed the on-page and structured data issues we found, published 4 new guides, and prepared 6 airline guides for publishing. We also set up the content plan for the next 12 weeks (44 pages) and the SEO, AEO (answer engines) and GEO (AI assistants) strategy. The technical base of the site is solid. The main growth lever now is content volume and authority.',B)]
s+=[Paragraph('1. New pages published this week',H2)]
s+=[tbl(['Page title','URL','Target keyword','Category','Google position'],[
 ['17 Inch Laptop Tote: What Size Do You Need?','/17-inch-laptop-tote/','laptop tote for women 17 inch','Sizing','New, awaiting first index'],
 ['Duffle vs Weekender Bag: What Is the Difference?','/duffle-vs-weekender-bag/','duffle vs weekender bag','Sizing','New, awaiting first index'],
 ['Laptop Tote vs Backpack for Work: Which Is Better?','/laptop-tote-vs-backpack-for-work/','laptop tote vs backpack','Sizing','New, awaiting first index'],
 ['How to Pack a Personal Item for 5 Days','/pack-personal-item-5-days/','how to pack a personal item for 5 days','Flights','New, awaiting first index']],[52,40,40,18,30])]
s+=[Spacer(1,4),Paragraph('Each page has an SEO title, meta description, focus keyword, "short answer" block for featured snippets, comparison table, FAQ section with FAQPage schema, and 2 to 4 internal links to comparison and review pages. Positions will be reported from Google Search Console once the pages have impressions (usually 1 to 3 weeks after indexing).',C)]
s+=[Paragraph('2. Pages in final review (ready to publish)',H2)]
s+=[tbl(['Page title','URL','Target keyword','Status'],[
 ['Personal Item Size by Airline: 2026 Chart for US Airlines','/personal-item-size-by-airline/','personal item size for airlines','Airline figures being verified'],
 ['United Personal Item Size: The Rules and Bags That Fit','/united-personal-item-size/','united personal item size','Airline figures being verified'],
 ['American Airlines Personal Item Size: The Rules and Bags That Fit','/american-airlines-personal-item-size/','american airlines personal item size','Airline figures being verified'],
 ['Southwest Personal Item Size: The Rules and Bags That Fit','/southwest-personal-item-size/','southwest personal item size','Airline figures being verified'],
 ['Spirit Personal Item Size: The Rules and Bags That Fit','/spirit-personal-item-size/','spirit personal item size','Airline figures being verified'],
 ['Frontier Personal Item Size: The Rules and Bags That Fit','/frontier-personal-item-size/','personal item size frontier','Airline figures being verified']],[62,48,42,28])]
s+=[Spacer(1,4),Paragraph('Each airline page includes a rules summary, a personal item vs carry-on table, a "which bags fit" table, buying tips and FAQ schema. They link to the hub chart and to the personal item bag comparison.',C)]
s+=[Paragraph('3. Technical and on-page fixes',H2)]
s+=[tbl(['Fix','Pages affected','Result'],[
 ['Meta descriptions written and added (were missing)','About, Contact, Brand Partnerships, How We Compare, Guides, Affiliate Disclosure, Terms, Privacy Policy, Cookie Policy','Live, 115 to 131 characters each'],
 ['Product + editorial Review schema with pros and cons','Cuyana System Tote, Calpak Luka Duffel and Dagne Dover Dakota reviews','Live, eligible for pros and cons in Google results'],
 ['FAQPage schema added','16 inch tote guide, 3 day packing list, Delta guide, 4 new guides, 6 airline pages','Live on 7 pages, ready on 6'],
 ['Internal links between reviews and comparisons','Best work totes, Nylon weekenders, Personal item bags, Shoe compartment weekenders, Calpak Luka review','Live, reviews no longer isolated'],
 ['Image alt text added (was empty)','Calpak Luka images, white logo','Live'],
 ['Category descriptions added','Flights, Sizing','Saved'],
 ['Author attribution unified','All new pages under Buying Assistant Editorial Team','Done'],
 ['Secure API access for publishing (WordPress application password)','Site wide','Done, main admin password no longer needed']],[60,75,45])]
s+=[Paragraph('4. Audit results',H2)]
s+=[tbl(['Area','Finding','Status'],[
 ['Crawl and indexing','Robots.txt, Yoast sitemap index, canonicals and 1 H1 per page all correct across 27 URLs','Good'],
 ['Titles','All money pages 50 to 58 characters with the main keyword','Good'],
 ['Affiliate links','All use rel="sponsored nofollow noopener"','Good'],
 ['llms.txt (for AI assistants)','Generated by Yoast at /llms.txt','Good'],
 ['Content depth','13 articles before this week; competitors cover full topic clusters','Improving (17 live + 6 ready)'],
 ['Thin archive pages','Guides, Reviews, Best hubs and 2 categories under 300 words','Open, needs theme update'],
 ['Trust (E-E-A-T)','Reviews are research based, author is a team profile, images are illustrations','Open, plan in place'],
 ['Crawler access','Hostinger CDN answered a Bingbot test request with 403 and GPTBot with 429','Open, to confirm in Bing Webmaster Tools'],
 ['Category meta descriptions (Yoast)','Flights and Sizing have none','Open, manual step']],[38,107,35])]
s+=[Paragraph('5. Strategy set up this week',H2)]
s+=[Paragraph('<b>SEO:</b> 12 week calendar of 44 pages in 4 clusters: airline size guides, "best" comparisons, brand reviews and "vs" pages, sizing guides. Fixed templates for comparisons, reviews and guides.<br/><b>AEO:</b> answer first "short answer" blocks, tables for every size and comparison query, FAQ sections from real "People also ask" questions, FAQPage, ItemList and Product schema.<br/><b>GEO:</b> crawler access for Bing and AI bots, llms.txt, dated and sourced facts AI can quote, consistent brand entity, mentions on Pinterest and Reddit, monthly AI citation check with 20 fixed prompts across ChatGPT, Perplexity, Gemini and Copilot.',B)]
s+=[Paragraph('6. Plan for next week',H2)]
s+=[tbl(['Task','Type'],[
 ['Publish the 6 airline guides after verification','Content'],
 ['Write JetBlue, Alaska Airlines and Allegiant personal item guides','Content'],
 ['Start money pages: best travel totes with a trolley sleeve, best carry on bags for women','Content'],
 ['Submit sitemap and new URLs in Google Search Console and Bing Webmaster Tools; enable IndexNow','Technical'],
 ['Confirm Bingbot and AI crawler access on Hostinger','Technical'],
 ['Add Yoast meta descriptions for Flights and Sizing categories','On-page'],
 ['Featured images for the 4 new guides','On-page'],
 ['First baseline: impressions, clicks and positions from Search Console','Reporting']],[140,40])]
s+=[Paragraph('7. Needed from the site owner',H2)]
s+=[tbl(['Item','Why'],[
 ['Google Search Console and Bing Webmaster Tools access','Real impressions, clicks and positions for next week\'s report'],
 ['Hostinger bot settings check','Bing and AI assistants must be able to crawl the site'],
 ['Social profile URLs (Pinterest and others)','Brand entity in schema, used by Google and AI assistants'],
 ['Named author (name, photo, short bio)','Trust signal for product reviews'],
 ['Change WordPress admin and FTP passwords','They were shared in a chat']],[80,100])]
doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=16*mm,bottomMargin=16*mm,title='Weekly SEO Report buyingasst.com Dec 17 to 23 2026',author='SEO team')
doc.build(s,onFirstPage=footer,onLaterPages=footer)
