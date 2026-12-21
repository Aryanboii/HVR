#!/usr/bin/env python3
"""Builds the HVR Infratech site (static HTML in /public). Run: python3 tools/build_hvr.py
Edit copy here, then re-run. Data files (plots, inventory, development progress) live in public/assets/data."""
import json, html, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
SITE = "https://www.a1infratech.in"          # <- change to your final domain, then re-run (also update sitemap/robots/SITE_URL)
BRAND = "HVR Infratech"
LEGAL = "HVR Infratech Pvt. Ltd."
ADDR = "G-19, 3rd floor, Sector 16, Noida, near metro station gate no. 3"
UDYAM = "UDYAM-DL-07-0023561"
GEO = (28.2586583, 77.61398)
CSS = "/assets/css/hvr-v1.css"
LOGO = "/assets/img/hvr-logo-v3.png"
LOGO_L = "/assets/img/hvr-logo-light-v2.png"
OG = "/assets/img/og-hvr.jpg"
HERO_W, HERO_S, HERO_J = "/assets/img/rabupura-hero-new-cba34b0f.webp", "/assets/img/rabupura-hero-720.webp", "/assets/img/rabupura-hero-new-cba34b0f.jpg"
e = html.escape

P_HOME, P_PROJ, P_DEV, P_LOC, P_FAQ = "/", "/shri-ram-enclave-rabupura", "/development", "/plots-near-jewar-airport", "/rabupura-plot-faqs"

# ---------------------------------------------------------------- data
plots = json.load(open(os.path.join(ROOT, "assets/data/shri-ram-enclave-plots-v1.json")))["plots"]
from collections import Counter
cnt = Counter(p["areaSqYd"] for p in plots)
col = {p["areaSqYd"]: p["color"] for p in plots}
N_PLOTS = len(plots)
N100, N200, N73 = cnt[100.0], cnt[200.0], cnt[73.33]
N_OTHER = N_PLOTS - N100 - N200 - N73
prog = json.load(open(os.path.join(ROOT, "assets/data/development-progress.json")))
DEV_UPDATED = "12 Dec 2026"

DIST = [("Film City", 4), ("Jhajhar Road", 5), ("Bulandshahr Road", 5), ("Yamuna Expressway", 5),
        ("Yamuna Gaurcity", 8), ("Galgotias University", 10), ("Jewar Airport (Noida Intl.)", 10), ("Buddh Circuit (F1)", 15)]

VIDS = [("rabupura-1-34a17091", "rabupura-1-7b518b40", "Green frontage & plantation"),
        ("rabupura-2-334d3505", "rabupura-2-181cf393", "Internal road & site office"),
        ("rabupura-3-13d706be", "rabupura-3-8f30218d", "Landscaped entrance with potted plants"),
        ("rabupura-4-74756dbe", "rabupura-4-50d7dd11", "Lawn & site walk-through"),
        ("rabupura-5-04e13ec4", "rabupura-5-d874bf6d", "Road development in progress"),
        ("rabupura-6-6e37fb0b", "rabupura-6-39edf088", "Paved road lined with plants"),
        ("rabupura-7-ebe45a80", "rabupura-7-52320531", "Site office & approach road")]
DVIDS = [("development-3-ef527f8e", "development-3-cf4d1f2e", "Road rolling & compaction"),
         ("development-4-9c3e529b", "development-4-13c55875", "Road, drain & plantation walk"),
         ("development-1-1eba439e", "development-1-00608df0", "Road base work in progress"),
         ("development-2-2d8b8b9a", "development-2-68af8821", "Road levelling & plantation")]

FAQS = [
 ("How do I get the best deal on a plot in Rabupura?", "Share your budget and requirement once through our enquiry form. Our team will call you with the plots that match your budget, the current payment plan and availability at Shri Ram Enclave, Rabupura, and can arrange a free site visit."),
 ("What plot sizes are available at Shri Ram Enclave?", f"Plot sizes range from about 58 to 508 sq. yd., and most plots are 100 sq. yd. The planned layout has {N_PLOTS} plots in total."),
 ("Which plot size suits my budget?", "Most plots at Shri Ram Enclave are 100 sq. yd., with smaller and larger plots also available. Tell us your budget and requirement and our team will suggest the plots that fit, along with current availability."),
 ("Where is Rabupura?", "Rabupura is in Gautam Buddha Nagar (Greater Noida), Uttar Pradesh, close to the Yamuna Expressway. Shri Ram Enclave is located at Rabupura, about 10 km from the Jewar (Noida International) Airport site as per the layout plan."),
 ("How far is Rabupura from Jewar Airport and the Yamuna Expressway?", "As per the layout plan, Jewar Airport (Noida Intl.) is about 10 km away and the Yamuna Expressway is about 5 km away. Film City is about 4 km, Jhajhar Road and Bulandshahr Road about 5 km each. Distances are approximate."),
 ("What is near Shri Ram Enclave?", "Nearby landmarks include Film City, Yamuna Gaurcity, Galgotias University and the Buddh International (F1) Circuit, along with several colleges and universities."),
 ("Can I visit the site before booking?", "Yes. There is an on-site sales office at the project, and we arrange free site visits. Use the enquiry form to book a visit and our team will call you to fix a time."),
 ("Is Shri Ram Enclave ready for possession?", "Shri Ram Enclave is an upcoming plotted project. Development work such as roads, sewer line, drainage and plantation has started and is visible in our site videos. Please ask our team for the latest development status before you decide."),
 ("What is the booking and payment process?", "Enquire online, visit the site, pick a plot from the layout, and our team will explain the payment plan and paperwork. Please read all documents carefully and verify them before paying any amount."),
 ("Can I get a home loan for a plot here?", "Loan eligibility for plots depends on the lender and on the project's approvals. Please check with your bank or lender, and our team can share the project documents they ask for."),
 ("Which documents should I check before buying a plot?", "Ask to see the ownership (title) documents, the approved layout plan, the proposed sale deed or registry draft, any RERA or authority registration that applies, and an encumbrance or no-dues certificate. Verify them independently, ideally with a property lawyer."),
 ("Will I get a registry for my plot?", "Registration of the sale deed is part of a standard plot purchase. Our team explains the registry process, timelines and charges for Shri Ram Enclave when you enquire. Please confirm these in writing before booking."),
 ("Who is selling Shri Ram Enclave?", f"The project is marketed by {LEGAL} from the corporate office at G-19, 3rd floor, Sector 16, Noida (near metro station, gate no. 3)."),
]

