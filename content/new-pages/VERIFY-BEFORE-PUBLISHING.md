# Check these numbers before publishing

The airline sites could not be reached from the work environment, so every airline figure below comes from
the airlines' published rules as last known, not from a fresh check. Open each page, compare, fix any number
that changed, then replace `[DATE]` in the first paragraph with the date you checked.

| Airline | Personal item in draft | Carry-on in draft | Official page |
|---|---|---|---|
| United | 9 x 10 x 17 in | 9 x 14 x 22 in | https://www.united.com/en/us/fly/baggage/carry-on-bags.html |
| American | 18 x 14 x 8 in | 22 x 14 x 9 in | https://www.aa.com/i18n/travel-info/baggage/carry-on-baggage.jsp |
| Southwest | 16.25 x 13.5 x 8 in | 24 x 16 x 10 in | https://www.southwest.com/help/baggage/carry-on-items |
| Spirit | 18 x 14 x 8 in | 22 x 18 x 10 in | https://customersupport.spirit.com |
| Frontier | 14 x 18 x 8 in | 24 x 16 x 10 in | https://faq.flyfrontier.com |
| JetBlue (hub only) | 17 x 13 x 8 in | 22 x 14 x 9 in | https://www.jetblue.com/help/baggage |
| Alaska (hub only) | no exact size | 22 x 14 x 9 in | https://www.alaskaair.com/content/travel-info/baggage/carry-on-luggage |
| Allegiant (hub only) | 16 x 15 x 7 in | 22 x 14 x 9 in | https://www.allegiantair.com/popup/optional-services-fees#baggage |

Also check the fare rules lines (United Basic Economy, Southwest recent policy changes, Spirit and Frontier bundles).

Bag dimensions come from buyingasst.com's own Delta guide (Calpak Luka Duffel, Away Everywhere Bag, Béis Mini Weekender).
If a number changes, edit `_generate_airline_pages.py` and run `python3 _generate_airline_pages.py .` to rebuild all pages and the "fits" tables.

## How to publish each page
1. New post, paste the `.html` file in the Code Editor (block markup).
2. Title = `title_h1` from the matching `.json`. Slug, Yoast SEO title, meta description and focus keyword from the same file.
3. Category: Flights. Add a featured image (size chart style).
4. Add a link from the existing Delta guide to `/personal-item-size-by-airline/`.
