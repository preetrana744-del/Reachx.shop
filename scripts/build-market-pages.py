"""Builds the international market landing pages (US, UK, Germany EN/DE, Berlin EN/DE).
Re-run after editing the PAGES content: python3 scripts/build-market-pages.py
Uses the same head, header, CSS and footer pattern as the existing location pages."""
import json, html
from pathlib import Path

R = Path(__file__).resolve().parents[1]
BASE = "https://reachx.shop/"

GA = """<!-- ReachX GA4: site-wide measurement, no visual changes -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent','default',{
    'ad_storage':'denied', 'ad_user_data':'denied',
    'ad_personalization':'denied', 'analytics_storage':'granted'
  });
  // EEA, UK, Switzerland: analytics cookies restricted pending consent management.
  gtag('consent','default',{
    'analytics_storage':'denied',
    'region':['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']
  });
  gtag('js',new Date());
  gtag('config','G-5PS7FT8WVV',{
    'allow_google_signals':false,
    'allow_ad_personalization_signals':false
  });
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-5PS7FT8WVV"></script>
<script defer src="/reachx-analytics.js?v=20261021"></script>
"""

ADDRESS = {"@type": "PostalAddress", "streetAddress": "Stralauer Allee 20", "postalCode": "10245", "addressLocality": "Berlin", "addressCountry": "DE"}

AREA = [{"@type": "Country", "name": n} for n in
        ["United States", "United Kingdom", "Germany", "Netherlands", "Sweden", "Denmark", "Norway", "India"]]

MARKETS_NAV = ('<p class="footer-label">Markets</p><nav class="service-links" aria-label="ReachX markets">'
               '<a href="/web-design-agency-usa.html">Web design for US businesses</a>'
               '<a href="/web-design-agency-uk.html">Web design for UK businesses</a>'
               '<a href="/web-design-agency-germany.html">Web design for German businesses</a>'
               '<a href="/webdesign-agentur-deutschland.html">Webdesign für Unternehmen in Deutschland</a>'
               '<a href="/social-media-marketing-berlin.html">Instagram &amp; social media in Berlin</a></nav>')

FOOTER = {
 "en": ('<footer><a class="brand" href="/">REACH X</a><p class="footer-label">Explore more services</p>'
        '<nav class="service-links" aria-label="More ReachX services"><a href="/web-development.html">Website Development</a>'
        '<a href="/seo.html">SEO &amp; Google Visibility</a><a href="/social-media-marketing.html">Social Media Marketing</a>'
        '<a href="/landing-page-development.html">Landing Pages</a><a href="/ecommerce-website-development.html">E-commerce Websites</a>'
        '<a href="/ai-seo.html">AI SEO &amp; Generative Search</a></nav>'
        '<div class="footnote"><span>© 2026 ReachX · Remote agency · serving US &amp; Europe · Berlin: Stralauer Allee 20, 10245 Berlin</span>'
        '<a href="mailto:reachx.shop@gmail.com">reachx.shop@gmail.com</a></div>'
        '<nav class="utility-nav" aria-label="Business information"><a href="/about.html">About ReachX</a>'
        '<a href="/work.html">Our website in practice</a><a href="/contact.html">Contact &amp; project brief</a></nav>'
        '<nav class="utility-nav" aria-label="ReachX policies"><a href="/privacy.html">Privacy Policy</a>'
        '<a href="/terms.html">Terms of Service</a><a href="/refund-policy.html">Refund Policy</a>'
        '<a href="https://www.instagram.com/reachx.shop/" rel="noopener" target="_blank">Instagram</a></nav>'
        + MARKETS_NAV + '</footer>'),
 "de": ('<footer><a class="brand" href="/">REACH X</a><p class="footer-label">Weitere Leistungen</p>'
        '<nav class="service-links" aria-label="Weitere Leistungen von ReachX"><a href="/web-development.html">Website-Entwicklung (Englisch)</a>'
        '<a href="/seo.html">SEO &amp; Google-Sichtbarkeit (Englisch)</a><a href="/social-media-marketing-berlin-de.html">Social Media &amp; Instagram-Reels in Berlin</a></nav>'
        '<div class="footnote"><span>© 2026 ReachX · Remote-Agentur · für Kunden in Deutschland, Europa und den USA · Berlin: Stralauer Allee 20, 10245 Berlin</span>'
        '<a href="mailto:reachx.shop@gmail.com">reachx.shop@gmail.com</a></div>'
        '<nav class="utility-nav" aria-label="Rechtliches"><a href="/privacy.html">Datenschutzerklärung (Englisch)</a>'
        '<a href="/terms.html">AGB (Englisch)</a><a href="/refund-policy.html">Widerruf und Rückerstattung (Englisch)</a>'
        '<a href="https://www.instagram.com/reachx.shop/" rel="noopener" target="_blank">Instagram</a></nav>'
        + MARKETS_NAV.replace('>Markets<', '>Märkte<') + '</footer>'),
}