# ---------------------------------------------------------------- shared blocks
def jl(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>\n"

ORG = {"@context": "https://schema.org", "@type": "RealEstateAgent", "@id": SITE + "/#org", "name": BRAND, "legalName": LEGAL, "url": SITE + "/",
       "logo": SITE + LOGO, "image": SITE + OG,
       "description": "Residential plots at Shri Ram Enclave, Rabupura (Greater Noida), near Jewar Airport and the Yamuna Expressway.",
       "address": {"@type": "PostalAddress", "streetAddress": "G-19, 3rd Floor, Sector 16", "addressLocality": "Noida", "addressRegion": "Uttar Pradesh", "postalCode": "201301", "addressCountry": "IN"},
       "areaServed": ["Rabupura", "Greater Noida", "Gautam Buddha Nagar", "Jewar", "Noida"]}
WEB = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": f"{BRAND} · Shri Ram Enclave, Rabupura", "inLanguage": "en-IN", "publisher": {"@id": SITE + "/#org"}}

def crumbs(items):
    return jl({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]})

def head(title, desc, path, extra_ld="", preload="", css_extra=""):
    url = SITE + path
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-5NLRK2QL"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());</script>
<meta charset="utf-8"><script>document.documentElement.className+=" js"</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#150b1f">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en-IN" href="{url}"><link rel="alternate" hreflang="x-default" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{OG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}{OG}">
{jl(ORG)}{jl(WEB)}{extra_ld}<meta name="google-site-verification" content="rPzolstUT6GM4QvFprVXz3bd4ysgFq9_OYL9umG_3es" />
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..700&family=Manrope:wght@400..800&display=swap">
{preload}<link rel="stylesheet" href="{CSS}">{css_extra}
<link rel="icon" type="image/png" href="/assets/img/favicon-hvr.png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon-hvr.png">
</head>
'''

NAV = [("The Project", P_PROJ), ("Development", P_DEV), ("Location", P_LOC), ("FAQs", P_FAQ), ("Company", "/#company")]

def header(active=""):
    links = "".join(f'<a href="{u}"' + (' aria-current="page"' if u == active else "") + f">{n}</a>" for n, u in NAV)
    mlinks = "".join(f'<a href="{u}">{n}</a>' for n, u in NAV)
    return f'''<body data-wa="" data-pop="{"always" if active == "/" else "session"}">
<header id="hd"><div class="hd">
  <a class="brand" href="/" aria-label="{LEGAL} - home"><img src="{LOGO}" alt="{LEGAL}" width="140" height="51"></a>
  <nav class="main" aria-label="Primary">{links}<button class="btn" data-open="customer">Book site visit</button></nav>
  <button id="mb" aria-expanded="false" aria-controls="mn">Menu</button>
</div></header>
<div id="mn" aria-label="Menu">{mlinks}<div class="btns"><button class="btn" data-open="customer">Book a free site visit</button></div></div>
'''

def footer():
    return f'''<footer><div class="wrap">
  <div class="fg">
    <div><img class="fl" src="{LOGO_L}" alt="{LEGAL}" width="160" height="57" loading="lazy"><p>Plots at Shri Ram Enclave, Rabupura, near Jewar Airport. Land. Legacy. Lifestyle.</p></div>
    <div><b>Rabupura</b><ul><li><a href="{P_PROJ}">Shri Ram Enclave plots</a></li><li><a href="{P_DEV}">Development updates</a></li><li><a href="{P_LOC}">Plots near Jewar Airport</a></li><li><a href="{P_FAQ}">Buyer FAQs</a></li></ul></div>
    <div><b>Company</b><ul><li><a href="/#company">Company profile</a></li><li><a href="#" data-open="customer">Book a site visit</a></li></ul></div>
    <div><b>Corporate office</b><p>{ADDR}</p><b style="margin-top:20px">Udyam Registration No.</b><p>{UDYAM}</p></div>
  </div>
  <p class="dis">Photos and videos are site and developer-brochure material; brochure renders are conceptual. Prices, distances, travel times, amenities and benefits are indicative, per developer information, and subject to change without notice. Rental, appreciation and return potential are not guaranteed. Not an offer or contract. Please verify RERA registration and approvals before purchase. T&amp;Cs apply. © {LEGAL}</p>
  <p class="cr">Created by <a href="">Aryan</a></p>
</div></footer>

<div class="sb" id="sb"><button data-open="customer">Book a free site visit</button></div>
<a class="wa" id="wa" href="#" aria-label="Chat on WhatsApp" hidden>WhatsApp us</a>

<dialog id="eq" aria-label="Enquiry">
  <aside class="eq-side"><img class="bg" src="{HERO_J}" alt="" loading="lazy"><img class="lg" src="{LOGO_L}" alt="{LEGAL}" width="130" height="46"><div><h3>Your plot in <em>Rabupura</em> awaits.</h3><ul><li>Free site visit assistance</li><li>Best deal matched to your budget</li><li>A personal call from our team</li></ul></div></aside>
  <div class="eq-main">
    <button class="x" type="button" aria-label="Close">×</button>
    <form novalidate>
      <div class="fl">
        <h3></h3><p></p>
        <label for="f-name">Full name *</label><input id="f-name" name="name" autocomplete="name">
        <label for="f-phone">Phone number *</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel">
        <div class="cu"><label for="f-budget">Budget</label><select id="f-budget" name="budget"><option value="">Select your budget</option><option>Under ₹25 Lakh</option><option>₹25 – 50 Lakh</option><option>₹50 Lakh – ₹1 Crore</option><option>Above ₹1 Crore</option></select>
          <label for="f-req">Requirement</label><select id="f-req" name="requirement"><option value="">Select plot requirement</option><option>Around 100 sq. yd.</option><option>Below 100 sq. yd.</option><option>Above 100 sq. yd.</option><option>Not sure yet, need guidance</option></select></div>
        <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="er" role="alert"></div>
        <button type="submit">Submit</button>
        <button type="button" class="skip">Skip, let me browse</button>
      </div>
      <div class="ok" hidden><h3>Thank you!</h3><p>We have received your details. Our team will contact you shortly.</p></div>
    </form>
  </div>
</dialog>
<dialog id="vw" aria-label="Media viewer"><button class="x" type="button" aria-label="Close">×</button><div id="vc"></div><p id="vt"></p></dialog>
'''

def scripts(*extra):
    s = '<script src="/assets/js/hvr-ui-v1.js" defer></script>\n<script src="/assets/js/hvr-app-v1.js" defer></script>\n'
    for x in extra: s += f'<script src="/assets/js/{x}" defer></script>\n'
    return s + "</body>\n</html>\n"

def sun(): return '<div class="sunwrap" aria-hidden="true"></div>'

def page_hero(kick, h1, lead, crumb, btns=True):
    b = f'<div class="btns"><button class="btn" data-open="customer">Book a free site visit</button><a class="btn g" href="{P_PROJ if crumb != "Shri Ram Enclave" else "#explore-3d"}">{"Explore the project" if crumb != "Shri Ram Enclave" else "Explore in 3D"}</a></div>' if btns else ""
    return f'''<main id="top">
