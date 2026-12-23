# buyingasst.com SEO audit

Date: 2026-12-23. Method: full crawl of all 27 sitemap URLs, WordPress REST API, Google Autocomplete.
Keyword volumes not included: OpenSEO and Semrush accounts had no credits left.

## Site snapshot

- WordPress 7.2, Yoast SEO, WP Rocket, Complianz. Custom post types: `cw_comparison` (/best/), `cw_review` (/reviews/).
- Niche: premium women's work and travel bags (totes, weekenders, personal item bags), affiliate model.
- Content: 7 comparisons (1,640 to 2,490 words), 3 reviews (936 to 1,056 words), 3 guides (708 to 791 words), 9 static pages.
- Robots.txt fine (`/go/` blocked). Sitemap index fine. Canonicals present. One H1 per page.
- Affiliate links use `rel="sponsored nofollow noopener"`. Good.
- All content images have alt text and width/height. Good.

## What is already good

- Clear titles (50 to 58 chars) and meta descriptions on all money pages.
- FAQPage + ItemList schema on comparisons, Article schema on guides.
- "Prices checked on" dates and source links. Strong trust signals.

## Problems, in priority order

### 1. Too little content to rank (biggest issue)
13 indexable articles is not enough topical authority. Google ranks sites that cover a topic cluster completely.
The site has one airline guide (Delta) while users search every airline: "personal item size american airlines", "united", "southwest", "spirit", "frontier", "allegiant", "alaska".
Fix: build the clusters in `CONTENT-PLAN.md`. Drafts for the first 6 pages are in `content/new-pages/`.

### 2. Missing meta descriptions on 14 URLs
about, contact-us, brand-partnerships, how-we-compare, guides, best (hub), reviews (hub), affiliate-disclosure, terms, privacy-policy, cookie-policy, category/flights, category/sizing, author/editorial-team.
Fix: `content/fixes/meta-descriptions.csv` (paste into Yoast, or apply via API once access works).

### 3. Thin hub and archive pages
- /guides/ 61 words, /reviews/ 154, /best/ 299, /category/sizing/ 49, /category/flights/ 83.
- Empty categories "Materials" and "Uncategorized" (0 posts).
Fix: intro copy in `content/fixes/hub-intros.md`. Hide empty categories from menus; keep Yoast noindex on empty archives.

### 4. Reviews have no Product/Review schema
Review pages only output WebPage. Comparison pages have no per-product Product schema.
Fix: `content/fixes/review-schema.md` (JSON-LD per review, no fake star ratings).

### 5. Weak E-E-A-T: author is "Editorial Team"
Google's reviews system rewards first-hand experience and named experts.
Fix: create a named author (real person) with photo, bio, credentials and social links. Add "Reviewed by" and "How we researched this" boxes. Long term: own photos of bags you actually handle.

### 6. Images are generic flat illustrations
Hero and card images are vector illustrations with the same style. They are fine for design but add no information and cannot rank in Google Images for product queries.
Fix:
- Reviews and comparisons: real product photos (brand press kits / affiliate program assets, or your own photos). File names like `cuyana-system-tote-16-inch-front.webp`.
- Guides: keep illustrations but add data images (size charts, "fits / does not fit" diagrams).
- Add an Open Graph image per article (currently the same pattern everywhere).

### 7. Internal linking
Guides link to one comparison each. No links between reviews and the comparison that ranks that product.
Fix: every review links to every comparison it appears in and back. New airline pages all link to the hub and to /best/personal-item-bags-with-trolley-sleeve/.

### 8. Not checked yet (needs access)
- PageSpeed: Google API daily quota exceeded during this audit.
- Google Search Console: indexing status and real queries. Please give access or connect it.
- Backlinks: no credits on SEO tools.
