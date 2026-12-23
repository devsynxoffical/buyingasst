# buyingasst.com master plan: SEO, AEO, GEO

Version 1, 2026-12-23. Goal: impressions, clicks and AI citations for women's work and travel bag searches in the US.

Terms used:
- **SEO**: ranking in Google and Bing blue links.
- **AEO** (answer engine optimization): getting picked for featured snippets, "People also ask" and Google AI Overviews.
- **GEO** (generative engine optimization): getting cited by ChatGPT, Perplexity, Gemini, Copilot and Claude.

---

## 1. Where the site stands today

| Area | Status | Notes |
|---|---|---|
| Technical base | Good | WordPress 7.2, Yoast, WP Rocket, clean sitemap, canonicals, 1 H1 per page |
| Meta descriptions | Fixed | 9 pages fixed on 2026-12-23. 2 categories still to do by hand |
| Schema | Mostly fixed | FAQ + ItemList on comparisons; Product review schema on 3 reviews; FAQ schema on all guides |
| Internal links | Improved | Reviews and comparisons now cross-link |
| Content volume | Weak | 13 live articles. Biggest gap |
| Authority (links, mentions) | Unknown, likely near zero | No SEO tool credits to measure |
| Trust (E-E-A-T) | Weak | No named author, research-only reviews, illustration images |
| Bot access | Needs checking | Hostinger CDN returned 403 to a bingbot request and 429 to GPTBot in our test |
| Drafts waiting | 10 | 6 airline pages (numbers to check), 4 guides (need images) |

---

## 2. Do first: blockers only you can fix (week 1)

These are ordered by impact. Nothing else in this plan works well until 1 to 4 are done.

1. **Check Hostinger bot blocking.** hPanel > Websites > buyingasst.com > Security (and "AI Audit" / bot protection if shown). Allow Googlebot, Bingbot, OAI-SearchBot, ChatGPT-User, GPTBot, PerplexityBot, ClaudeBot, Google-Extended. ChatGPT search and Copilot use Bing's index: if Bing cannot crawl, the site is invisible there.
2. **Google Search Console.** Add the domain property, submit `https://buyingasst.com/sitemap_index.xml`, request indexing for the top 10 URLs. Add me as a user or share exports so I can read real queries.
3. **Bing Webmaster Tools.** Import from Search Console (2 minutes). Submit the sitemap. Run URL Inspection on the homepage: this confirms whether Bingbot really gets blocked.
4. **IndexNow.** In Bing Webmaster Tools, enable IndexNow, or install the free "IndexNow" plugin by Microsoft. New and updated pages then get crawled within hours by Bing, Yandex, Seznam and Naver.
5. **Google Analytics 4** (or Site Kit by Google). Needed to count affiliate clicks (`/go/` links) as conversions.
6. **Change passwords** shared in chat: WordPress admin and Hostinger FTP.
7. **Social profiles.** Send the URLs (Pinterest exists, the site has a Pinterest verify tag). I add them to Yoast so Google and AI tools link the brand entity.
8. **Real author.** A real person (name, photo, 2 to 3 line bio, LinkedIn) who signs the content. "Editorial Team" alone is weak for product reviews.
9. **Category meta descriptions** in Yoast (Posts > Categories > Flights / Sizing). Text in `content/fixes/meta-descriptions.csv`.

---

## 3. Technical SEO (ongoing, mostly done by me)

| Task | Owner | When |
|---|---|---|
| Keep sitemap clean, no empty categories indexed | Me | Monthly check |
| Remove empty "Materials" and "Uncategorized" categories from menus | You or me | Week 1 |
| Core Web Vitals check (PageSpeed API quota was exhausted on 2026-12-23) | Me | Week 2 |
| Image file names and alt text describing the product and view | Me | Every new page |
| Unique featured image and Open Graph image per article | You (generate), me (attach) | Every new page |
| Redirect any changed slug (Yoast Premium or Redirection plugin) | Me | When needed |
| Fix broken outbound brand links (brands change URLs often) | Me | Monthly |
| Theme: show the category description and hub intro text | Developer | Month 1 |