<section class="ph-hero"><div class="stars"></div>{sun()}<div class="wrap"><div class="in">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span aria-current="page">{crumb}</span></nav>
  <span class="kick" style="margin-top:22px;display:flex">{kick}</span>
  <h1>{h1}</h1><p class="lead">{lead}</p>{b}
</div></div></section>
'''

def explorer(h2, p):
    return f'''<section class="sec sky" id="explore-3d" aria-labelledby="pe-h"><div class="stars"></div>
  <div class="wrap wide" style="position:relative"><div class="sh c rv"><span class="kick">Interactive layout</span><h2 id="pe-h">{h2}</h2><p>{p}</p></div>
  <div class="pe-shell"><div class="pe-wrap"><div class="pe" id="pe">
    <div class="pe-ph"><div class="pe-spin" aria-hidden="true"></div><p>Loading the 3D layout…</p><button class="btn" type="button" data-pe-launch>Open the 3D layout</button><p class="pe-err" role="alert">The 3D layout could not load. Ask our team and we will share the plan and plot details.</p></div>
  </div></div></div></div>
</section>
'''

def sizes():
    return f'''<section class="sec" id="sizes"><div class="wrap">
  <div class="sh rv"><span class="kick">Plot sizes</span><h2>One colour for <i>every size.</i></h2><p>In the 3D explorer, plots of the same size share the same colour, so the layout reads at a glance. Plots run from about 58 to 508 sq. yd., and most are 100 sq. yd.</p></div>
  <div class="sizes">
    <div class="sz rv" style="--c:{col[100.0]}"><b>100 <small>sq. yd.</small></b><span>The most common size in the layout. Roughly 900 sq. ft.</span><em class="n">{N100} plots</em></div>
    <div class="sz rv" style="--c:{col[200.0]}"><b>200 <small>sq. yd.</small></b><span>Larger plots for bigger homes. Roughly 1,800 sq. ft.</span><em class="n">{N200} plots</em></div>
    <div class="sz rv" style="--c:{col[73.33]}"><b>73.33 <small>sq. yd.</small></b><span>Compact plots for smaller budgets. Roughly 660 sq. ft.</span><em class="n">{N73} plots</em></div>
    <div class="sz rv" style="--c:conic-gradient(#8ec5d6,#c9a0dc,#e8b88a,#8ec5d6)"><b>58–508 <small>sq. yd.</small></b><span>Corner, odd-shape and large plots, each size with its own colour.</span><em class="n">{N_OTHER} plots</em></div>
  </div></div></section>
'''

def ruler(h2, p, extra=""):
    mx = 15
    rows = "".join(f'<li><span>{e(n)}</span><div class="bar"><i style="--v:{k/mx*100:.0f}%"></i></div><em>{"~" if n.startswith("Buddh") else ""}{k} km</em></li>' for n, k in DIST)
    return f'''<section class="sec" id="distances"><div class="wrap"><div class="ruler">
  <div><div class="sh rv"><span class="kick">Distances from the project</span><h2>{h2}</h2><p>{p}</p></div>
    <ul class="rl rv" aria-label="Distances from Shri Ram Enclave">{rows}</ul>
    <p class="note">Distances are as per the layout plan and are approximate. Please confirm travel times during your site visit.</p>{extra}</div>
  <figure class="fig rv"><img src="/assets/img/rabupura-aerial-10ce357f.svg" alt="Illustration of Shri Ram Enclave at Rabupura with Film City, Jewar Airport, a university, the F1 circuit and the Yamuna Expressway around it" width="1600" height="760" loading="lazy" decoding="async"><figcaption>Illustration of Shri Ram Enclave and its surroundings. Not to scale.</figcaption></figure>
</div></div></section>
'''

ICONS = {
 "sewer": '<path d="M3 7h9a4 4 0 0 1 4 4v3"/><path d="M16 14a2 2 0 1 0 4 0 2 2 0 0 0-4 0z"/><path d="M3 12h5a2 2 0 0 1 2 2v7"/><path d="M7 21h6"/>',
 "road": '<path d="M9 3 4 21M15 3l5 18"/><path d="M12 5v3M12 11v3M12 17v3"/>',
 "park": '<path d="M12 21v-7"/><path d="M12 3a5 5 0 0 0-4 8 4 4 0 0 0 1 6h6a4 4 0 0 0 1-6 5 5 0 0 0-4-8z"/><path d="M4 21h16"/>',
 "temple": '<path d="M12 2v3"/><path d="M7 9a5 5 0 0 1 10 0"/><path d="M5 9h14"/><path d="M7 9v11M17 9v11M12 9v11"/><path d="M3 21h18"/>',
 "power": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "solar": '<path d="M5 9l2-5h10l2 5z"/><path d="M12 4v5M8.5 4l-.7 5M15.5 4l.7 5"/><path d="M12 9v12M8 21h8"/>',
 "gate": '<path d="M4 21V8l4-3v16M20 21V8l-4-3v16"/><path d="M8 10h8M8 21V10M16 21V10M12 10v11"/>',
 "drain": '<path d="M12 3s6 6.5 6 10a6 6 0 0 1-12 0c0-3.5 6-10 6-10z"/><path d="M3 21h18"/>',
}
STAGES = ["Planned", "Started", "Building", "Done"]

def stepper(cur):
    li = "".join(f'<li class="{"on" if i < cur else ""}{" cur" if i == cur - 1 else ""}"><i></i><span>{n}</span></li>' for i, n in enumerate(STAGES))
    return f'<ol class="stp" data-s="{cur}" aria-label="Stage {cur} of 4: {STAGES[cur-1]}">{li}</ol>'

def tracker(h2, p):
    items = ""
    for n, i in enumerate(prog["items"], 1):
        items += (f'<article class="dk" data-k="{i["icon"]}"><span class="no" aria-hidden="true">{n:02d}</span>'
                  f'<div class="ic"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[i["icon"]]}</svg></div>'
                  f'<span class="st">Work started</span><h3>{e(i["name"])}</h3><p>{e(i["note"])}</p>{stepper(2)}</article>')
    return f'''<section class="sec wine" id="progress" aria-labelledby="dt-h"><div class="stars"></div><div class="wrap" style="position:relative">
  <div class="sh rv"><span class="kick">Live from the site</span><h2 id="dt-h">{h2}</h2><p>{p} Last updated <span class="dt-up">{DEV_UPDATED}</span>.</p></div>
  <div class="dtk" id="dtk">{items}</div>
  <p class="note" style="color:rgba(255,244,226,.6)">Progress is indicative and may change. Ask our team for the latest status or see it yourself on a free site visit.</p>
  {{LOG}}
