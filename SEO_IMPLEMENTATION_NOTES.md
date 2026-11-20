# Implementation Notes — SEO round, 20 November 2026

All changes are in the working copy only. **Nothing has been pushed, merged or deployed.**

Base commit: `9aab877` ("Auto-maintain sitemap from HTML pages")
Change size: **34 files modified (+423 / −102), 2 new pages, 2 new documents.**

---

## What changed

### 1. Entity signals added to Organization schema — 34 files

Added two properties to the `Organization` node on every page:

```json
"sameAs": ["https://www.instagram.com/reachx.shop/"],
"areaServed": [
  {"@type": "City", "name": "Gurugram"},
  {"@type": "City", "name": "Noida"},
  {"@type": "City", "name": "Greater Noida"},
  {"@type": "City", "name": "Delhi"},
  {"@type": "AdministrativeArea", "name": "Delhi NCR"},
  {"@type": "Country", "name": "India"}
]
```

**Why `sameAs` matters:** the site had no link to its own Instagram account anywhere. Google had no way to connect the two entities.

**Method note.** The first attempt parsed each JSON-LD block, edited it and re-serialised. That worked, but reformatted every block and produced a **6,830-line diff for a two-property change** — some pages store their JSON-LD pretty-printed, others minified, and re-serialising normalised them all. That was reverted. The final implementation inserts the properties as text after the Organization's `@id` line, detecting each file's own style. Diff is now 423 insertions.

A large diff for a small change is a defect in its own right: it hides real edits from review.

### 2. Two city landing pages created

- `website-development-company-gurugram.html` — 757 words
- `website-development-company-noida.html` — 735 words

Both carry: distinct body copy, four locality-specific business segments, a real areas list, four city-specific FAQs, and full schema (`WebPage`, `Service` with `areaServed`, `BreadcrumbList`, `FAQPage`, plus the shared `Organization` and `WebSite`).

**These are deliberately not doorway pages.** The segment content differs between the two cities (Gurugram: clinics, gyms, interiors, events; Noida: gyms, clinics, coaching, retail), the areas differ, and the FAQs differ. Both cross-link to each other, and in-body self-links were removed after generation.

Head boilerplate (GA4 block, consent mode, icons, manifest) and the footer were copied verbatim from `web-development.html` so the new pages are byte-identical to the rest of the site in those regions.

### 3. Geographic targeting in metadata — 8 pages

Titles and descriptions updated on `index.html`, `web-development.html`, `seo.html`, `local-marketing.html`, `ecommerce-website-development.html`, `landing-page-development.html`, `website-redesign.html`, `lead-generation.html`.

Each replacement updates the `meta name="description"`, the `og:description` and the schema `description` together — between 2 and 5 occurrences per file — so the three never drift apart.

**The homepage title was deliberately left unchanged.** Locking it to Gurugram would work against the international audience the USD pricing targets. Geographic targeting belongs on dedicated location pages, which is the approach that does not cannibalise anything.

A length assertion (≤160 characters) was enforced on every replacement. It caught `lead-generation.html` at 163 characters, which was rewritten rather than shipped long.

### 4. Over-length descriptions fixed — 3 pages

Pre-existing, unrelated to this round: `ai-seo.html` (169 → 144), `technical-seo.html` (166 → 143), `blog/website-refresh-vs-redesign.html` (162 → 145). All 34 descriptions now fall between 80 and 160 characters.

### 5. `collaborate.html` repaired

Was missing Open Graph tags, Twitter card and robots meta. Added, matching the pattern used on `contact.html`. The page's thin content (85 words) is **not** fixed and still needs attention.

### 6. Sitewide internal links to the new pages

A "Locations" nav added before `</footer>` on 33 pages, linking to both city pages, with self-links excluded per page. `collaborate.html` was skipped — it has no `<footer>` element.

### 7. `sitemap.xml` rebuilt — 32 → 34 URLs

Regenerated locally using the exact logic from `.github/workflows/seo-sitemap-maintainer.yml`, so the file matches what the Action would produce. The Action will regenerate it on push anyway; doing it here keeps the repository self-consistent in the meantime.

### 8. `llms.txt` updated

New "Locations served" section naming the cities and both new pages.

---

## What was deliberately not done

| Not done | Why |
|---|---|
| `LocalBusiness` schema | Needs a real address and phone. Inventing either would be fabrication, and wrong NAP data actively harms local SEO. |
| `telephone` / `address` in schema | Same. Owner needs to supply them. |
| Fixing the +1 WhatsApp number | No Indian number was supplied. Flagged, not guessed. |
| Client case studies on `work.html` | Needs the owner's permission to name clients and describe their projects. |
| `aggregateRating` schema | Only valid with genuine, verifiable reviews. |
| Any push, merge or deploy | Explicitly out of scope without approval. |
| Performance fixes (unused JS, caching) | Touches build and runtime behaviour. Should be a separate, separately reviewable change. |

---

## Verification run

Every check below was executed against the working copy after the changes.

| Check | Command | Result |
|---|---|---|
| Repository's own SEO guardian | `python3 scripts/check-seo.py` | **PASS — 34 pages**: unique titles, headings, JSON-LD, sitemap, internal destinations, anchors |
| UI behaviour tests | `node scripts/check-ui.cjs` | **PASS** |
| Analytics event tests | `node scripts/check-analytics.cjs` | **PASS** — event names, contact/WhatsApp handlers, allowlists, no fabricated events |
| Static SEO health checks | logic from `seo-health-check.yml`, run locally | **PASS** — robots, sitemap, titles, descriptions, canonicals, one H1 per page, no `noindex`, every canonical present in sitemap |
| JSON-LD validity | recursive parse of all blocks | **34 blocks, 0 invalid** |
| Description lengths | measured across all pages | **80–160 characters, 34/34** |
| Duplicate titles / descriptions | counted | **none** |
| Schema coverage | `sameAs` + `areaServed` on Organization | **34/34 pages** |
| Self-link check | city pages | **0 in-page self-links** |

No build step exists in this repository (static HTML, no bundler), so there is no build or lint to run beyond the above.

---

## Reversibility

Every change is a text edit in tracked files plus four new files. `git checkout -- .` restores the original state; deleting the four new files completes the reversal. No dependencies were added, no configuration changed, no existing functionality touched — navigation, forms, analytics, consent controls and the GA4 block are untouched.
