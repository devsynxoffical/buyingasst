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
    cv.drawString(15*mm,10*mm,'buyingasst.com  |  Google indexing audit and recovery plan  |  January 1, 2027'); cv.drawRightString(195*mm,10*mm,f'Page {doc.page}')
    cv.restoreState()
P=lambda t:Paragraph(t,B)
CNI='Crawled, not indexed'; UNK='Unknown to Google'; IDX='Indexed'
# url, status, last crawl, group
U=[('/',IDX,'Dec 28','home'),
('/best/nylon-weekender-bags-for-women/',CNI,'Dec 31','cmpH1'),('/best/best-work-totes-for-women/',CNI,'Dec 31','cmp'),('/best/nylon-laptop-totes/',CNI,'Dec 31','cmpH1'),
('/best/personal-item-bags-with-trolley-sleeve/',CNI,'Dec 31','cmpH1'),('/best/weekender-bags-with-shoe-compartment/',CNI,'Jan 1','cmpH1'),('/best/work-backpacks-for-women/',CNI,'Jan 1','cmp'),
('/best/leather-weekender-bags-for-women/',UNK,'Never','cmpU'),
('/reviews/calpak-luka-duffel-review/',CNI,'Dec 31','rev'),('/reviews/dagne-dover-dakota-backpack-review/',CNI,'Dec 21','rev'),('/reviews/cuyana-system-tote-review/',CNI,'Dec 14','revold'),
('/longchamp-le-pliage-travel-bag/',CNI,'Dec 31','brand'),('/beis-weekender/',CNI,'Jan 1','brand'),('/beis-mini-weekender/',CNI,'Dec 25','brand'),('/away-everywhere-bag/',CNI,'Dec 25','brand'),('/monos-metro-backpack/',CNI,'Dec 25','brand'),
('/beis-travel-backpack/',UNK,'Never','brandU'),('/beis-commuter-tote/',UNK,'Never','brandU'),('/mz-wallace-metro-tote/',UNK,'Never','brandU'),
('/carry-on-size-by-airline/',CNI,'Dec 31','chart'),('/personal-item-size-by-airline/',CNI,'Dec 31','chart'),
('/frontier-personal-item-size/',CNI,'Jan 1','air'),('/united-personal-item-size/',CNI,'Jan 1','air'),('/spirit-personal-item-size/',CNI,'Jan 1','air'),('/american-airlines-personal-item-size/',CNI,'Jan 1','air'),('/delta-personal-item-size/',CNI,'Jan 1','air'),
('/frontier-carry-on-size/',CNI,'Dec 25','air'),('/spirit-carry-on-size/',CNI,'Dec 25','air'),('/united-carry-on-size/',CNI,'Jan 1','air'),
('/american-airlines-carry-on-size/',UNK,'Never','airU'),('/southwest-personal-item-size/',UNK,'Never','airU'),('/jetblue-personal-item-size/',UNK,'Never','airU'),('/allegiant-personal-item-size/',UNK,'Never','airU'),('/alaska-airlines-personal-item-size/',UNK,'Never','airU'),
('/best-gym-bags-for-women/',CNI,'Dec 31','list'),('/best-overnight-bags-for-women/',CNI,'Jan 1','list'),
('/best-carry-on-weekender-bags/',UNK,'Never','listU'),('/best-travel-totes-with-trolley-sleeve/',UNK,'Never','listU'),('/best-underseat-luggage-with-wheels/',UNK,'Never','listU'),('/best-work-bags-under-200/',UNK,'Never','listU'),
('/16-inch-laptop-tote/',CNI,'Dec 22','guide'),
('/17-inch-laptop-tote/',UNK,'Never','guideU'),('/3-day-trip-packing-list/',UNK,'Never','guideU'),('/duffle-vs-weekender-bag/',UNK,'Never','guideU'),('/laptop-tote-vs-backpack-for-work/',UNK,'Never','guideU'),
('/pack-personal-item-5-days/',UNK,'Never','guideU'),('/personal-item-bag-vs-backpack/',UNK,'Never','guideU'),('/underseat-bag-dimensions/',UNK,'Never','guideU'),('/how-to-measure-carry-on-bag/',UNK,'Never','guideU'),
('/weekender-bag-size/',UNK,'Never','guideU'),('/nylon-vs-leather-tote/',UNK,'Never','guideU'),('/work-bag-essentials/',UNK,'Never','guideU'),
('/all-guides/',CNI,'Dec 31','hub'),('/sitemap/',UNK,'Never','hub'),('/best/',UNK,'Never','arch'),('/reviews/',UNK,'Never','arch'),('/guides/',UNK,'Never','arch'),
('/category/flights/',UNK,'Never','cat'),('/category/sizing/',UNK,'Never','cat'),('/offers/',CNI,'Dec 24','offers'),
('/author/editorial-team/',UNK,'Never','author'),('/author/buying-asst-seo-team/',UNK,'Never','authorSEO'),
('/about/',CNI,'Dec 22','trust'),('/how-we-compare/',UNK,'Never','trust'),('/affiliate-disclosure/',UNK,'Never','trust'),('/contact-us/',UNK,'Never','trust'),('/brand-partnerships/',UNK,'Never','trust'),
('/privacy-policy/',CNI,'Dec 14','legal'),('/terms/',CNI,'Dec 15','legal'),('/cookie-policy/',UNK,'Never','legal')]
R={'home':('Indexed.','Keep. Add a "Popular guides" block in the homepage body linking the 10 priority pages (homepage links carry the most weight).'),
'cmpH1':('Crawled recently, held back: new site with low authority; H1 broadened on Dec 29 now overlaps other pages.','Restore the focused H1, add unique value (summary table, answer first intro), then request indexing once.'),
'cmp':('Crawled recently, held back by site level quality and authority signals.','Add an answer first intro and one unique data table; request indexing once after the change.'),
'cmpU':('Never fetched; few contextual links.','Link from nylon weekender and shoe compartment pages; request indexing.'),
'rev':('Crawled, held back. Research based review with no first hand testing signals.','Add first hand details if available (own photos, measurements), sources list and update date; request indexing.'),
'revold':('Last crawl Dec 14; page unchanged since.','Refresh content (prices, airline fit table), add links from work totes; request indexing.'),
'brand':('Crawled, held back: brand spec pages look similar to each other and to brand sites.','Add unique comparisons (vs alternatives), owner review themes, size photos; link from the matching comparison page.'),
'brandU':('Never fetched; 2 to 4 contextual links only.','Add links from comparison pages (work totes, backpacks); request indexing.'),
'chart':('Crawled, held back; hubs with tables similar to airline sites.','Add a "last verified" date, sources, a quick fit checker table; link from the homepage body.'),
'air':('Crawled, held back: many airline pages share one template.','Make each page distinct: fees, exceptions, gate check rules, real bag photos; keep the shared fit table below unique content.'),
'airU':('Never fetched; discovered only via hubs and footer.','Request indexing; link from the related airline pages and the charts with descriptive anchors.'),
'list':('New page, crawled Dec 31 / Jan 1, not indexed yet.','Wait 2 to 4 weeks; add links from comparison pages; do not re-request unless content changes.'),
'listU':('Never fetched.','Request indexing; add links from the related comparison pages.'),
'guide':('Crawled Dec 22, held back.','Add internal links from work totes and laptop totes; refresh; request indexing.'),
'guideU':('Never fetched; 2 to 7 contextual links.','Request indexing in priority order; add 2 more contextual links from ranking pages.'),
'hub':('Navigation hub. Low standalone search value.','No indexing request needed; its job is discovery. Keep linked in the footer.'),
'arch':('Archive page with little unique text.','Add a 100 to 150 word intro; indexing optional.'),
'cat':('Category archive, not linked in navigation.','Add a short description and link from the footer, or set to noindex if not used.'),
'offers':('Thin archive (Reader Offers).','Set to noindex until it has real offers, or remove the homepage link.'),
'author':('Author archive duplicates the guides list.','Keep one author page with a real bio (E-E-A-T); indexing optional.'),
'authorSEO':('14 posts show the byline "Buying Assistant SEO Team" (the API user).','Reassign the 14 posts to the Editorial Team author; set this archive to noindex.'),
'trust':('Trust page, not requested.','Request indexing once for About, How We Compare and Affiliate Disclosure (E-E-A-T signals).'),
'legal':('Legal page. Low search value.','No action needed; not indexing these is normal.')}
s=[]
s+=[Paragraph('Google Indexing Audit and Recovery Plan',H1),Paragraph('Site: buyingasst.com  |  Checked: January 1, 2027  |  Sources: Google Search Console URL Inspection (all 70 URLs), full site crawl, XML sitemaps, robots.txt',SUB)]
s+=[kpis([('1','Indexed'),('32','Crawled, not indexed'),('37','Unknown to Google'),('0','Technical blockers'),('70','URLs checked')]),Spacer(1,8)]
s+=[Paragraph('Summary',H2),P('There is no technical block. Every URL returns 200, allows indexing, has a self canonical that Google accepts, and is in the XML sitemap. Google has indexed only the homepage. 32 pages were crawled and held back ("Crawled, currently not indexed"), which is a quality and site authority decision, not an error. 37 pages have never been fetched ("URL is unknown to Google"). The recovery plan focuses on: making each page clearly more useful and distinct, stronger internal links from the indexed homepage, a small number of well chosen indexing requests, and external signals (links and mentions). No method can guarantee indexing; these are the steps Google documents.')]
s+=[Paragraph('Checks 1 to 9',H2),tbl(['Check','Result','Status'],[
 ['1. Indexed vs not indexed','1 indexed (homepage), 69 not indexed','Main problem'],
 ['2. Crawled, currently not indexed','32 URLs, last crawls Dec 14 to Jan 1. Fetch successful, canonical accepted','Quality and authority'],
 ['3. Discovered, currently not indexed','0 in URL Inspection; 37 URLs are "unknown to Google" (not yet discovered). Check Pages report for the same list','Discovery and priority'],
 ['4. Duplicates and canonicals','All 70 self canonical; Google chose the same canonical on every crawled page. www, http, no slash and ?p= URLs 301 to the right URL; UTM URLs canonical to the clean URL; attachment pages redirect to the file','OK'],
 ['5. Sitemap errors','Yoast index with 6 sitemaps, 68 URLs, all 200 and indexable. /offers/ and guide pagination not in sitemaps (correct). Empty Materials category indexable but not in sitemap','OK, 1 minor'],
 ['6. robots.txt','Only /go/ (affiliate redirects) blocked; sitemap declared. Googlebot allowed','OK'],
 ['7. Noindex tags','No noindex on any content page; search results correctly noindex','OK'],
 ['8. Internal links and crawl depth','Every content page is 1 to 2 clicks from the homepage (footer hubs). Homepage body links 34 URLs. Weak contextual linking: 13 pages have 4 or fewer in-content links','Improve'],
 ['9. Orphan pages','No true orphans. Weakly linked: 17 inch tote, Béis Commuter Tote, duffle vs weekender, personal item bag vs backpack (2 contextual links each); Flights and Sizing categories not linked in navigation','Improve'],
 ['Extra: legacy URLs','Google still has old URLs from a previous site on this domain (/artificial-intelligence/, /athletic-training/, /author/carla/, a spam ?pcmypage URL). They return 404 or canonical to the homepage','OK, monitor'],
 ['Extra: bylines','14 posts are attributed to "Buying Assistant SEO Team"','Fix (E-E-A-T)'],
 ['Extra: Bing and AI bots','Requests with Bingbot and GPTBot user agents got 403 and 429 from the host (may only block spoofed bots)','Verify in Bing Webmaster Tools'],
 ['Extra: IndexNow','Key file missing (404), so Bing IndexNow submissions fail','Upload key file']],[45,105,30])]