</div></section>
<script src="/assets/js/dev-tracker-v3.js" defer></script>
'''

def vid_grid(v, cls="vs"):
    return f'<div class="{cls}">' + "".join(
        f'<button class="vt rv" aria-label="Play video: {e(t)}" data-v="/assets/vid/{m}.mp4"><img src="/assets/vid/{j}.jpg" alt="" loading="lazy" decoding="async" width="360" height="480"><span class="ply">▶</span><b>{e(t)}</b></button>' for m, j, t in v) + "</div>"

def faq_list(items):
    return "".join(f'<details class="q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)

def faq_ld(items):
    return jl({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]})

def final_cta():
    return f'''<section class="final"><div class="stars"></div>{sun()}<div class="wrap">
  <span class="kick" style="display:flex;justify-content:center;position:relative;z-index:2">Free site visit</span>
  <h2 class="rv">Stand on your plot <i class="gold">at sunrise.</i></h2>
  <p>Tell us your budget and requirement. Our team will call you and arrange a free site visit at Rabupura.</p>
  <div class="btns"><button class="btn" data-open="customer">Book a free site visit</button><a class="btn g" href="/shri-ram-enclave-rabupura#explore-3d">Explore the layout in 3D</a></div>
</div></section>
'''


def story():
    q = lambda x: html.escape(json.dumps(x, ensure_ascii=False), quote=True)
    ch = [
     ("Overview", "A planned neighbourhood of %d plots" % N_PLOTS, "Shri Ram Enclave is laid out on one planned site at Rabupura, Greater Noida. Scroll to fly through the layout. The homes you see are illustrative, drawn for scale.",
       {"n": str(N_PLOTS), "u": "plots", "rows": [["Location", "Rabupura, G.B. Nagar"], ["Plot sizes", "58–508 sq. yd."], ["Most common", "100 sq. yd."], ["Roads", "30, 24 &amp; 22 ft"]]}),
     ("Gate &amp; roads", "A 30 ft main road, and a gate to match", "The layout is built around a 30 ft main road, with 24 ft and 22 ft internal roads. A gated entrance, plantation and street lighting are part of the development work on site.",
       {"n": "30 ft", "u": "main road", "rows": [["Internal roads", "24 ft &amp; 22 ft"], ["Entrance", "Gated layout"], ["Street lights", "UPPCL &amp; solar"], ["Plantation", "Along the roads"]]}),
     ("100 sq. yd.", "100 sq. yd.: the most common plot", f"{N100} of the {N_PLOTS} plots are 100 sq. yd., about 900 sq. ft. Most are 22 ft 6 in by 40 ft, a size that suits a compact family home with a small front and back yard.",
       {"n": "100", "u": "sq. yd.", "rows": [["Area", "≈ 900 sq. ft."], ["Typical plot", "22′-6″ × 40′"], ["Plots this size", str(N100)], ["Price", "On request"]]}),
     ("200 sq. yd.", "200 sq. yd.: room to build bigger", f"{N200} plots are 200 sq. yd., about 1,800 sq. ft. Most measure 24 ft by 75 ft, for larger homes or extra garden space.",
       {"n": "200", "u": "sq. yd.", "rows": [["Area", "≈ 1,800 sq. ft."], ["Typical plot", "24′ × 75′"], ["Plots this size", str(N200)], ["Price", "On request"]]}),
     ("73.33 sq. yd.", "73.33 sq. yd.: compact and efficient", f"{N73} plots are 73.33 sq. yd., about 660 sq. ft., for smaller budgets.",
       {"n": "73.33", "u": "sq. yd.", "rows": [["Area", "≈ 660 sq. ft."], ["Plots this size", str(N73)], ["Price", "On request"], ["Availability", "Ask our team"]]}),
     ("Plot colours", "One colour for every size", "Plots of the same size share one colour, so the whole layout reads at a glance. Use the plot finder below to search by number, size and road width.",
       {"n": "58–508", "u": "sq. yd.", "rows": [["100 sq. yd.", f"{N100} plots"], ["200 sq. yd.", f"{N200} plots"], ["73.33 sq. yd.", f"{N73} plots"], ["Other sizes", f"{N_OTHER} plots"]]}),
     ("Location", "About 10 km from Jewar Airport", "Film City is about 4 km away and the Yamuna Expressway about 5 km, as per the layout plan. Come and see it in person: our team arranges free site visits.",
       {"n": "~10 km", "u": "to Jewar Airport", "rows": [["Film City", "~4 km"], ["Yamuna Expressway", "~5 km"], ["Galgotias University", "~10 km"], ["Buddh Circuit (F1)", "~15 km"]]}),
    ]
    n = len(ch)
    cards = ""
    for i, (lab, h3, p, st) in enumerate(ch):
        rows = "".join(f"<li><span>{a}</span><b>{b}</b></li>" for a, b in st["rows"])
        cta = f'<div class="btns" style="margin-top:18px"><button class="btn" data-open="customer">Book a free site visit</button></div>' if i == n - 1 else ""
        cards += f'<article class="sc" data-i="{i}" data-stat="{q(st)}"><span class="kick">{i+1:02d} / {n:02d}</span><h3>{h3}</h3><p>{p}</p><ul class="sc-rows">{rows}</ul>{cta}</article>'
    tl = "".join(f'<button type="button" aria-label="Go to: {lab}"><i></i><span>{lab}</span></button>' for lab, *_ in ch)
    return f'''<section class="story" id="tour-3d" style="--n:{n}" aria-label="Scroll-driven 3D tour of Shri Ram Enclave">
  <div class="story-stick">
    <div class="story-cv"></div>
    <div class="story-load" aria-hidden="true"><div class="pe-spin"></div><p>Loading the 3D tour…</p></div>
    <div class="tilt top" aria-hidden="true"></div><div class="tilt bot" aria-hidden="true"></div>
    <div class="story-pin" hidden aria-hidden="true"><b></b><span></span></div>
    <div class="story-cards">{cards}</div>
    <aside class="story-stat" aria-hidden="true"><div class="sbig"><b></b><span></span></div><ul class="sbr"></ul><p>Homes and trees are illustrative.</p></aside>
    <nav class="tl" aria-label="Tour chapters"><div class="tl-line"><div class="tl-fill"></div></div><div class="tl-dots">{tl}</div></nav>
    <div class="story-hint" aria-hidden="true">Scroll to move through the layout <span>↓</span></div>
  </div>
  <figure class="story-fb"><img src="/assets/img/rabupura-layout-plan-4646ba6a.jpg" alt="Layout plan of Shri Ram Enclave, Rabupura" width="1500" height="1800" loading="lazy"></figure>
