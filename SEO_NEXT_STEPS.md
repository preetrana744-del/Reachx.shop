# Next Steps — reachx.shop

**Written:** 20 November 2026
Ordered by return on effort, not by how interesting the work is.

---

## Blocked on the owner

These cannot proceed without information or permission only Preet has.

| # | Action | Needed | Effort |
|---|---|---|---|
| 1 | Upload the 36 changed files to GitHub | Nothing — files delivered | 5 min |
| 2 | Supply an Indian WhatsApp / phone number | The number | 1 min |
| 3 | Decide INR pricing for the Indian market | A decision | 30 min |
| 4 | Permission to publish client case studies | Client consent | — |
| 5 | Supply a business address, or confirm service-area only | A decision | 5 min |

### On the push

GitHub is connected and the repository is attached, but **pushes from this session are refused**: the Claude GitHub App is not installed for `preetrana744-del`. Either install it at `github.com/apps/claude/installations/select_target`, or upload the files by hand — which is the existing workflow anyway.

### On the +1 WhatsApp number

`index.html` and `contact.html` both link to `wa.me/18268886971`, a US/Canada number, on a site selling to Indian businesses. A Gurugram clinic owner who notices this will assume the business is not local. This is a conversion leak, not a cosmetic issue.

### On pricing

The site advertises **$799 / $1,199 / $1,799 per month**, USD only. At roughly ₹67,000 per month, the entry plan is far outside what a Gurugram clinic or a Noida gym will pay. The two new city pages carry a `[YOUR INR PRICE]` placeholder precisely because inventing a number would be worse than leaving it blank.

Two markets need two price lists. This blocks the local strategy more than any technical item in this document.

---

## Free, fast, and worth more than everything else

### 1. Link Search Console to GA4 — 1 minute

Google Analytics is already showing the prompt: *"Link your Search Console property `sc-domain:reachx.shop`"*. The property is verified; it is simply not linked.

Until this is done, nobody knows which queries bring impressions, which pages rank, or which titles are failing to earn clicks. **Every other SEO decision is guesswork until this exists.**

### 2. Mark key events in GA4 — 5 minutes

GA4 recorded 649 events and **zero key events** over 30 days. The site already fires `contact_click` and related events — `scripts/check-analytics.cjs` tests them. They are simply not marked as conversions.

Admin → Events → toggle "Mark as key event" on the contact and enquiry events. Without this, there is no way to tell a lead from a bot.

### 3. Submit the sitemap and request indexing — 10 minutes

After the files are uploaded: resubmit `sitemap.xml` in Search Console and request indexing for both new city URLs. The repository's `indexnow.yml` workflow will notify Bing automatically.

### 4. Filter data-centre traffic — 15 minutes

Of 63 users in 30 days, **31 were from Boardman, Oregon and 3 from Ashburn, Virginia** — both AWS data centres. Roughly half the reported traffic is automated. The "+687% growth" figure on the GA home screen is mostly bots.

Add internal/developer traffic filters so the numbers reflect people.

---

## Content work, in order of value

### 5. Replace `work.html` with real case studies

Currently `work.html` is a walkthrough of ReachX's own website. A prospect deciding on a ₹50,000 project does not want a tour of the agency's site — they want evidence of work done for someone else.

Three live client sites exist (`-Birlarootx.com`, `leasecar.online`, `anyguessbot.co`) and none appear anywhere on the site. This is the largest trust gap, and it needs no new skills — only permission and an afternoon.

For each: what the business needed, what was built, what changed. No invented metrics.

### 6. Rewrite the homepage H1 and eyebrow

Current H1: *"ReachX.shop — Web Development & Digital Marketing Agency for Modern Businesses"* — describes what ReachX is, not what the customer gets, and would fit ten thousand other agencies.

Current eyebrow: *"COST-EFFICIENT DIGITAL GROWTH"* — "cost-efficient" reads as "cheap" and works directly against the premium positioning the brand is built on.

### 7. Rewrite the plan descriptions

*"Emergent ultra advanced 3D websites and web designing"* — "emergent" is the wrong word, "ultra advanced" is empty, and "web designing" reads as non-native English to the international buyers the USD pricing targets. A $1,799/month plan cannot be described this way.

### 8. Fix `collaborate.html`

85 words, zero H2s. Either give it real content or set it to `noindex`. A thin page in the index drags on the whole site.

### 9. Reduce filler language sitewide

Counted across the site: **"clear" 188 times, "useful" 185, "practical" 106, "discuss" 131.** Against **2** mentions of a case study and **2** of "increase". The site repeatedly says it is clear and useful instead of demonstrating either.

### 10. Add a pricing article

"How much does a website cost in India" is a high-intent informational query, and ReachX publishes no INR pricing at all. Blocked on item 3.

---

## Technical, lower urgency

Performance is already good: **mobile 86, desktop 84, with 100 for Accessibility, Best Practices and SEO, and CLS of 0 on both.** The items below are real but are not what is costing traffic.

| Item | Reported saving |
|---|---|
| Reduce unused JavaScript | 244 KiB |
| Minify JavaScript | 51 KiB |
| Use efficient cache lifetimes | 27 KiB |
| Eliminate render-blocking requests | 150 ms |
| Avoid long main-thread tasks | 5 tasks |

Protect the CLS of 0 through any of this. A zero layout-shift score is harder to earn than a few points of Performance, and far more visible to a real visitor.

Also worth doing: per-page PageSpeed runs on the two new city pages and the main service pages — only the homepage has been measured.

---

## More location pages — only when earned

`SEO_KEYWORD_MAP.md` lists candidates (Greater Noida, Delhi, segment + city combinations). Build each one **only** when it has genuinely distinct content: its own areas, its own business segments, its own FAQs, ideally its own case study.

A location page that is the Gurugram page with the city name swapped is a doorway page. Google treats those as spam, and shipping a few of them would undo the value of the two that exist.

---

## Honest expectation

Local search results take roughly **4 to 12 weeks** to appear after indexing. Nothing in this document produces an enquiry next week.

Meanwhile the site receives about 15 genuine human visitors a month. Near-term revenue will come from outbound calling, not from search. Treat the SEO work as the thing being built in the background while the phone does the work this quarter.
