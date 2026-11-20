# SEO Audit — reachx.shop

**Audited:** 20 November 2026
**Method:** full clone of `preetrana744-del/reachx.shop` at commit `9aab877`, parsed with BeautifulSoup; live site checked at https://reachx.shop/; PageSpeed Insights run against the live URL.
**Scope:** 32 pages at audit time (34 after this round of work).

Everything below was measured, not assumed. Where a thing was not measured, it says so.

---

## 1. Headline result

The technical foundation is strong. The commercial targeting was the gap.

| Area | State at audit | Verdict |
|---|---|---|
| Crawlability and indexing | robots.txt, XML sitemap, canonicals on every page | Healthy |
| Metadata | 32/32 unique titles and descriptions | Healthy |
| Structured data | 32/32 pages, 13 schema types | Strong |
| Headings | Exactly one H1 per page | Healthy |
| Image alt text | No missing alt attributes | Healthy |
| Social metadata | 31/32 pages (one gap, now fixed) | Healthy |
| **Geographic targeting** | **Zero mentions of any city** | **Primary gap** |
| **Entity signals** | **No `sameAs`, no social profile links** | **Gap** |
| Performance | Mobile 86 / Desktop 84 | Good, improvable |

---

## 2. Correction to an earlier finding

An initial pass of the audit script reported "24 of 32 pages have no structured data". **That was a bug in the audit script, not a fact about the site.** The script read only top-level `@type` values and did not walk the `@graph` array the site actually uses.

Re-run with a recursive parser, the real figure is **32/32 pages carry structured data**. The incorrect finding was never acted on.

Recorded here because an audit that hides its own mistakes is not worth reading.

---

## 3. Structured data coverage (verified)

| Type | Pages |
|---|---|
| Organization | 32 |
| WebSite | 32 |
| BreadcrumbList | 27 |
| ListItem | 27 |
| WebPage | 19 |
| BlogPosting | 13 |
| FAQPage | 12 |
| Question | 12 |
| Service | 12 |
| ContactPage | 2 |
| AboutPage, CollectionPage, ItemList | 1 each |

All 32 JSON-LD blocks parse as valid JSON. No `LocalBusiness`, no `aggregateRating`, no `telephone`, no `address` — see §6.

---

## 4. The primary gap: no geographic targeting

Counted across all HTML at audit time:

```
Gurugram : 0 mentions
Gurgaon  : 0 mentions
Noida    : 0 mentions
Delhi    : 0 mentions
India    : 0 mentions
NCR      : 5 mentions (4 files)

Titles or descriptions containing a city: 0 of 32
areaServed in schema : 4 occurrences
sameAs in schema     : 0
```

ReachX sells to Delhi NCR businesses and offers in-person meetings. The site competed only for ungeographic terms such as "small business website development", against the entire English-speaking web.

**Consequence:** the site was invisible for the queries ReachX can realistically win — "website development company in Gurugram" and its variants.

---

## 5. Content and metadata findings

- **Unique titles:** 32/32, lengths 31–69 characters. No duplicates.
- **Unique descriptions:** 32/32. Three exceeded 160 characters at audit time (`ai-seo.html` 169, `technical-seo.html` 166, `blog/website-refresh-vs-redesign.html` 162) and were truncated in results. Fixed this round.
- **`collaborate.html`:** 85 words, no Open Graph tags, no Twitter card, no robots meta, zero H2s. The weakest page on the site. OG and robots meta added this round; the thin content remains.
- **Internal links:** 2 to 40 per page. Reasonable spread.
- **No keyword cannibalisation found.** Service pages target distinct terms; blog posts do not compete with service pages.
- **Images:** most pages carry zero images; blog posts carry one. No alt text is missing, because there is almost nothing to miss. This is an opportunity, not a defect.

---

## 6. Trust and entity signals (gap)

- Organization schema had **no `sameAs`** despite an active Instagram account (@reachx.shop). Google had no link between the site and the social profile.
- No `telephone`, `address` or `LocalBusiness` schema. These need real data and were **not fabricated**.
- Contact email is `reachx.shop@gmail.com` — a free mailbox on a site selling professional web services.
- The WhatsApp link on `index.html` and `contact.html` is `wa.me/18268886971`, a **+1 (US/Canada) number**, on a site targeting Indian businesses. Flagged for the owner; not changed.

---

## 7. Measured performance (PageSpeed Insights)

Run 20 November 2026, 21:14 IST against `https://reachx.shop/`. Lighthouse 13.6.0, emulated Moto G Power, Slow 4G throttling.

| | Mobile | Desktop |
|---|---|---|
| Performance | **86** | **84** |
| Accessibility | **100** | **100** |
| Best Practices | **100** | **100** |
| SEO | **100** | **100** |

| Metric | Mobile | Desktop |
|---|---|---|
| First Contentful Paint | 2.9 s | 0.9 s |
| Largest Contentful Paint | 2.9 s | 0.9 s |
| Total Blocking Time | 120 ms | 180 ms |
| Cumulative Layout Shift | **0** | **0** |
| Speed Index | 4.9 s | 5.6 s |

**Field data: none.** PageSpeed reports "No Data" for real-user metrics — the site has too little traffic for a Chrome UX Report sample. This matches Google Analytics, which shows roughly 15 genuine human visitors over 30 days.

CLS of 0 on both form factors is an excellent result and should be protected in any redesign.

### Diagnostics reported

| Issue | Estimated saving |
|---|---|
| Reduce unused JavaScript | 244 KiB |
| Minify JavaScript | 51 KiB |
| Use efficient cache lifetimes | 27 KiB |
| Render-blocking requests | 150 ms |
| Avoid long main-thread tasks | 5 long tasks |
| Forced reflow | — |
| Optimize DOM size, Duplicated JavaScript, Font display | — |

A Performance score of 86/84 with perfect Accessibility, Best Practices and SEO is a good position. The remaining performance work is worth doing but is **not** what is costing ReachX traffic.

---

## 8. Analytics and Search Console (verified state)

Checked in the live Google Analytics property on 20 November 2026.

- GA4 is installed (`G-5PS7FT8WVV`) with consent mode configured correctly.
- **Key events: 0.** 649 events recorded, none marked as a conversion. Enquiries are therefore invisible.
- Last 30 days: 63 active users. **Boardman (31) and Ashburn (3)** are AWS data-centre locations — roughly half of all recorded traffic is automated, not human.
- Channels over 28 days: Direct 53, Organic Search 14, Organic Social 1.
- Page views over 7 days: homepage 19; every other page 0.
- **Search Console is verified but not linked to GA4.** Google Analytics surfaces a one-click prompt to link `sc-domain:reachx.shop`. Until linked, no query data is available.

**Search Console keyword and indexing performance remains unverified** — it cannot be read without that link or direct access.

---

## 9. Priorities

1. **Link Search Console to GA4.** One click, free, unlocks query data. Nothing else should be decided without it.
2. **Mark key events in GA4.** The site already fires `contact_click` and related events; none are conversions.
3. **Geographic targeting** — addressed this round; see `SEO_IMPLEMENTATION_NOTES.md`.
4. **Replace `work.html` with real client case studies.** Three live client sites exist and none appear on the site.
5. **Filter data-centre traffic** so the numbers mean something.
6. Performance work (unused JS, caching) — worthwhile, lowest urgency.

---

## 10. Not measured

Stated plainly so nothing here is mistaken for a result:

- Search Console impressions, clicks, queries, indexing status — no access.
- Real-user Core Web Vitals — no field data exists yet.
- Rankings for any keyword — not checked.
- Backlink profile — not checked.
- Per-page PageSpeed scores — only the homepage was run.