</section>
<script src="/assets/js/story-loader-v1.js" defer></script>
'''

def tour_intro():
    return '''<section class="sec sky" style="padding-bottom:clamp(36px,5vw,64px)"><div class="stars"></div><div class="wrap" style="position:relative"><div class="sh c" style="margin-bottom:0"><span class="kick">The 3D tour</span><h2>Fly through <i class="gold">Shri Ram Enclave.</i></h2><p>Scroll down and the camera takes you from the sky to the gate, then down to the plots, one size at a time.</p></div></div></section>
'''

import re, hashlib
def _ver(m):
    path = os.path.join(ROOT, m.group(1).lstrip("/"))
    try: h = hashlib.md5(open(path, "rb").read()).hexdigest()[:8]
    except OSError: return m.group(0)
    return m.group(1) + "?v=" + h

def write(name, s):
    # cache-busting: every local css/js gets ?v=<content hash>, so a redeploy can never be served stale
    s = re.sub(r'(/assets/(?:css|js)/[A-Za-z0-9_.\-]+\.(?:css|js))(?=")', _ver, s)
    open(os.path.join(ROOT, name), "w").write(s)

# ---------------------------------------------------------------- HOME
def home():
    t = "Plots in Rabupura near Jewar Airport | Shri Ram Enclave, Greater Noida | HVR Infratech"
    d = "Buy residential plots in Rabupura near Jewar Airport and Film City, Greater Noida. Shri Ram Enclave offers 58 to 508 sq. yd. plots on wide roads. Book a free site visit with HVR Infratech."
    pre = f'<link rel="preload" as="image" href="{HERO_S}" type="image/webp" media="(max-width:620px)" fetchpriority="high"><link rel="preload" as="image" href="{HERO_W}" type="image/webp" media="(min-width:621px)" fetchpriority="high">'
    ex = '<link rel="stylesheet" href="/assets/css/plot-explorer-v3.css">'
    log = f'''<div class="log"><div class="rv"><time>12 Dec 2026</time><h3>Road base and levelling in progress</h3><p>Gravel base laid and levelled with machines on the internal road. Saplings are kept ready for plantation along the road.</p><div class="btns" style="margin-top:22px"><a class="btn g" href="{P_DEV}">All development updates</a></div></div>{vid_grid(DVIDS)}</div>'''
    h = head(t, d, "/", preload=pre, css_extra=ex)
    h += header("/")
    h += f'''<main id="top">
<section class="hero"><div class="stars"></div>{sun()}
  <div class="wrap in">
    <span class="kick" style="display:flex;justify-content:center">Shri Ram Enclave · Rabupura, Greater Noida</span>
    <h1>Plots in Rabupura, <i class="gold">where the first light falls.</i></h1>
    <p class="lead">Planned residential plots near Film City and the road to Jewar Airport. Tell us your budget once and we will call you with the right plots and a free site visit.</p>
    <div class="btns"><button class="btn" data-open="customer">Get the best deal for my budget</button><a class="btn g" href="#explore-3d">Walk the layout in 3D</a></div>
  </div>
  <div class="arch"><picture><source type="image/webp" media="(max-width:620px)" srcset="{HERO_S}"><source type="image/webp" srcset="{HERO_W}"><img src="{HERO_J}" alt="Entrance gate and paved road of Shri Ram Enclave, Rabupura at dusk" width="1024" height="1280" fetchpriority="high" decoding="async"></picture></div>
  <span class="chip a">☀ Near Film City</span><span class="chip b">Jewar Airport · ~10 km</span>
</section>
<section class="stats"><div class="wrap"><div class="row">
  <div class="rv"><b>{N_PLOTS}</b><span>planned plots</span></div><div class="rv"><b>58–508</b><span>sq. yd. plot sizes</span></div><div class="rv"><b>30 ft</b><span>main road, with 24 ft &amp; 22 ft internal roads</span></div><div class="rv"><b>~10 km</b><span>to Jewar Airport</span></div>
</div></div></section>

{ruler("On the road <i>to Jewar.</i>", "Film City, the Yamuna Expressway, Galgotias University and the Jewar (Noida International) Airport site all sit within a short drive of Shri Ram Enclave.")}
{tour_intro()}{story()}
{explorer("Now find <i>your plot.</i>", "Rotate the layout, search by plot number, filter by size and road width, then enquire about the exact plot you like. Tap <b>Around</b> to see Film City, the airport and the university.")}
{sizes()}
{tracker("Watch Rabupura <i>being built.</i>", "Work has already started at the project. Here is what is going up on site.").replace("{LOG}", log)}

<section class="sec" id="company" aria-labelledby="cp-h"><div class="wrap">
  <div class="sh c rv"><span class="kick">Company profile</span><h2 id="cp-h">The people behind <i>HVR Infratech.</i></h2><p>{LEGAL} develops plotted projects where airports and expressways are taking shape. Shri Ram Enclave at Rabupura is our current project, backed by site visits, honest guidance and clear paperwork.</p></div>
  <div class="ppl">
    <article class="pp rv"><div class="ph"><img src="/assets/img/team-vikram-8ab14a6d.jpg" alt="Vikram Rajput, Founder and CEO of HVR Infratech" loading="lazy" decoding="async" width="480" height="600"></div><h3>Vikram Rajput</h3><div class="rl2">Founder &amp; CEO</div><p>Guiding every project and customer with a focus on transparency and on-ground delivery.</p></article>
    <article class="pp rv"><div class="ph"><img src="/assets/img/team-founder-ddc44ed1.jpg" alt="Manoj Jain, Founder and CEO of HVR Infratech" loading="lazy" decoding="async" width="840" height="837"></div><h3>Manoj Jain</h3><div class="rl2">Founder &amp; CEO</div><q>Let’s Grow Together. Let’s Build a Better Tomorrow.</q></article>
  </div>
  <div class="facts rv"><div><small>Company</small><b>{LEGAL}</b></div><div><small>Udyam Registration No.</small><b>{UDYAM}</b></div><div><small>Corporate office</small><b>{ADDR}</b></div><div><small>Current project</small><b>Shri Ram Enclave, Rabupura</b></div></div>
</div></section>