s+=[PageBreak(),Paragraph('10. Every URL: status, reason and solution',H2)]
rows=[[u,st,lc,R[g][0],R[g][1]] for u,st,lc,g in U]
s+=[tbl(['URL','Google status','Last crawl','Reason','Solution'],rows,[46,22,14,46,52])]
s+=[PageBreak(),Paragraph('Indexing recovery plan',H2),tbl(['Step','When','Action'],[
 ['1','Day 1','Fix signals: restore focused H1s on 4 comparison pages; reassign 14 posts to the Editorial Team author; noindex /offers/ and the empty Materials category.'],
 ['2','Day 1','Homepage body: add a "Popular guides" block linking the 10 priority pages below (the only indexed page passes the most weight).'],
 ['3','Days 1 to 3','Internal links: add 2 or more contextual links (descriptive anchors) to each weakly linked page from related pages.'],
 ['4','Days 2 to 7','Content: answer first intros, unique tables, verified dates and sources on the comparison, review and airline pages; make airline pages distinct.'],
 ['5','Days 2 to 10','URL Inspection requests: 10 per day, unknown pages first, then improved crawled pages (list below).'],
 ['6','Day 2','Sitemaps: resubmit sitemap_index.xml in Search Console; check the Sitemaps report shows "Success" and discovered URL count.'],
 ['7','Week 1','Bing: upload the IndexNow key file, add the site to Bing Webmaster Tools, submit the sitemap, confirm Bingbot gets 200.'],
 ['8','Weeks 1 to 4','Authority: 5 to 10 genuine links or mentions (Pinterest pins per guide, helpful Reddit and Quora answers, travel blog outreach).'],
 ['9','Weekly','Monitor: Pages report (Indexed, Crawled not indexed, Discovered), URL Inspection on the 10 priority pages, Search Console performance.'],
 ['10','Week 4','Review: pages still not indexed after changes and 4 weeks get merged into a stronger page (301) or improved further.']],[12,22,146])]
