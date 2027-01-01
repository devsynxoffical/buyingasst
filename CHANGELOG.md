# Changes made on buyingasst.com

## 2027-01-01 internal links, priority 1
- Added 12 contextual links from research/internal-linking-strategy-2027-01-01.md (rows 9 to 20), each inside the section where the reader needs it:
  - To /best-underseat-luggage-with-wheels/ from the 5-day personal item guide, both size charts, and the Frontier and Spirit personal item pages. The airline page links say plainly that none of the wheeled bags fits 18 x 14 x 8 on paper, so they do not oversell.
  - To /best-work-bags-under-200/ from the 16 and 17 inch laptop tote guides.
  - Also: tote vs backpack to travel totes, overnight bags to shoe compartment weekenders, carry-on weekenders to overnight bags, Calpak review to gym bags, personal item vs backpack to the Béis Travel Backpack.
- List items were added as wp:list-item blocks, so the block editor stays valid. Script: content/fixes/p1-links-2027-01-01/_apply_p1_links.py
- Not done: rows 1 to 8 (homepage "Popular guides" block). The homepage is built by the carrywise theme template; page 31 has no content, so it cannot be changed through the REST API. It needs a theme or Customizer change.

## 2026-12-23 (live)
- Yoast meta descriptions added to 9 pages: about, contact-us, brand-partnerships, how-we-compare, guides, affiliate-disclosure, terms, privacy-policy, cookie-policy (text in `content/fixes/meta-descriptions.csv`).
- Product + editorial Review JSON-LD (pros and cons, no star rating) appended as a Custom HTML block to the 3 reviews: Cuyana System Tote, Calpak Luka Duffel, Dagne Dover Dakota.
- Category descriptions set for Flights and Sizing (the theme does not show them yet; Yoast category meta descriptions still to be set by hand).

## 2026-12-23 (drafts, not published)
- 6 airline posts created as drafts in Flights, with Yoast title, meta description and focus keyword:
  personal-item-size-by-airline (313), united (316), american-airlines (311), southwest (314), spirit (315), frontier (312).
  Check the numbers in `content/new-pages/VERIFY-BEFORE-PUBLISHING.md`, replace `[DATE]`, add a featured image, then publish.

## 2026-12-23 batch 2 (drafts, not published)
- 4 evergreen guides as drafts: 17-inch-laptop-tote (317), duffle-vs-weekender-bag (318), laptop-tote-vs-backpack-for-work (319), pack-personal-item-5-days (320).
  Need a featured image each (prompts in `content/new-pages/batch2/FEATURED-IMAGE-PROMPTS.md`), then publish.
- Access now via WordPress application password "Claude SEO" (revoke in Users > Profile).

## 2026-12-23 batch 3 (live)
- Internal links: Cuyana review linked from the work totes comparison; Calpak Luka review linked from 3 comparisons (nylon weekenders, personal item bags, shoe compartment weekenders); Luka review now links to 2 more comparisons.
- FAQPage JSON-LD added to the 3 live guides (16-inch tote, 3-day packing list, Delta) and to all 10 drafts.
- All 10 drafts reassigned to the "Buying Assistant Editorial Team" author (were under the SEO Team login).
- Note: draft content in WordPress now has the FAQ schema block appended; repo HTML files are the pre-schema version.
- Found: Hostinger CDN answered a bingbot request with 403 and GPTBot with 429. Needs checking in hPanel and Bing Webmaster Tools.

## 2026-12-23 batch 4
- Alt text added to 3 media files that had none (Calpak Luka images, white logo).
- Tried to verify airline rules automatically: united.com and aa.com refuse automated access, others render rules with JavaScript or moved URLs. Airline drafts still need a manual check.
- No social profile links found on the site, so Organization sameAs cannot be set until profiles are supplied.

## 2026-12-23 batch 5 (live)
- Published 4 guides: /17-inch-laptop-tote/, /duffle-vs-weekender-bag/, /laptop-tote-vs-backpack-for-work/, /pack-personal-item-5-days/. Verified live: title, meta description, FAQ schema, in post sitemap. Theme shows guides as text cards, so the missing featured image does not break the layout; add images later for social and Google Discover.

## 2026-12-23 batch 6 (live)
- Airline figures checked on official sites (United, American, Spirit, Frontier, Southwest, Allegiant pages). Southwest rewritten: no published personal item size. Allegiant chart row corrected to 8 x 14 x 18 in. Alaska row changed to "No exact size published".
- Published 6 airline pages: hub /personal-item-size-by-airline/ plus United, American, Southwest, Spirit, Frontier. Delta guide links to all of them.
- Search Console connected through OpenSEO (sc-domain:buyingasst.com). Snapshot in audit/SEARCH-CONSOLE-2026-12-23.md.