<section class="sec" id="faq" style="padding-top:0"><div class="wrap">
  <div class="hi rv" id="hindi"><div class="sunico" aria-hidden="true"></div><div><h2>राबूपुरा में प्लॉट, जेवर एयरपोर्ट के पास।</h2><p>Rabupura mein plot kharidna chahte hain? Shri Ram Enclave, Rabupura (Greater Noida, G.B. Nagar) ek planned plotted project hai jo Yamuna Expressway, Film City aur Jewar (Noida International) Airport ke paas hai. Yahan 58 se 508 sq. yd. tak ke plots hain, chaudi sadkon ke saath. Apna budget bataiye, hamari team aapko sahi plot dikhayegi aur free site visit karayegi.</p></div></div>
  <div class="faq"><div class="sh rv"><span class="kick">Buyer FAQs</span><h2>Asked before <i>every site visit.</i></h2><p>Straight answers on plot sizes, location, documents and the buying process.</p><div class="btns" style="margin-top:24px"><a class="btn o" href="{P_FAQ}">Read all FAQs</a></div></div>
  <div class="rv">{faq_list(FAQS[:6])}</div></div>
</div></section>

</main>
{final_cta()}
{footer()}'''
    h += scripts("plot-loader-v4.js")
    write("index.html", h)

# ---------------------------------------------------------------- PROJECT
def project():
    t = "Shri Ram Enclave, Rabupura | Residential Plots 58–508 sq. yd. | HVR Infratech"
    d = f"Shri Ram Enclave at Rabupura, Greater Noida: {N_PLOTS} planned residential plots from 58 to 508 sq. yd., 30 ft main road, near Jewar Airport and the Yamuna Expressway. Explore the layout in 3D."
    ld = crumbs([("Home", "/"), ("Shri Ram Enclave, Rabupura", P_PROJ)]) + jl({
        "@context": "https://schema.org", "@type": "RealEstateListing", "name": "Shri Ram Enclave, Rabupura", "url": SITE + P_PROJ,
        "description": d, "image": SITE + OG, "inLanguage": "en-IN",
        "about": {"@type": "Place", "name": "Shri Ram Enclave", "address": {"@type": "PostalAddress", "addressLocality": "Rabupura, Greater Noida", "addressRegion": "Uttar Pradesh", "addressCountry": "IN"},
                  "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}}}) + faq_ld(FAQS[:2] + FAQS[7:8] + FAQS[11:12])
    h = head(t, d, P_PROJ, extra_ld=ld, css_extra='<link rel="stylesheet" href="/assets/css/plot-explorer-v3.css">')
    h += header(P_PROJ)
    h += page_hero("Upcoming plotted project · Rabupura", "Shri Ram Enclave, <i class=\"gold\">a planned neighbourhood.</i>",
                   f"{N_PLOTS} residential plots from about 58 to 508 sq. yd. at Rabupura (G.B. Nagar, Greater Noida), near the Yamuna Expressway and Jewar Airport.", "Shri Ram Enclave")
    h += f'''<section class="sec"><div class="wrap"><div class="two">
  <div class="rv"><span class="kick">Project details</span><h2 style="margin:16px 0 28px">The project <i>at a glance.</i></h2>
    <div class="spec" style="grid-template-columns:1fr">
      <div><small>Project</small><b>Shri Ram Enclave</b></div><div><small>Location</small><b>Rabupura, G.B. Nagar (Greater Noida), Uttar Pradesh</b></div>
      <div><small>Type</small><b>Residential plotted development (upcoming)</b></div><div><small>Total plots</small><b>{N_PLOTS} on a planned layout</b></div>
      <div><small>Plot sizes</small><b>About 58 to 508 sq. yd. (most 100 sq. yd.)</b></div><div><small>Roads</small><b>30 ft main road, 24 ft &amp; 22 ft internal roads</b></div>
      <div><small>On site</small><b>Paved internal road, tree plantation, green lawns, sales office</b></div><div><small>Nearest airport</small><b>Jewar (Noida Intl.), about 10 km</b></div>
    </div><p class="note">Distances and details are as per the layout plan and are approximate. Rates, availability and approvals may change. Please confirm with our team and verify approvals before booking.</p></div>
  <div class="prose rv"><span class="kick">Overview</span><h2 style="margin:16px 0 24px">A planned layout, <i>wide roads.</i></h2>
    <p>Shri Ram Enclave is a planned plotted project at Rabupura, in Gautam Buddha Nagar near Greater Noida. The layout has {N_PLOTS} residential plots, with most plots at 100 sq. yd. and sizes ranging up to 508 sq. yd.</p>
    <p>The project is planned around a 30 ft main road with 24 ft and 22 ft internal roads. Tree plantation and green lawns are already visible at the frontage in our site videos, and there is an on-site sales office where you can walk through the layout with our team.</p>
    <p>Rabupura is about 5 km from the Yamuna Expressway and about 10 km from the Jewar (Noida International) Airport site, with Film City, Galgotias University and the Buddh International (F1) Circuit in the surrounding area. <a href="{P_LOC}">See the full location guide</a>.</p>
    <div class="btns" style="margin-top:26px"><button class="btn" data-open="customer">Get best deal &amp; availability</button><a class="btn o" href="{P_DEV}">Development updates</a></div></div>
</div></div></section>
{tour_intro()}{story()}
{explorer("Now find <i>your plot.</i>", "Explore every plot, compare plot sizes, check availability and find your ideal property.")}
{sizes()}
<section class="sec" style="padding-top:0" id="layout"><div class="wrap"><div class="two">
  <div class="rv"><span class="kick">Layout plan</span><h2 style="margin:16px 0 24px">Plan, map <i>&amp; roads.</i></h2>
    <button class="zoom" type="button" aria-label="Enlarge layout plan"><picture><source type="image/webp" srcset="/assets/img/rabupura-layout-plan-4646ba6a.webp"><img src="/assets/img/rabupura-layout-plan-4646ba6a.jpg" alt="Layout plan of Shri Ram Enclave, Rabupura" width="1500" height="1800" loading="lazy" decoding="async"></picture><span>Tap to enlarge</span></button></div>
  <div class="rv"><span class="kick">On the map</span><h2 style="margin:16px 0 24px">Find <i>the site.</i></h2>
    <div class="map"><iframe title="Shri Ram Enclave on Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={GEO[0]},{GEO[1]}&z=16&hl=en&output=embed"></iframe></div>
    <div class="btns" style="margin-top:18px"><a class="btn d" href="https://www.google.com/maps?q={GEO[0]},{GEO[1]}&z=17&hl=en" target="_blank" rel="noopener">Open in Google Maps</a><a class="btn o" href="https://www.google.com/maps/dir/?api=1&destination={GEO[0]},{GEO[1]}" target="_blank" rel="noopener">Get directions</a><button class="btn o" type="button" data-share-map>Share map</button><a class="btn o" id="wa-share" href="https://wa.me/?text=Shri%20Ram%20Enclave%2C%20Rabupura%20(HVR%20Infratech)%3A%20https%3A%2F%2Fwww.google.com%2Fmaps%3Fq%3D28.2586583%2C77.61398" target="_blank" rel="noopener">Share on WhatsApp</a></div></div>
