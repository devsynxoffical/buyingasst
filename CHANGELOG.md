# Changes made on buyingasst.com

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