## 2026-12-24 batch 7 (live)
- Published /jetblue-personal-item-size/ (post 362), /allegiant-personal-item-size/ (363), /carry-on-size-by-airline/ (364). Rules checked on jetblue.com, allegiantair.com, delta.com, alaskaair.com and the other airline pages on Dec 24, 2026.
- Personal item hub now lists JetBlue and Allegiant as full rows, with Alaska as an extra row; all airline pages link to the carry-on chart.
- Carry-on chart links to the weekender comparisons and the duffle vs weekender guide.
- Delta guide link block updated with JetBlue, Allegiant and the carry-on chart.

## 2026-12-24 batch 8 (live)
- Published /alaska-airlines-personal-item-size/ (368). Alaska now a full row in the personal item chart and linked from the carry-on chart.
- Published 6 guides: /underseat-bag-dimensions/ (369), /how-to-measure-carry-on-bag/ (370), /weekender-bag-size/ (371), /nylon-vs-leather-tote/ (372), /work-bag-essentials/ (373), /personal-item-bag-vs-backpack/ (374). Each has an SEO title, meta description, focus keyword and FAQ schema. Generator: content/new-pages/batch3/.
- Comparison 191 (personal item bags): new section "Is the Calpak Luka Duffel a personal item?" with an airline fit table. The page already shows for Calpak searches at positions 3 to 6. The Delta-only link is replaced by the airline chart and underseat guide.
- Related guide links appended to comparisons 282, 185, 151, 131, 251, 238 and review 123. Backups in scratchpad ba/backup_batch8_links.json.