---

## 4. On-page templates (every page follows these)

### Comparison page ("best X")
1. H1 with the exact keyword.
2. "Prices checked on [date]" line + disclosure.
3. **Short answer** paragraph (40 to 60 words): the top pick and why. This is the snippet and AI answer target.
4. Quick comparison table: name, price, laptop fit, weight, size, material, returns.
5. One section per product: who it is for, specs, "what we like", "watch out for", link to review if one exists.
6. How to choose (buyer's guide).
7. FAQ (4 to 6 questions taken from "People also ask").
8. Schema: ItemList + FAQPage + Product per item.

### Review page
1. Verdict box first (buy it if / skip it if).
2. Specs table.
3. Honest label: "tested in person" or "research based".
4. Own photos once possible.
5. Links to every comparison the product appears in.
6. Schema: Product + Review with pros and cons. Add a star rating only after a hands-on test.

### Guide page (informational)
1. **Short answer** first.
2. Numbers in a table (sizes, weights).
3. Steps or checklist.
4. 2+ links to comparison pages (this is how guides earn money).
5. FAQ + FAQPage schema.

### Writing rules (AEO and GEO friendly)
- Answer the question in the first 2 sentences.
- One idea per paragraph, max 3 sentences.
- Use exact numbers with units, and say where they come from and when you checked.
- Use the question as a heading, the way people type it.
- Tables for anything that compares more than 2 things.

---

## 5. Content plan: 12 weeks, 44 pages

Priority: **A** = fast to rank (informational, low competition), **B** = money page, **C** = brand or "vs" page.
Status "draft" = already in WordPress.

### Weeks 1 to 2: publish what is ready + airline cluster
| # | Page | Keyword | Type | Pri | Status |
|---|---|---|---|---|---|
| 1 | Personal item size by airline (chart) | personal item size for airlines | Guide hub | A | draft |
| 2 | United personal item size | united personal item size | Guide | A | draft |
| 3 | American Airlines personal item size | american airlines personal item size | Guide | A | draft |
| 4 | Southwest personal item size | southwest personal item size | Guide | A | draft |
| 5 | Spirit personal item size | spirit personal item size | Guide | A | draft |
| 6 | Frontier personal item size | personal item size frontier | Guide | A | draft |
| 7 | 17 inch laptop tote sizing | laptop tote for women 17 inch | Guide | A | draft |
| 8 | Duffle vs weekender bag | duffle vs weekender bag | Guide | A | draft |
| 9 | Laptop tote vs backpack for work | laptop tote vs backpack | Guide | A | draft |
| 10 | Pack a personal item for 5 days | how to pack a personal item for 5 days | Guide | A | draft |
| 11 | JetBlue personal item size | jetblue personal item size | Guide | A | to write |
| 12 | Alaska Airlines personal item size | alaska airlines personal item size | Guide | A | to write |
| 13 | Allegiant personal item size | personal item size allegiant | Guide | A | to write |

### Weeks 3 to 6: money pages
| # | Page | Keyword | Type | Pri |
|---|---|---|---|---|
| 14 | Best travel totes with a trolley sleeve | best travel tote with trolley sleeve | Comparison | B |
| 15 | Best carry on bags for women | best carry on bag for women | Comparison | B |
| 16 | Best leather laptop totes for women | laptop tote for women leather | Comparison | B |
| 17 | Best convertible backpack totes for work | convertible backpack tote for work | Comparison | B |
| 18 | Best work bags for nurses | nurse work bags for women | Comparison | B |
| 19 | Best teacher tote bags with a laptop compartment | teacher tote bag with laptop compartment | Comparison | B |
| 20 | Best weekender bags with wheels | best weekender bag with wheels | Comparison | B |
| 21 | Best 17 inch laptop totes | laptop tote for women 17 inch | Comparison | B |
| 22 | Best travel totes with a zipper for flights | best travel tote for airplane with zipper | Comparison | B |
| 23 | Best underseat bags with wheels | underseat bag with wheels | Comparison | B |
| 24 | Best work backpacks with a lunch compartment | work backpack for women with lunch compartment | Comparison | B |
| 25 | Best waterproof work backpacks for women | work backpack for women waterproof | Comparison | B |

### Weeks 7 to 9: brand reviews and "vs" pages
| # | Page | Keyword | Type | Pri |
|---|---|---|---|---|
| 26 | Béis Weekender review | beis weekender bag review | Review | C |
| 27 | Béis Weekender vs Mini Weekender | beis weekender vs mini weekender | Vs | C |
| 28 | Calpak vs Béis | calpak vs beis | Vs | C |
| 29 | Longchamp Le Pliage sizes compared | longchamp le pliage large vs medium | Guide | C |
| 30 | Lo and Sons O.G. 2 review | lo and sons og 2 | Review | C |
| 31 | Dagne Dover Landon Carryall review | dagne dover landon carryall | Review | C |
| 32 | Cuyana tote dupes | cuyana tote dupe | Comparison | C |
| 33 | Béis Weekender dupes | beis weekender dupe | Comparison | C |
| 34 | MZ Wallace Metro Tote review | mz wallace tote | Review | C |

### Weeks 10 to 12: supporting guides
| # | Page | Keyword | Type | Pri |
|---|---|---|---|---|
| 35 | Underseat bag dimensions explained | underseat bag dimensions | Guide | A |
| 36 | Carry-on size by airline (chart) | carry on size by airline | Guide hub | A |
| 37 | Basic Economy bag rules by airline | basic economy personal item | Guide | A |
| 38 | What size weekender bag do I need | weekender bag size | Guide | A |
| 39 | How to measure a bag for airline size | how to measure carry on bag | Guide | A |
| 40 | Nylon vs leather work bags | nylon vs leather tote | Guide | A |
| 41 | What to pack in a work bag (checklist) | work bag essentials | Guide | A |
| 42 | Nurse work bag essentials | nurse work bag essentials | Guide | A |
| 43 | Teacher tote bag organization | teacher tote bag organizer | Guide | A |
| 44 | Personal item bag vs backpack | personal item bag vs backpack | Guide | A |

**Every new page:** linked from its hub, links to 2+ money pages, own featured image, FAQ schema, IndexNow ping, and added to the internal link plan.

**Refresh cycle:** comparisons re-checked every 60 days (prices, stock, specs). Change "Prices checked on" and the dateModified only when something was really checked.

---

## 6. AEO plan (featured snippets, People also ask, AI Overviews)

1. **Short answer block** on every page (done on all existing pages; keep the format).
2. **FAQ sections built from real "People also ask" questions.** Pull them from Search Console queries once connected, and from Google Autocomplete (`audit/google-autocomplete-*.json`).
3. **Tables for numbers.** Google pulls table snippets for "size", "dimensions", "vs" queries.
4. **Definitions** in one sentence for "what is a personal item", "what is a weekender bag".
5. **Schema everywhere** (done): FAQPage, ItemList, Product + Review, Article, BreadcrumbList.
6. **Track** which queries show a snippet using Search Console's search appearance filter, and rewrite the short answer on pages that sit in positions 2 to 8.

---

## 7. GEO plan (ChatGPT, Perplexity, Gemini, Copilot, Claude)

AI assistants cite pages that are crawlable, specific, sourced and mentioned elsewhere.

1. **Crawl access** (section 2, item 1). Bing indexing matters most for ChatGPT and Copilot.
2. **llms.txt** already generated by Yoast at `/llms.txt`. Keep Yoast's llms.txt option on. It updates as pages are published.
3. **Citable facts.** Each page should contain unique, dated, sourced numbers that AI can quote: "A 16 inch MacBook Pro is 14.01 inches wide (Apple, checked Nov 30, 2026)". The airline chart and the comparison tables are ideal for this.
4. **Original data page** (high value): "We measured 50 bags: real vs claimed laptop fit" or "Personal item size limits of 15 airlines in one table". Original data earns AI citations and natural links.
5. **Entity consistency.** Same name ("Buying Assistant"), same description, same logo on the site, Pinterest, any social profile and directories. Add the profiles to Yoast's Organization schema (`sameAs`).
6. **Mentions on the places AI reads**: Reddit (r/onebag, r/HerOneBag, r/travel, r/nursing), Quora answers, Pinterest. Answer real questions with useful detail. Link only when it really helps. No spam.
7. **Test monthly**: ask ChatGPT, Perplexity, Gemini and Copilot 20 fixed prompts ("best personal item bag for Spirit", "what size tote for a 16 inch laptop"). Log whether buyingasst.com is cited. Template in section 10.

---

## 8. Trust plan (E-E-A-T)

| Step | Why | When |
|---|---|---|
| Named author with bio and photo | Google's reviews system wants a real expert | Month 1 |
| "How we researched this" box on every comparison | Shows method | Month 1 (template) |
| Buy or borrow the 5 most important bags and photograph them | Hands-on proof, unique images, Google Images traffic | Months 2 to 3 |
| Mark reviews "tested in person" once true | Unlocks star ratings in schema | After testing |
| Update log on each comparison ("What changed") | Freshness signal | Ongoing |
| Contact page with a business address (Smart Hypes LTD) | Trust signal | Month 1 |

---

## 9. Off-page plan (links and mentions)

1. **Pinterest** (largest free channel for women's bags): 5 pins per article (size charts, comparison tables, packing lists). Fresh pins weekly. Rich pins on (via Yoast Open Graph).
2. **Brand outreach**: tell each brand you feature that they are ranked, and ask for a link from their press page.
3. **Journalist requests**: answer travel and work-bag questions on Qwoted, Featured.com and Help a B2B Writer. 2 to 3 per week.
4. **Linkable assets**: airline size chart, original measurement study, printable packing lists.
5. **Guest posts** on travel and career blogs: 1 per month, only on relevant sites.
6. **Avoid** paid link packages and link exchanges. They risk a penalty.

---

## 10. Measuring results

| Metric | Source | Check |
|---|---|---|
| Impressions, clicks, CTR, average position | Search Console | Weekly |
| Pages indexed vs submitted | Search Console | Weekly |
| Bing impressions and clicks | Bing Webmaster Tools | Weekly |
| Affiliate clicks (`/go/` links) | GA4 event | Weekly |
| AI citations (20 fixed prompts × 4 assistants) | Manual log | Monthly |
| Referring domains | Search Console links report / SEO tool | Monthly |

**Milestones** (realistic for a new affiliate site; no keyword volume data yet):
- Month 1: all pages indexed in Google and Bing; first impressions on airline and sizing guides.
- Month 3: 40+ pages live; steady daily impressions; first page-1 rankings on long-tail guide queries; first AI citations.
- Month 6: money pages moving into the top 10 for long-tail "best X for women" terms; affiliate clicks every day.

**Monthly AI citation log columns:** date, prompt, assistant, cited (yes/no), cited URL, competitor cited.

---

## 11. Who does what

| Me (Claude, via WordPress API) | You / team |
|---|---|
| Write and format all pages and schema | Hostinger bot settings, Search Console, Bing, GA4 |
| Meta titles, descriptions, internal links | Check airline numbers and brand prices before publish (until I get access to those sites) |
| Monthly technical checks and fixes | Generate featured images from my prompts |
| Refresh comparisons when given updated data | Real author profile, product photos |
| Read Search Console data and adjust pages | Pinterest, Reddit, outreach |

**To speed me up:** allow brand and airline websites in this environment so I can check prices and rules myself, and top up OpenSEO or Semrush credits for keyword volumes and rank tracking.