HEADER = {
 "en": '<header class="top"><a class="brand" href="/" aria-label="Reach X home">REACH X</a><a class="small-link" href="/#phase1">Services &amp; plans</a><a class="button" href="/collaborate.html">Start a conversation <span aria-hidden="true">↗</span></a></header>',
 "de": '<header class="top"><a class="brand" href="/" aria-label="Reach X Startseite">REACH X</a><a class="small-link" href="/#phase1">Leistungen &amp; Preise</a><a class="button" href="/collaborate.html">Projekt anfragen <span aria-hidden="true">↗</span></a></header>',
}


def esc(s):
    return html.escape(s, quote=True)


def page(p):
    lang = p["lang"]
    url = BASE + p["slug"]
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE + s}">' for l, s in p["alts"])
    faq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": BASE + "#organization", "name": "ReachX.shop", "alternateName": ["ReachX", "Reach X"],
         "url": BASE, "email": "reachx.shop@gmail.com", "sameAs": ["https://www.instagram.com/reachx.shop/"], "areaServed": AREA, "address": ADDRESS},
        {"@type": "WebSite", "@id": BASE + "#website", "name": "ReachX.shop", "alternateName": ["ReachX", "Reach X"],
         "url": BASE, "publisher": {"@id": BASE + "#organization"}},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["desc"],
         "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": url + "#service"}, "inLanguage": lang},
        {"@type": "Service", "@id": url + "#service", "name": p["service"], "url": url, "serviceType": p["stype"],
         "description": p["desc"], "provider": {"@id": BASE + "#organization"}, "areaServed": p["area"]},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Reach X", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faq},
    ]}
    cards = "".join(f'<article class="card"><h3>{h}</h3><p>{t}</p></article>' for h, t in p["cards"])
    steps = "".join(f"<li><strong>{h}</strong> {t}</li>" for h, t in p["steps"])
    faqh = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"])
    copy = "".join(f'<section class="copy"><h2>{h}</h2>{b}</section>' for h, b in p["copy"])
    L = p["labels"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
{GA}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="description" content="{esc(p["desc"])}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">
<meta name="theme-color" content="#01010a">
<link rel="canonical" href="{url}">
{alts}
<link rel="icon" type="image/svg+xml" href="/favicon.svg?v=20261017" sizes="any">
<link rel="apple-touch-icon" sizes="512x512" href="/favicon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/reachx-seo.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ReachX.shop">
<meta property="og:locale" content="{p["locale"]}">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://reachx.shop/assets/guides/reachx-project.png">
<meta property="og:image:alt" content="{esc(L["imgalt"])}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="stylesheet" href="/reachx-updates.css?v=20261024"><link rel="stylesheet" href="/reachx-ui.css?v=20261026"><script defer src="/reachx-ui.js?v=20261026"></script></head>
<body>
<a class="skip" href="#main">{L["skip"]}</a>
{HEADER[lang]}
<main id="main">
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">ReachX</a><span aria-hidden="true"> / </span><span aria-current="page">{p["crumb"]}</span></nav>
<div class="hero"><p class="eyebrow">{p["eyebrow"]}</p><h1>{p["h1"]}</h1><p class="intro">{p["intro"]}</p><a class="button primary" href="/collaborate.html">{L["cta"]} <span aria-hidden="true">↗</span></a></div>
<div class="body-grid">{copy}</div>
<section class="deliverables" aria-labelledby="segments"><p class="eyebrow">{L["cardsEyebrow"]}</p><h2 id="segments">{L["cardsH2"]}</h2><div class="card-grid">{cards}</div></section>
<div class="body-grid"><section class="copy"><h2>{L["stepsH2"]}</h2><ol>{steps}</ol></section><section class="copy"><h2>{L["priceH2"]}</h2>{p["price"]}</section></div>
<section class="questions" aria-labelledby="faq"><h2 id="faq">{L["faqH2"]}</h2>{faqh}</section>
<section class="deliverables"><h2>{L["endH2"]}</h2><p>{L["endP"]}</p><a class="button primary" href="/collaborate.html">{L["cta"]} <span aria-hidden="true">↗</span></a> <a class="button" href="/#phase1">{L["plans"]}</a></section>
</main>
{FOOTER[lang]}
</body>
</html>
"""


EN_LABELS = dict(skip="Skip to content", cta="Send us your project brief", cardsEyebrow="WHAT WE BUILD",
                 cardsH2="Services for businesses in this market", stepsH2="How a remote project works",
                 priceH2="Plans and pricing", faqH2="Frequently asked questions", plans="See plans and pricing",
                 endH2="Talk about your project",
                 endP="Tell us what your business does, who your customers are and what needs to improve. You get a written scope before any work starts. Search rankings, AI citations and enquiry volumes are not guaranteed.",
                 imgalt="The ReachX website project overview")
DE_LABELS = dict(skip="Zum Inhalt springen", cta="Projektanfrage senden", cardsEyebrow="UNSERE LEISTUNGEN",
                 cardsH2="Leistungen für Unternehmen in Deutschland", stepsH2="So läuft ein Remote-Projekt ab",
                 priceH2="Pakete und Preise", faqH2="Häufige Fragen", plans="Pakete und Preise ansehen",
                 endH2="Sprechen wir über Ihr Projekt",
                 endP="Beschreiben Sie kurz Ihr Unternehmen, Ihre Zielgruppe und was sich verbessern soll. Vor Projektbeginn erhalten Sie einen schriftlichen Leistungsumfang. Suchmaschinen-Rankings, Erwähnungen in KI-Antworten und Anfragezahlen können wir nicht garantieren.",
                 imgalt="Projektübersicht einer ReachX-Website")

PRICE_EN = ("<p>Plans start at <strong>$799 per month on the 3-month option</strong> ($999 for a single month). "
            "All plans are billed in US dollars. Advertising spend, hosting, domains and paid tools are confirmed separately in your written scope, "
            "so you know which costs are one-off and which renew.</p><p>Compare the Basic, Pro and Advanced plans on the <a href=\"/#phase1\">plans section</a>.</p>")
PRICE_DE = ("<p>Unsere Pakete beginnen bei <strong>799 USD pro Monat bei drei Monaten Laufzeit</strong> (999 USD für einen einzelnen Monat). "
            "Alle Pakete werden in US-Dollar abgerechnet. Werbebudget, Hosting, Domains und kostenpflichtige Tools werden im schriftlichen Angebot separat aufgeführt, "
            "damit Sie wissen, welche Kosten einmalig sind und welche regelmäßig anfallen.</p><p>Die Pakete Basic, Pro und Advanced finden Sie im <a href=\"/#phase1\">Preisbereich der Startseite</a> (auf Englisch).</p>")

STEPS_EN = [("Brief.", "You send a short description of the business, the audience and the goal."),
            ("Written scope.", "We reply with pages, features, timeline and price before any work starts."),
            ("Design and build.", "You review progress online and give feedback at agreed checkpoints."),
            ("Launch and handover.", "We publish the site, set up the basics of search visibility and hand over access.")]
STEPS_DE = [("Briefing:", "Sie beschreiben kurz Ihr Unternehmen, Ihre Zielgruppe und Ihr Ziel."),
            ("Schriftliches Angebot:", "Sie erhalten Seiten, Funktionen, Zeitplan und Preis, bevor die Arbeit beginnt."),
            ("Design und Umsetzung:", "Sie verfolgen den Fortschritt online und geben an vereinbarten Punkten Feedback."),
            ("Livegang und Übergabe:", "Wir veröffentlichen die Website, richten die Grundlagen für die Sichtbarkeit in Suchmaschinen ein und übergeben alle Zugänge.")]

PAGES = [
 dict(slug="web-design-agency-usa.html", lang="en", locale="en_US", crumb="USA",
      alts=[("en", "web-design-agency-usa.html"), ("x-default", "web-design-agency-usa.html")],
      title="Web Design Agency for US Small Businesses | ReachX.shop",
      desc="Website design, development and SEO for small businesses across the United States. Remote agency, written scope and clear USD plans.",
      service="Website design and development for US businesses", stype="Website design and development",
      area={"@type": "Country", "name": "United States"},
      eyebrow="REACH X · UNITED STATES", h1="Web design and SEO for US small businesses",
      intro="ReachX is a remote web agency that builds fast, search-ready websites for small and growing businesses across the United States. You get one team for design, development and SEO, a written scope before anything starts, and plans priced in US dollars.",
      copy=[("Why work with a remote agency", "<p>Most of a website project happens online anyway: briefs, design reviews, content and launch. Working remotely lets us keep plans predictable and focus the budget on the work itself. We schedule calls inside your business hours and keep every decision in writing.</p>"),
            ("Built to be found", "<p>Every site is built with clean structure, fast pages and the search basics in place: titles, descriptions, structured data and a sitemap. If you need more, the same team handles <a href=\"/seo.html\">SEO</a> and <a href=\"/ai-seo.html\">AI search optimization</a>.</p>")],
      cards=[("Service businesses", "Contractors, clinics, studios and agencies that need clear service pages and an enquiry form that actually reaches them."),
             ("Landing pages", "Single-goal <a href=\"/landing-page-development.html\">landing pages</a> for a campaign, launch or ad, built to convert and to measure."),
             ("E-commerce stores", "<a href=\"/ecommerce-website-development.html\">Online stores</a> with product pages people can trust and checkout that works on every phone."),
             ("Redesigns", "A <a href=\"/website-redesign.html\">redesign</a> of a site that looks dated, loads slowly or does not bring enquiries.")],
      steps=STEPS_EN, price=PRICE_EN, labels=EN_LABELS,
      faq=[("Do you work with businesses anywhere in the US?", "Yes. ReachX works remotely with businesses across the United States and schedules calls that overlap with your business hours."),
           ("How are payments handled?", "Plans are priced and billed in US dollars through the payment links we provide, including Wise. Third-party costs such as domains and hosting are listed separately."),
           ("Will my website rank on Google?", "We build every site with the search basics in place, and SEO plans add ongoing work. No honest agency can guarantee rankings, and we do not."),
           ("What do you need from us to start?", "A short description of the business, the services to feature, contact details and any brand material or photographs you already have.")]),

 dict(slug="web-design-agency-uk.html", lang="en", locale="en_GB", crumb="United Kingdom",
      alts=[("en", "web-design-agency-uk.html"), ("x-default", "web-design-agency-uk.html")],
      title="Web Design Agency for UK Small Businesses | ReachX.shop",
      desc="Website design, development and SEO for small businesses across the UK. Remote agency, written scope, clear plans and calls in UK hours.",
      service="Website design and development for UK businesses", stype="Website design and development",
      area={"@type": "Country", "name": "United Kingdom"},
      eyebrow="REACH X · UNITED KINGDOM", h1="Web design and SEO for UK small businesses",
      intro="ReachX is a remote web agency that designs and builds websites for small businesses across England, Scotland, Wales and Northern Ireland. One team handles design, development and search visibility, and you receive a written scope before work begins.",
      copy=[("Calls in UK working hours", "<p>Our working day overlaps with UK mornings and afternoons, so reviews and calls fit inside your normal hours. Every decision is confirmed in writing, which keeps the project easy to follow even when you are busy.</p>"),
            ("Privacy-aware by default", "<p>UK visitors expect clear privacy information. We build sites with a privacy notice, sensible analytics settings and contact forms that only collect what you need. Specific legal wording should be confirmed by your own adviser.</p>")],
      cards=[("Local service businesses", "Trades, salons, clinics and studios that need service pages, opening hours and a simple enquiry route."),
             ("Professional services", "Consultants, accountants and agencies that need a credible site which explains what they do and who they help."),
             ("E-commerce", "<a href=\"/ecommerce-website-development.html\">Online shops</a> with clear product information and a checkout that works on mobile."),
             ("SEO and content", "<a href=\"/seo.html\">SEO</a> and <a href=\"/technical-seo.html\">technical SEO</a> for a site you already have.")],
      steps=STEPS_EN, price=PRICE_EN, labels=EN_LABELS,
      faq=[("Do you work with businesses across the UK?", "Yes. ReachX works remotely with businesses anywhere in the United Kingdom and schedules calls during UK working hours."),
           ("Can you invoice in pounds?", "Our plans are priced in US dollars. Payment is made through the links we provide, including Wise, which can convert from pounds."),
           ("Do you handle cookie and privacy requirements?", "We build with a privacy notice and privacy-friendly analytics settings, and we can add a consent banner. Legal wording specific to your business should be checked by your adviser."),
           ("Can you improve our existing website instead of rebuilding?", "Yes. Many projects start with a <a href=\"/website-seo-audit.html\">website and SEO review</a> and then a targeted <a href=\"/website-redesign.html\">redesign</a> rather than a full rebuild.")]),

 dict(slug="web-design-agency-germany.html", lang="en", locale="en_GB", crumb="Germany",
      alts=[("en", "web-design-agency-germany.html"), ("de", "webdesign-agentur-deutschland.html"), ("x-default", "web-design-agency-germany.html")],
      title="Web Design Agency for Businesses in Germany | ReachX.shop",
      desc="English-language website design, development and SEO for businesses in Germany, including Berlin. Remote agency, written scope and clear plans.",
      service="Website design and development for businesses in Germany", stype="Website design and development",
      area={"@type": "Country", "name": "Germany"},
      eyebrow="REACH X · GERMANY", h1="Web design and SEO for businesses in Germany",
      intro="ReachX is a remote web agency working with businesses in Germany, from Berlin start-ups to local service companies. We build fast, search-ready websites in English, German or both, and agree every deliverable in writing before work starts. <a href=\"/webdesign-agentur-deutschland.html\">Diese Seite auf Deutsch lesen</a>.",
      copy=[("English, German or both", "<p>Many companies in Germany serve international customers as well as local ones. We can build a site in English, in German, or in both languages with correct language tags, so search engines show the right version to the right visitor.</p>"),
            ("Privacy and legal pages", "<p>German visitors expect a clear privacy notice and, for most businesses, a legal notice (Impressum). We build these pages into the structure and set analytics to respect consent. The legal text itself must come from you or your adviser.</p>")],
      cards=[("Berlin start-ups and studios", "Launch sites and <a href=\"/landing-page-development.html\">landing pages</a> for new products, studios and creative businesses."),
             ("Local service businesses", "Cafés, salons, fitness studios and practices that need opening hours, services and a simple booking route."),
             ("Instagram and social media", "Reels editing, content planning and Instagram marketing for Berlin businesses. See <a href=\"/social-media-marketing-berlin.html\">social media marketing in Berlin</a>."),
             ("E-commerce", "<a href=\"/ecommerce-website-development.html\">Online shops</a> with clear product information for customers in Germany and across the EU.")],
      steps=STEPS_EN, price=PRICE_EN, labels=EN_LABELS,
      faq=[("Can you build our website in German?", "Yes. We can build in German, English or both, with correct hreflang tags. German copy is written carefully, and we recommend a final review by a native speaker from your team before launch."),
           ("Do you take care of the Impressum and privacy notice?", "We create the pages and the layout. The legal content has to be supplied or approved by you or your legal adviser, because it depends on your company details."),
           ("Do you work in German business hours?", "Yes. Our working day overlaps with German business hours, and calls are scheduled at times that suit you."),
           ("How are payments handled?", "Plans are priced in US dollars and paid through the links we provide, including Wise, which can convert from euros.")]),

 dict(slug="webdesign-agentur-deutschland.html", lang="de", locale="de_DE", crumb="Deutschland",
      alts=[("de", "webdesign-agentur-deutschland.html"), ("en", "web-design-agency-germany.html"), ("x-default", "web-design-agency-germany.html")],
      title="Webdesign-Agentur für Unternehmen in Deutschland | ReachX.shop",
      desc="Webdesign, Website-Entwicklung und SEO für kleine Unternehmen in Deutschland und Berlin. Remote-Agentur mit schriftlichem Angebot und klaren Paketen.",
      service="Webdesign und Website-Entwicklung für Unternehmen in Deutschland", stype="Webdesign und Website-Entwicklung",
      area={"@type": "Country", "name": "Deutschland"},
      eyebrow="REACH X · DEUTSCHLAND", h1="Webdesign und SEO für Unternehmen in Deutschland",
      intro="ReachX ist eine Remote-Webagentur für kleine und wachsende Unternehmen in Deutschland, vom Berliner Start-up bis zum lokalen Dienstleister. Wir entwickeln schnelle, suchmaschinenfreundliche Websites auf Deutsch, Englisch oder in beiden Sprachen und halten jede Leistung vor Projektbeginn schriftlich fest. <a href=\"/web-design-agency-germany.html\">Read this page in English</a>.",
      copy=[("Warum eine eigene Website?", "<p>Ein Eintrag bei Google oder auf einem Branchenportal zeigt Bewertungen und Öffnungszeiten. Er erklärt aber nicht, was Sie anbieten, wie Sie arbeiten und warum Kunden sich für Sie entscheiden sollten. Eine eigene Website leistet genau das und wird bei Suchanfragen zu Ihren Leistungen gefunden.</p>"),
            ("Datenschutz und Impressum", "<p>Besucher in Deutschland erwarten eine klare Datenschutzerklärung und in den meisten Fällen ein Impressum. Wir planen diese Seiten von Anfang an ein und stellen die Webanalyse so ein, dass sie die Einwilligung der Besucher berücksichtigt. Die rechtlichen Texte selbst müssen von Ihnen oder Ihrer Rechtsberatung stammen.</p>")],
      cards=[("Lokale Dienstleister", "Cafés, Friseursalons, Fitnessstudios und Praxen, die Leistungen, Öffnungszeiten und eine einfache Terminanfrage brauchen."),
             ("Start-ups und Studios", "Websites und Landingpages für neue Produkte, Studios und kreative Unternehmen."),
             ("Instagram und Social Media", "Reels-Schnitt, Content-Planung und Instagram-Marketing für Berliner Unternehmen. Mehr dazu unter <a href=\"/social-media-marketing-berlin-de.html\">Social Media in Berlin</a>."),
             ("Onlineshops", "Onlineshops mit klaren Produktinformationen und einem Bezahlvorgang, der auch auf dem Smartphone funktioniert.")],
      steps=STEPS_DE, price=PRICE_DE, labels=DE_LABELS,
      faq=[("Erstellen Sie die Website auf Deutsch?", "Ja. Wir erstellen Websites auf Deutsch, Englisch oder in beiden Sprachen mit korrekten Sprach-Tags. Wir schreiben die deutschen Texte sorgfältig und empfehlen vor dem Livegang eine letzte Durchsicht durch eine Person aus Ihrem Team mit Deutsch als Muttersprache."),
           ("Kümmern Sie sich um Impressum und Datenschutzerklärung?", "Wir legen die Seiten an und gestalten sie. Die rechtlichen Inhalte müssen von Ihnen oder Ihrer Rechtsberatung geliefert oder freigegeben werden, da sie von Ihren Unternehmensdaten abhängen."),
           ("Arbeiten Sie zu deutschen Geschäftszeiten?", "Ja. Unser Arbeitstag überschneidet sich mit den deutschen Geschäftszeiten, und Termine stimmen wir mit Ihnen ab."),
           ("Wie wird bezahlt?", "Unsere Pakete werden in US-Dollar abgerechnet und über die von uns bereitgestellten Zahlungslinks bezahlt, zum Beispiel über Wise. Über Wise ist in der Regel auch eine Zahlung in Euro möglich."),
           ("Können Sie Rankings bei Google garantieren?", "Nein. Wir bauen jede Website mit den wichtigsten Grundlagen für Suchmaschinen, aber seriöse Agenturen können keine bestimmten Platzierungen garantieren.")]),

 dict(slug="social-media-marketing-berlin.html", lang="en", locale="en_GB", crumb="Social media in Berlin",
      alts=[("en", "social-media-marketing-berlin.html"), ("de", "social-media-marketing-berlin-de.html"), ("x-default", "social-media-marketing-berlin.html")],
      title="Instagram Reels &amp; Social Media Marketing in Berlin | ReachX.shop",
      desc="Photo and video shoots, Instagram Reels, content planning and social media marketing for cafés, salons, studios and local businesses in Berlin.",
      service="Instagram and social media marketing for Berlin businesses", stype="Social media marketing",
      area={"@type": "City", "name": "Berlin"},
      eyebrow="REACH X · BERLIN", h1="Instagram Reels and social media marketing in Berlin",
      intro="ReachX helps local businesses in Berlin turn their everyday work into Instagram content that brings people through the door. We plan, edit and publish Reels and posts, write captions in German and English, and connect your social profiles to a website that converts. <a href=\"/social-media-marketing-berlin-de.html\">Diese Seite auf Deutsch lesen</a>.",
      copy=[("How the content gets made", "<p>For Berlin businesses we can arrange an on-site photo and video shoot, booked in advance from our Berlin address at Stralauer Allee 20, 10245 Berlin. Between shoots, your team can film short clips on a phone using a simple shot list we send. We edit everything into Reels with captions, music suggestions and cover images, then schedule them with you. You keep full control of your accounts and approve everything before it goes live.</p>"),
            ("Local reach, not just likes", "<p>We plan content around the Berlin neighbourhoods and customers you actually serve, and we tie every profile back to your <a href=\"/local-marketing.html\">local marketing</a>, your Google Business Profile and your website, so attention turns into bookings and visits.</p>")],
      cards=[("Photo and video shoots", "On-site shoots for your business in Berlin, booked in advance, for Reels, posts, your website and Google profile."),
             ("Instagram Reels editing", "Short, captioned Reels edited from your footage, sized for Instagram, TikTok and YouTube Shorts."),
             ("Content calendar", "A monthly plan of Reels, posts and stories built around your offers, seasons and Berlin events."),
             ("Captions in German and English", "Captions and hashtags for local German-speaking customers and the city’s international audience."),
             ("Instagram ads and reporting", "Ad setup for local audiences and a simple monthly report on reach, profile visits and enquiries.")],
      steps=[("Brief.", "You tell us about the business, your customers and the neighbourhoods you serve."),
             ("Shot list.", "We send a simple list of clips to film on a phone each month."),
             ("Edit and approve.", "We edit Reels and posts and share them for your approval."),
             ("Publish and report.", "Content goes live on the agreed schedule, and you get a short monthly report.")],
      price=PRICE_EN, labels=dict(EN_LABELS, cardsEyebrow="SOCIAL MEDIA SERVICES", cardsH2="What we do for Berlin businesses",
                                  stepsH2="How it works"),
      faq=[("Can you shoot photos and videos at our business in Berlin?", "Yes. On-site photo and video shoots in Berlin can be booked in advance. Shoot dates, duration and price are confirmed in your written scope. Between shoots, your team can film short clips with a phone using our shot list."),
           ("Which businesses is this for?", "Cafés, restaurants, salons, barbers, fitness studios, boutiques and other local businesses in Berlin that want more people to discover and visit them."),
           ("Can you write captions in German?", "Yes. We write captions in German and English, and you approve every post before it is published."),
           ("Do you guarantee followers or sales?", "No. We plan and produce consistent, local content and measure what it brings, but we do not promise follower numbers, reach or sales.")]),

 dict(slug="social-media-marketing-berlin-de.html", lang="de", locale="de_DE", crumb="Social Media in Berlin",
      alts=[("de", "social-media-marketing-berlin-de.html"), ("en", "social-media-marketing-berlin.html"), ("x-default", "social-media-marketing-berlin.html")],
      title="Instagram-Reels &amp; Social-Media-Marketing in Berlin | ReachX.shop",
      desc="Foto- und Videoshootings, Instagram-Reels, Content-Planung und Social-Media-Marketing für Cafés, Salons, Studios und lokale Unternehmen in Berlin.",
      service="Instagram- und Social-Media-Marketing für Berliner Unternehmen", stype="Social-Media-Marketing",
      area={"@type": "City", "name": "Berlin"},
      eyebrow="REACH X · BERLIN", h1="Instagram-Reels und Social-Media-Marketing in Berlin",
      intro="ReachX unterstützt lokale Unternehmen in Berlin dabei, aus ihrem Arbeitsalltag Instagram-Inhalte zu machen, die neue Kundschaft bringen. Wir planen, schneiden und veröffentlichen Reels und Beiträge, schreiben Captions auf Deutsch und Englisch und verbinden Ihre Social-Media-Profile mit einer Website, die Anfragen erzeugt. <a href=\"/social-media-marketing-berlin.html\">Read this page in English</a>.",
      copy=[("So entstehen die Inhalte", "<p>Für Berliner Unternehmen organisieren wir auf Anfrage Foto- und Videoshootings vor Ort, die im Voraus gebucht werden. Unsere Berliner Adresse lautet Stralauer Allee 20, 10245 Berlin. Zwischen den Shootings kann Ihr Team kurze Clips mit dem Smartphone filmen, anhand einer einfachen Shotlist, die wir Ihnen schicken. Wir schneiden daraus Reels mit Untertiteln, Musikvorschlägen und Titelbildern und planen die Veröffentlichung gemeinsam mit Ihnen. Ihre Konten bleiben vollständig in Ihrer Hand, und Sie geben jeden Beitrag vor der Veröffentlichung frei.</p>"),
            ("Lokale Reichweite statt nur Likes", "<p>Wir planen die Inhalte rund um die Berliner Kieze und die Kundschaft, die Sie tatsächlich erreichen wollen. Jedes Profil verknüpfen wir mit Ihrem Google-Unternehmensprofil und Ihrer Website, damit aus Aufmerksamkeit Buchungen und Besuche werden.</p>")],
      cards=[("Foto- und Videoshootings", "Shootings vor Ort in Ihrem Berliner Unternehmen, im Voraus gebucht, für Reels, Beiträge, Ihre Website und Ihr Google-Profil."),
             ("Reels-Schnitt", "Kurze Reels mit Untertiteln aus Ihrem Material, passend für Instagram, TikTok und YouTube Shorts."),
             ("Redaktionsplan", "Ein monatlicher Plan für Reels, Beiträge und Stories rund um Ihre Angebote, die Saison und Berliner Veranstaltungen."),
             ("Captions auf Deutsch und Englisch", "Texte und Hashtags für die deutschsprachige Kundschaft vor Ort und das internationale Publikum der Stadt."),
             ("Instagram-Werbung und Reporting", "Einrichtung von Anzeigen für lokale Zielgruppen und ein kurzer monatlicher Bericht zu Reichweite, Profilaufrufen und Anfragen.")],
      steps=[("Briefing:", "Sie erzählen uns von Ihrem Unternehmen, Ihrer Kundschaft und Ihrem Kiez."),
             ("Shotlist:", "Wir schicken Ihnen jeden Monat eine einfache Liste mit Clips, die Sie mit dem Smartphone filmen."),
             ("Schnitt und Freigabe:", "Wir schneiden Reels und Beiträge und legen sie Ihnen zur Freigabe vor."),
             ("Veröffentlichung und Bericht:", "Die Inhalte gehen nach dem vereinbarten Plan online, und Sie erhalten einen kurzen Monatsbericht.")],
      price=PRICE_DE, labels=dict(DE_LABELS, cardsEyebrow="SOCIAL-MEDIA-LEISTUNGEN", cardsH2="Was wir für Berliner Unternehmen tun",
                                  stepsH2="So funktioniert es"),
      faq=[("Machen Sie Foto- und Videoaufnahmen in unserem Unternehmen in Berlin?", "Ja. Foto- und Videoshootings vor Ort in Berlin können im Voraus gebucht werden. Termin, Dauer und Preis halten wir im schriftlichen Angebot fest. Zwischen den Shootings kann Ihr Team kurze Clips mit dem Smartphone anhand unserer Shotlist filmen."),
           ("Für welche Unternehmen ist das geeignet?", "Für Cafés, Restaurants, Friseursalons, Barbershops, Fitnessstudios, Boutiquen und andere lokale Unternehmen in Berlin, die von mehr Menschen entdeckt und besucht werden möchten."),
           ("Schreiben Sie die Captions auf Deutsch?", "Ja. Wir schreiben Captions auf Deutsch und Englisch, und Sie geben jeden Beitrag frei, bevor er veröffentlicht wird."),
           ("Garantieren Sie Follower oder Umsatz?", "Nein. Wir planen und produzieren regelmäßig lokale Inhalte und messen die Ergebnisse, versprechen aber keine bestimmten Followerzahlen, Reichweiten oder Umsätze.")]),
 dict(slug="website-accessibility-ada-wcag.html", lang="en", locale="en_US", crumb="Accessibility",
      alts=[("en", "website-accessibility-ada-wcag.html"), ("x-default", "website-accessibility-ada-wcag.html")],
      title="Website Accessibility Audit &amp; Fixes (ADA, WCAG 2.2 AA) | ReachX.shop",
      desc="Accessibility audits and code-level fixes for Shopify, WordPress and custom sites. WCAG 2.2 AA, accessibility statement and monitoring. From $499.",
      service="Website accessibility audit and remediation", stype="Website accessibility remediation",
      area={"@type": "Country", "name": "United States"},
      eyebrow="REACH X · ACCESSIBILITY", h1="Website accessibility audits and fixes for small businesses",
      intro="ReachX finds and fixes the accessibility problems that stop people using screen readers, keyboards or zoom from using your website. We work on Shopify, WordPress and custom sites, fix the actual code, and give you a written report of what changed.",
      copy=[("Why it matters", "<p>Thousands of US businesses receive accessibility demand letters and lawsuits every year, and small online stores are frequent targets. An accessible site also works better for every customer: clearer forms, readable text and pages that work on any device.</p>"),
            ("Real fixes, not a widget", "<p>Overlay widgets do not make a website accessible on their own. We fix the underlying code: alt text, colour contrast, headings, labels, keyboard navigation and focus states. We test against WCAG 2.2 AA with automated tools and manual checks. No honest provider can promise that a business will never be sued, and we do not.</p>")],
      cards=[("Quick Fix: $499", "Automated and manual scan of up to 5 key pages, with the critical issues fixed in your theme or code and a short report."),
             ("Full Audit + Fix: $999", "Audit of your main templates (home, collection, product, cart, contact), with fixes applied, an accessibility statement and a before-and-after report."),
             ("Monitoring: $49 per month", "A monthly re-scan, fixes for new issues on pages you add, and an updated report you can keep on file."),
             ("Platforms", "Shopify, WordPress, WooCommerce, Wix and custom HTML. We need theme or admin access to apply fixes.")],
      steps=STEPS_EN,
      price="<p>Accessibility work is a separate, one-off service: <strong>$499 Quick Fix</strong> or <strong>$999 Full Audit + Fix</strong>, with optional <strong>$49 per month</strong> monitoring. It is billed in US dollars and paid through Wise.</p><p>To get started, <a href=\"/collaborate.html\">send us your website address</a> and we will reply within 24 hours.</p>",
      labels=EN_LABELS,
      faq=[("Will this make my website ADA compliant?", "We fix the issues we find against WCAG 2.2 AA, the standard courts and regulators usually refer to, and document the work. Accessibility is ongoing, so we cannot certify that a site is permanently compliant or guarantee you will never receive a claim."),
           ("Do you use an accessibility widget?", "No. We change your theme and content directly. Widgets alone do not fix the underlying problems."),
           ("How long does it take?", "A Quick Fix usually takes 3 to 5 working days, and a Full Audit + Fix 7 to 10 working days, depending on the size of the site."),
           ("Is this legal advice?", "No. We are a web development agency. If you have received a demand letter, speak to a lawyer, and we can carry out the technical fixes.")]),
]


if __name__ == "__main__":
    for p in PAGES:
        (R / p["slug"]).write_text(page(p), encoding="utf-8")
        print("wrote", p["slug"])