</div></div></section>
{ruler("Everything within <i>a short drive.</i>", "Distances from the project gate, as per the layout plan.")}
<section class="sec dark" id="gallery"><div class="wrap">
  <div class="sh rv"><span class="kick">Gallery</span><h2>Walk the site, <i class="gold">on video.</i></h2><p>Seven short videos from the project: frontage, internal roads, lawns and the site office.</p></div>
  {vid_grid(VIDS, "vs l")}
</div></section>
<section class="sec" id="documents"><div class="wrap"><div class="two">
  <div class="rv"><span class="kick">Documents &amp; approvals</span><h2 style="margin:16px 0 20px">Check <i>before you buy.</i></h2><p>Buying land is a big decision. Our team shares the project documents, payment plan and approval details on request. Please verify all of them independently, ideally with a property lawyer, before you book.</p><div class="btns" style="margin-top:24px"><button class="btn" data-open="customer">Ask for project documents</button></div></div>
  <ul class="docs rv"><li>Ownership (title) documents for the land</li><li>Approved layout plan and plot numbers</li><li>Draft sale deed / registry terms and charges</li><li>RERA or authority registration, where applicable</li><li>Encumbrance or no-dues certificate</li><li>Written payment plan, PLC and other charges</li></ul>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="faq"><div class="sh rv"><span class="kick">FAQs</span><h2>About <i>the project.</i></h2><div class="btns" style="margin-top:24px"><a class="btn o" href="{P_FAQ}">All buyer FAQs</a></div></div><div class="rv">{faq_list(FAQS[:2] + FAQS[7:8] + FAQS[11:12])}</div></div></div></section>
</main>
{final_cta()}
{footer()}'''
    h += scripts("plot-loader-v4.js")
    write("shri-ram-enclave-rabupura.html", h)

# ---------------------------------------------------------------- DEVELOPMENT
def development():
    t = "Development Updates | Shri Ram Enclave, Rabupura | HVR Infratech"
    d = "Live development at Shri Ram Enclave, Rabupura: sewer line, RCC road, park, temple, UPPCL and solar lights, gated society and drainage. Watch site videos and progress updates."
    h = head(t, d, P_DEV, extra_ld=crumbs([("Home", "/"), ("Development updates", P_DEV)]))
    h += header(P_DEV)
    h += page_hero("Live development updates · Rabupura", "Development, <i class=\"gold\">already underway.</i>",
                   "Work has already started at Shri Ram Enclave. See what is being built, watch the latest videos from the site and come back for fresh updates.", "Development updates")
    log = f'''<div class="log"><div class="rv"><span class="kick">Progress log</span><h2 style="margin-top:16px;font-size:clamp(1.8rem,3.4vw,2.8rem)">Latest site <i class="gold">updates.</i></h2><p style="margin-top:14px">We add new updates here as work moves ahead.</p>
      <div style="margin-top:28px"><time>12 Dec 2026</time><h3>Road base and levelling in progress</h3><p>Gravel base laid and levelled with machines on the internal road. Another site clip shows road levelling and saplings kept ready for plantation along the road.</p></div></div>
      <div class="rv"><span class="kick">Site videos</span><div style="margin-top:18px">{vid_grid(DVIDS)}</div></div></div>'''
    tr = tracker("What is being built <i>at the project.</i>", "Work on every item below has already started on site. Each one is also an amenity of Shri Ram Enclave.").replace("{LOG}", log)
    h += tr
    h += f'''<section class="sec"><div class="wrap"><div class="cards3">
  <div class="cd rv"><span class="n">01</span><h3>Planned layout</h3><p>{N_PLOTS} plots on a layout planned around a 30 ft main road with 24 ft and 22 ft internal roads.</p></div>
  <div class="cd rv"><span class="n">02</span><h3>Park &amp; temple</h3><p>A 2,500 sq. ft. park with a walking area and a temple inside the project.</p></div>
  <div class="cd rv"><span class="n">03</span><h3>Safe &amp; lit</h3><p>Gated society layout with UPPCL street lighting and solar pole lights along the roads.</p></div>
