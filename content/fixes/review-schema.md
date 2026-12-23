# Review schema (Product + editorial Review with pros and cons)

Paste each block into the review page (Yoast custom schema, a Custom HTML block, or the theme's head hook).
No star rating is included on purpose: the reviews are research based, and an invented rating breaks Google's rules.
Google can show pros and cons from `positiveNotes` / `negativeNotes` for editorial reviews.

## /reviews/cuyana-system-tote-review/

```html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Product",
 "name": "Cuyana System Zipper Tote 16-inch",
 "brand": {
  "@type": "Brand",
  "name": "Cuyana"
 },
 "offers": {
  "@type": "Offer",
  "price": "498",
  "priceCurrency": "USD",
  "url": "https://buyingasst.com/reviews/cuyana-system-tote-review/"
 },
 "review": {
  "@type": "Review",
  "author": {
   "@type": "Organization",
   "name": "Buying Assistant",
   "url": "https://buyingasst.com/"
  },
  "reviewBody": "A soft, full leather work tote that fits a 15 to 16 inch laptop and zips shut, backed by a 2 year warranty.",
  "positiveNotes": {
   "@type": "ItemList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Fits a 15 to 16 inch laptop"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "Zip top closure"
    },
    {
     "@type": "ListItem",
     "position": 3,
     "name": "2 year warranty"
    },
    {
     "@type": "ListItem",
     "position": 4,
     "name": "Leather owners say lasts for years"
    }
   ]
  },
  "negativeNotes": {
   "@type": "ItemList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Laptop sleeve and organizers cost extra"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "Soft shape, does not stand like a briefcase"
    },
    {
     "@type": "ListItem",
     "position": 3,
     "name": "Expensive"
    }
   ]
  }
 }
}
</script>
```

## /reviews/calpak-luka-duffel-review/

```html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Product",
 "name": "Calpak Luka Duffel",
 "brand": {
  "@type": "Brand",
  "name": "Calpak"
 },
 "offers": {
  "@type": "Offer",
  "price": "138",
  "priceCurrency": "USD",
  "url": "https://buyingasst.com/reviews/calpak-luka-duffel-review/"
 },
 "review": {
  "@type": "Review",
  "author": {
   "@type": "Organization",
   "name": "Buying Assistant",
   "url": "https://buyingasst.com/"
  },
  "reviewBody": "A light, personal item size duffel with a separate shoe compartment, nine pockets and a trolley sleeve.",
  "positiveNotes": {
   "@type": "ItemList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Personal item size, 16 x 12 x 8 in"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "Separate shoe compartment"
    },
    {
     "@type": "ListItem",
     "position": 3,
     "name": "Trolley sleeve"
    },
    {
     "@type": "ListItem",
     "position": 4,
     "name": "Light at about 2 lb"
    }
   ]
  },
  "negativeNotes": {
   "@type": "ItemList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Final sale, no returns"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "No laptop sleeve"
    },
    {
     "@type": "ListItem",
     "position": 3,
     "name": "Some owners report early seam wear"
    }
   ]
  }
 }
}
</script>
```

## /reviews/dagne-dover-dakota-backpack-review/

```html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Product",
 "name": "Dagne Dover Dakota Backpack Large",
 "brand": {
  "@type": "Brand",
  "name": "Dagne Dover"
 },
 "offers": {
  "@type": "Offer",
  "price": "175",
  "priceCurrency": "USD",
  "url": "https://buyingasst.com/reviews/dagne-dover-dakota-backpack-review/"
 },
 "review": {
  "@type": "Review",
  "author": {
   "@type": "Organization",
   "name": "Buying Assistant",
   "url": "https://buyingasst.com/"
  },
  "reviewBody": "A soft neoprene work backpack that fits most laptops up to 16 inches in the Large size, with a pouch and shoe bag included.",
  "positiveNotes": {
   "@type": "ItemList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Fits most laptops up to 16 inches (Large)"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "Shoe bag and mesh pouch included"
    },
    {
     "@type": "ListItem",
     "position": 3,
     "name": "2 year limited warranty"
    }
   ]
  },
  "negativeNotes": {
   "@type": "ItemList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Sporty look, not formal"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "Small side bottle pockets"
    }
   ]
  }
 }
}
</script>
```

Prices are from the pages as crawled on 2026-12-23 (checked by the site on 2026-11-30). Update the price whenever the page's price changes.