s+=[Paragraph('Priority indexing requests (in order)',H2),tbl(['Day','URLs'],[
 ['Day 1','/about/, /how-we-compare/, /american-airlines-carry-on-size/, /southwest-personal-item-size/, /jetblue-personal-item-size/, /best/leather-weekender-bags-for-women/, /mz-wallace-metro-tote/, /beis-travel-backpack/, /best-underseat-luggage-with-wheels/, /best-carry-on-weekender-bags/'],
 ['Day 2','/allegiant-personal-item-size/, /alaska-airlines-personal-item-size/, /beis-commuter-tote/, /best-travel-totes-with-trolley-sleeve/, /best-work-bags-under-200/, /how-to-measure-carry-on-bag/, /underseat-bag-dimensions/, /weekender-bag-size/, /duffle-vs-weekender-bag/, /affiliate-disclosure/'],
 ['Day 3','/17-inch-laptop-tote/, /3-day-trip-packing-list/, /laptop-tote-vs-backpack-for-work/, /pack-personal-item-5-days/, /personal-item-bag-vs-backpack/, /nylon-vs-leather-tote/, /work-bag-essentials/'],
 ['After content changes','The 4 comparison pages with restored H1s, the Calpak review, the Longchamp page, the 2 size charts (crawled pages: request again only after a real change)']],[30,150])]