## 2026-12-24 batch 9 (live)
- Money pages published as posts (the theme's comparison product tables use post meta the REST API does not expose, so these are built in block content with their own tables and /go/ links):
  - /best-carry-on-weekender-bags/ (383): 7 picks, fit matrix against 4 groups of airline carry-on limits.
  - /best-travel-totes-with-trolley-sleeve/ (384): 6 picks.
- Product prices and specs reused from the site's own comparisons (brand sites, Nov 30 and Dec 14, 2026): content/new-pages/money/product-specs-from-site.json. All 13 /go/ links checked (302 to brand).
- FAQPage and ItemList schema on both. Links added from comparisons 282, 185, 151, 191, 131, 251 and posts 364, 371, 374.
- Next: move these into the /best/ comparison template once product meta can be set in wp-admin.

## 2026-12-25 batch 10 (live)
- /best-underseat-luggage-with-wheels/ (394): 5 picks (Travelpro Maxlite 5, Samsonite Theorym Underseater, Calpak Ambeur Mini, Hue Mini, Luka Mini). Specs and prices checked on calpaktravel.com, travelpro.com and shop.samsonite.com on Dec 25, 2026. Finding: none fits the 18 x 14 x 8 in personal item limit on paper (8.5 to 9 in deep).
  - These 5 products are not in the WordPress product list, so they link straight to the brand pages with no affiliate tracking. Add them as cw_product with affiliate URLs in wp-admin, then swap the links to /go/.
- /best-work-bags-under-200/ (395): 4 picks from existing product data, /go/ links checked.
- Links added from comparisons 191, 131, 251, 238 and posts 369, 373, 374.
- Allowed brand hosts in the environment: beistravel.com, www.calpaktravel.com, www.travelpro.com, www.samsonite.com, monos.com, www.awaytravel.com.

## 2026-12-25 batch 11 (live): upgrades to low-ranking pages
- Search Console (Nov 20 to Dec 25): no page lost rankings. All checked pages are "Crawled - currently not indexed" (last crawl Dec 14 to 15). Low positions: Delta guide 42 to 81, "nylon laptop tote" 57, "nylon weekender bags" 67. Personal item comparison holds positions 2 to 5 for Calpak searches.
- Added data sections built from brand specs (content/upgrades/_upgrade_pages_batch11.py):
  - Work backpacks (238), nylon weekenders (282), shoe compartment weekenders (151), leather weekenders (185): airline fit tables.
  - Work totes (131), nylon laptop totes (251): laptop fit charts (13 to 16 in) with weights.
  - Delta guide (202): new section "Is a backpack a personal item on Delta?" with a bag size table; Yoast title and description rewritten.
- Yoast title and description for cw_comparison posts are not writable through the REST API; change them in wp-admin if needed.

## 2026-12-25 batch 12 (in progress): real photos
- Owner rule: every post and page gets a featured image plus captioned in-content images, real free-licensed photos only (no illustrations, no brand product photos).
- Source: Wikimedia Commons, credited in each caption with author, link and license (content/images/_place_photos.py).
- Done: /carry-on-size-by-airline/ (364) and /how-to-measure-carry-on-bag/ (370), featured photo plus one in-content photo each.
- Blocked: Wikimedia, Openverse and Unsplash rate-limit or block this cloud connection, so the other 22 posts are still waiting for photos.

## 2026-12-25 batch 13: high-volume, low-difficulty keywords
Keyword data from OpenSEO (US monthly volume, difficulty). Prices checked on brand stores Dec 25, 2026.
- New: /frontier-carry-on-size/ (22,200/mo, KD 14), /spirit-carry-on-size/ (8,100/mo, KD 0), each with a 12 bag fit table, real photos, FAQ schema.
- New: /away-everywhere-bag/ (2,900/mo), /beis-mini-weekender/ (4,400/mo), /monos-metro-backpack/ (1,600/mo): specs, airline fit table for 9 airlines, pros and cons, FAQ schema.
- Calpak Luka Duffel review: added an airline fit table (calpak luka duffel, 27,100/mo, KD 0; the site already gets Calpak impressions).
- Internal links to the new pages from the Spirit, Frontier and carry-on hub pages and from 3 comparisons.
- Not done: IndexNow, because the key file is not on the site.

## 2026-12-26 batch 14
- New: /united-carry-on-size/ and /american-airlines-carry-on-size/, with a 12 bag fit table, real photos and FAQ schema. United's 17 x 10 x 9 personal item limit: none of the 12 bags fit on paper (the Away Everywhere Bag is 0.2 in over).
- New: /mz-wallace-metro-tote/, which compares the Large Deluxe, Medium Deluxe and Large Metro Travel Tote (mz wallace metro tote, 1,900/mo, KD 0).
- Dagne Dover Dakota review: added an airline fit table (dagne dover dakota backpack, 4,400/mo, KD 0).
- Internal links from the United and American personal item pages, the carry-on hub and 2 tote comparisons.

## 2026-12-28 batch 15: indexing discovery fix and new brand pages
- Found that 35 of 45 content pages had no link from the homepage or /guides/ (both list only recent items), so Google could only find them through the sitemap. Most were "URL is unknown to Google".
- New /all-guides/ hub that links every guide, comparison and review (content/fixes/_all_guides_hub.py, rerun after each batch).
- Footer "Explore" menu on every page now links Carry-On Size Chart, Personal Item Size Chart and All Guides.
- New pages, using OpenSEO keyword data from Dec 28: /beis-weekender/ (4,400/mo, KD 11), /beis-travel-backpack/ (2,400, KD 9), /beis-commuter-tote/ (1,900, KD 0), /longchamp-le-pliage-travel-bag/ (longchamp le pliage 49,500 KD 4; longchamp travel bag 4,400 KD 8).
- Corrected before publishing: the Longchamp L (9.1 in deep) is 0.1 in over 22 x 14 x 9 limits on paper, not within every carry-on limit.
- Featured photos added to the bag pages (a generic CC0 packing photo until product photos are available).

## 2026-12-29 batch 16: high-volume keywords into ranking pages
Keyword data: OpenSEO, US, Dec 28, 2026.
- 7 comparison pages got new keyword-led H1s, a keyword intro with internal links, and new FAQ questions (the theme adds them to the FAQ schema):
  - nylon weekender: weekender bag 40,500, travel bag 49,500, weekender bags for women 14,800, overnight bag
  - work totes: work tote bag 22,200, work totes for women 14,800, best work tote 3,600
  - nylon laptop totes: laptop bag for women 14,800 (KD 0), computer bags 8,100, nylon tote bag 4,400
  - personal item bags: personal item bag 8,100 (KD 0), underseat luggage 5,400
  - work backpacks: laptop backpack women, travel backpack women 22,200
  - leather weekender: leather weekender bag 4,400
  - shoe compartment weekender: gym bag use
- The Yoast <title> of cw_comparison pages cannot be changed through REST. Suggested titles are in the _keyword_upgrade_batch16.py 'title' fields, to paste in wp-admin.
- New: /best-gym-bags-for-women/ (gym bag women 22,200, KD 0) and /best-overnight-bags-for-women/ (overnight bag women 2,400 KD 0, overnight bag 9,900 KD 7), each with ItemList and FAQ schema.
- Corrected before publishing: the Béis bags and Quince Voyage are over the 14 in side of 22 x 14 x 9 carry-on limits on paper.

## 2027-01-01 sitemap
- Checked the Yoast XML sitemaps: 6 sub-sitemaps (posts 42, pages 10, comparisons 8, reviews 4, categories 2, authors 2). All 68 URLs return 200, are indexable and have a self-referencing canonical. robots.txt points to sitemap_index.xml.
- New HTML sitemap /sitemap/ (page 486): 61 pages in 9 topic sections, each link with its meta description, a section index, main section links and links to every XML sitemap. It is linked in the footer Legal menu (item 487). Generator: content/fixes/_html_sitemap.py, rerun after each batch.
- The WordPress application password had stopped working (401) and was replaced in the environment.