</div><div class="btns" style="margin-top:32px;justify-content:center"><a class="btn d" href="{P_PROJ}">View project details</a><button class="btn o" data-open="customer">Book a free site visit</button></div></div></section>
</main>
{final_cta()}
{footer()}'''
    h += scripts()
    write("development.html", h)

# ---------------------------------------------------------------- LOCATION
def location():
    t = "Plots near Jewar Airport | Rabupura Location Guide | HVR Infratech"
    d = "Shri Ram Enclave, Rabupura is about 10 km from Jewar (Noida International) Airport and 5 km from the Yamuna Expressway. See distances to Film City, Galgotias University and more."
    fq = FAQS[3:6]
    h = head(t, d, P_LOC, extra_ld=crumbs([("Home", "/"), ("Plots near Jewar Airport", P_LOC)]) + faq_ld(fq))
    h += header(P_LOC)
    h += page_hero("Location guide · Rabupura, Greater Noida", "Plots near <i class=\"gold\">Jewar Airport.</i>",
                   "Shri Ram Enclave at Rabupura is about 10 km from the Jewar (Noida International) Airport site and about 5 km from the Yamuna Expressway. Here is what is around the project.", "Plots near Jewar Airport")
    h += ruler("From the project <i>gate.</i>", "Eight landmarks, measured from Shri Ram Enclave.")
    h += f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="two">
  <div class="rv"><span class="kick">On the map</span><h2 style="margin:16px 0 24px">Shri Ram Enclave <i>on the map.</i></h2><p style="margin-bottom:20px">Rabupura (G.B. Nagar), Greater Noida, Uttar Pradesh, close to the Yamuna Expressway and the Jewar Airport belt.</p>
    <div class="btns"><a class="btn d" href="https://www.google.com/maps?q={GEO[0]},{GEO[1]}&z=17&hl=en" target="_blank" rel="noopener">Open in Google Maps</a><a class="btn o" href="https://www.google.com/maps/dir/?api=1&destination={GEO[0]},{GEO[1]}" target="_blank" rel="noopener">Get directions</a><button class="btn o" type="button" data-share-map>Share map</button><a class="btn o" id="wa-share" href="https://wa.me/?text=Shri%20Ram%20Enclave%2C%20Rabupura%20(HVR%20Infratech)%3A%20https%3A%2F%2Fwww.google.com%2Fmaps%3Fq%3D28.2586583%2C77.61398" target="_blank" rel="noopener">Share on WhatsApp</a></div></div>
  <div class="map rv"><iframe title="Shri Ram Enclave on Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={GEO[0]},{GEO[1]}&z=16&hl=en&output=embed"></iframe></div>
</div></div></section>
<section class="sec dark"><div class="wrap">
  <div class="sh rv"><span class="kick">Around Rabupura</span><h2>What is <i class="gold">nearby.</i></h2></div>
  <div class="cards3">
    <div class="cd rv" style="background:rgba(255,244,226,.06);border-color:rgba(255,244,226,.14)"><span class="n">5 km</span><h3>Roads &amp; expressway</h3><p>The Yamuna Expressway, Jhajhar Road and Bulandshahr Road are each about 5 km from the project, giving Rabupura road access in several directions.</p></div>
    <div class="cd rv" style="background:rgba(255,244,226,.06);border-color:rgba(255,244,226,.14)"><span class="n">10 km</span><h3>Airport belt</h3><p>Jewar Airport (Noida International) is about 10 km away. Rabupura lies in the region where infrastructure investment around the airport is concentrated.</p></div>
    <div class="cd rv" style="background:rgba(255,244,226,.06);border-color:rgba(255,244,226,.14)"><span class="n">4–10 km</span><h3>Education &amp; lifestyle</h3><p>Galgotias University (10 km), Film City (4 km), Yamuna Gaurcity (8 km) and the Buddh International (F1) Circuit are all in the surrounding area.</p></div>
  </div></div></section>
<section class="sec"><div class="wrap"><div class="two">
  <div class="prose rv"><span class="kick">Buying near Jewar</span><h2 style="margin:16px 0 24px">Why buyers look <i>at Rabupura.</i></h2>
    <p>Many buyers are looking at plots near the Jewar Airport belt because of the road network and institutions that are taking shape around it. Rabupura is one such location in Gautam Buddha Nagar, close to the Yamuna Expressway.</p>
    <p>Shri Ram Enclave offers a planned layout with 30 ft and 24 ft roads, plantation, and plot sizes that start at about 58 sq. yd. and go up to 508 sq. yd., with most plots at 100 sq. yd.</p>
    <p>Plot values depend on many factors, and returns are not guaranteed. We recommend visiting the site, checking the documents and comparing options before you decide.</p></div>
  <div class="rv"><span class="kick">Plan your visit</span><h2 style="margin:16px 0 24px">Come <i>see it.</i></h2>
    <div class="cards3" style="grid-template-columns:1fr"><div class="cd"><h3>Book a slot</h3><p>Fill in the short enquiry form and our team will call you to fix a time.</p></div><div class="cd"><h3>Meet us on site</h3><p>Our on-site sales office is at the project. Walk the roads and the layout with our team.</p></div></div>
    <div class="btns" style="margin-top:24px"><button class="btn" data-open="customer">Book a free site visit</button><a class="btn o" href="{P_PROJ}">Project details</a></div></div>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="faq"><div class="sh rv"><span class="kick">Location FAQs</span><h2>Good <i>to know.</i></h2><div class="btns" style="margin-top:24px"><a class="btn o" href="{P_FAQ}">All buyer FAQs</a></div></div><div class="rv">{faq_list(fq)}</div></div></div></section>
</main>
{final_cta()}
{footer()}'''
    h += scripts()
    write("plots-near-jewar-airport.html", h)

# ---------------------------------------------------------------- FAQ
def faqs():
    t = "Rabupura Plot FAQs | Buying Plots near Jewar Airport | HVR Infratech"
    d = "Answers to common questions about buying plots at Shri Ram Enclave, Rabupura: plot sizes, location, documents, registry, loans, site visits and the booking process."
    h = head(t, d, P_FAQ, extra_ld=crumbs([("Home", "/"), ("Rabupura plot FAQs", P_FAQ)]) + faq_ld(FAQS))
    h += header(P_FAQ)
    h += page_hero("Buyer FAQs", "Rabupura plots: <i class=\"gold\">your questions.</i>", "Plot sizes, location, documents, registry and the buying process, answered plainly.", "Rabupura plot FAQs")
    h += f'''<section class="sec"><div class="wrap"><div class="faq"><div class="sh rv"><span class="kick">All questions</span><h2>Everything <i>buyers ask.</i></h2><p>Still have a question? Our team will call you.</p><div class="btns" style="margin-top:24px"><button class="btn" data-open="customer">Talk to our team</button></div></div><div class="rv">{faq_list(FAQS)}</div></div></div></section>
</main>
{final_cta()}
{footer()}'''
    h += scripts()
    write("rabupura-plot-faqs.html", h)

def notfound():
    h = head("Page not found | HVR Infratech", "This page could not be found.", "/404").replace('content="index,follow,max-image-preview:large"', 'content="noindex"')
    h += header("")
    h += f'''<main id="top"><section class="ph-hero" style="min-height:100svh;display:grid;align-items:center"><div class="stars"></div>{sun()}<div class="wrap"><div class="in"><span class="kick" style="display:flex">Error 404</span><h1>This plot <i class="gold">isn’t on the map.</i></h1><p class="lead">The page you are looking for does not exist or has moved.</p><div class="btns"><a class="btn" href="/">Back to home</a><a class="btn g" href="{P_PROJ}">View the project</a></div></div></div></section></main>
{footer()}'''
    h += scripts()
    write("404.html", h)

def sitemap():
    pages = [("/", "1.0", "weekly"), (P_PROJ, "0.9", "weekly"), (P_DEV, "0.8", "weekly"), (P_LOC, "0.8", "monthly"), (P_FAQ, "0.8", "monthly")]
    s = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, pr, cf in pages:
        s += f"  <url>\n    <loc>{SITE}{u if u != '/' else '/'}</loc>\n    <lastmod>2026-12-19</lastmod>\n    <changefreq>{cf}</changefreq>\n    <priority>{pr}</priority>\n  </url>\n"
    write("sitemap.xml", s + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /crm\nDisallow: /api/\n\nSitemap: {SITE}/sitemap.xml\n")

if __name__ == "__main__":
    home(); project(); development(); location(); faqs(); notfound(); sitemap()
    print("built 6 pages + sitemap")