s+=[Paragraph('How to use the tools',H2),P('<b>URL Inspection:</b> Search Console, paste the full URL in the top bar. "URL is on Google" means indexed. Otherwise click "Test live URL" to confirm Google can fetch and render it, then "Request indexing". It adds the URL to a priority crawl queue; it does not guarantee indexing. The daily quota is about 10 to 12 requests. Re-requesting an unchanged page does not help.<br/><br/><b>XML sitemaps:</b> Sitemaps report, submit sitemap_index.xml once. Yoast updates it automatically and sets lastmod when a page changes, which helps Google find updated pages. Use the Pages report filtered by sitemap to see which submitted URLs are indexed.<br/><br/><b>Internal links:</b> the most reliable discovery and priority signal you control. Link from indexed and strong pages (homepage first) with descriptive anchor text, in the main content, not only in the footer.<br/><br/><b>Indexing API:</b> officially supported only for pages with JobPosting or BroadcastEvent (livestream) structured data. It does not apply to this site and should not be used for these pages.<br/><br/><b>IndexNow:</b> used by Bing and Yandex, not Google. Useful for Bing, Copilot and DuckDuckGo visibility once the key file is uploaded.<br/><br/><b>Avoid:</b> paid "instant indexing" services, link spam, pinging tools, auto generated pages, or using the Indexing API for normal pages. They risk manual actions and do not fix the quality signals Google uses.')]
s+=[Paragraph('Expected timeline',H2),P('Unknown pages are usually fetched within days of a request. Crawled pages are re-evaluated after Google recrawls them following real changes, typically 1 to 4 weeks. New sites often see indexing grow in steps over 1 to 3 months as links and user signals build. Indexing cannot be guaranteed.')]
doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=16*mm,bottomMargin=16*mm,title='Google indexing audit buyingasst.com',author='SEO team')
doc.build(s,onFirstPage=footer,onLaterPages=footer)
