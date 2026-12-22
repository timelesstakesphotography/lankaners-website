"""Builds site/index.html from menu.json. Run: python3 build.py"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
M = json.loads((ROOT / "menu.json").read_text())
e = html.escape

DIRECTIONS = "https://www.google.com/maps/dir/?api=1&destination=Lankaners%2C+96+Red+Lion+Road%2C+Tolworth%2C+KT6+7QN"
GOOGLE = "https://maps.app.goo.gl/qsv2b8W9oeoky6wn7"
INSTA = "https://www.instagram.com/lankaners"
EMAIL = "lankaners@gmail.com"

SKYLINE = """<svg class="skyline" viewBox="0 0 1200 110" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false">
<g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
<path d="M0 104H1200"/>
<!-- palm -->
<path d="M70 104C72 80 74 62 80 46"/><path d="M80 46c-10-6-22-6-30 0M80 46c-6-10-16-14-26-12M80 46c4-10 14-14 24-12M80 46c10-4 20-2 28 6M80 46c2 8 0 16-6 22"/>
<!-- gopuram -->
<path d="M120 104V92h70v12M126 92l6-12h46l6 12M134 80l5-11h32l5 11M141 69l4-10h20l4 10M147 59l3-9h10l3 9M150 50l5-8 5 8M155 42v-6"/>
<path d="M149 104v-8a6 6 0 0 1 12 0v8"/>
<!-- palm 2 -->
<path d="M222 104c2-18 3-32 8-44"/><path d="M230 60c-8-5-17-5-24 0M230 60c-4-8-12-11-20-9M230 60c3-8 11-11 19-9M230 60c8-3 15-1 21 5"/>
<!-- house -->
<path d="M250 104V82h70v22M244 84l20-14h42l20 14M262 104V92h12v12M290 90h14v8h-14z"/>
<!-- birds -->
<path d="M420 40q5-5 10 0q5-5 10 0M470 28q4-4 8 0q4-4 8 0"/>
<!-- big ben -->
<path d="M560 104V44h26v60M556 44h34M562 44l11-20 11 20M573 24V12M566 52h14v14h-14z"/><circle cx="573" cy="59" r="4"/><path d="M560 78h26M560 90h26"/>
<!-- london eye -->
<circle cx="680" cy="56" r="40"/><circle cx="680" cy="56" r="4"/>
<path d="M680 16v80M640 56h80M652 28l56 56M708 28l-56 56M666 104l14-48 14 48"/>
<!-- shard -->
<path d="M780 104l22-96 22 96M802 8v96M791 56h22"/>
<!-- palm 3 + gopuram 2 -->
<path d="M900 104c2-20 4-36 10-50"/><path d="M910 54c-9-5-19-5-27 0M910 54c-5-9-14-12-23-10M910 54c3-9 12-12 21-10M910 54c9-3 17-1 23 5"/>
<path d="M960 104V94h56v10M965 94l5-10h36l5 10M972 84l4-9h24l4 9M978 75l3-8h14l3 8M983 67l5-7 5 7M988 60v-5"/>
<path d="M1060 104V86h60v18M1054 88l18-12h36l18 12M1082 104v-10h12v10"/>
</g></svg>"""

LEAF = """<svg class="leaf {cls}" viewBox="0 0 200 400" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="2">
<path d="M100 390C20 300 10 140 100 10c90 130 80 290 0 380z"/><path d="M100 390V30"/>
<path d="M100 120 60 90M100 120l40-30M100 200 50 160M100 200l50-40M100 280 56 245M100 280l44-35"/></g></svg>"""

DIVIDER = '<div class="divider" role="presentation"><span></span><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0l2.5 7.5L20 10l-7.5 2.5L10 20l-2.5-7.5L0 10l7.5-2.5z"/></svg><span></span></div>'

def price_cell(p):
    if p:
        return f'<span class="price">{e(p)}</span>'
    return ""

def row(item):
    name, price = item[0], item[1]
    sub = item[2] if len(item) > 2 else None
    veg = len(item) > 3 and item[3] == "v"
    vtag = ' <abbr class="v" title="Marked (v) on our menu">v</abbr>' if veg else ""
    subl = f'<span class="sub">{e(sub)}</span>' if sub else ""
    return (f'<li class="row" data-confirmed="{"yes" if price else "no"}"><span class="name">{e(name)}{vtag}{subl}</span>'
            + (f'<span class="dots" aria-hidden="true"></span>{price_cell(price)}' if price else "") + '</li>')

def section(s):
    out = [f'<section class="menu-sec" id="m-{s["id"]}" aria-labelledby="h-{s["id"]}">',
           f'<h3 class="tab" id="h-{s["id"]}">{e(s["title"])}</h3>']
    if s.get("note"):
        out.append(f'<p class="note">{e(s["note"])}</p>')
    for g in s["groups"]:
        if g.get("title"):
            out.append(f'<h4>{e(g["title"])}</h4>')
        out.append('<ul class="rows">' + "".join(row(i) for i in g["items"]) + "</ul>")
    out.append("</section>")
    return "\n".join(out)

secs = {s["id"]: s for s in M["sections"]}
B, R = M["box"], M["riceSet"]

box_html = f"""
<section class="menu-sec box" id="m-box" aria-labelledby="h-box">
  <h3 class="tab" id="h-box">Lankaners Box</h3>
  <p class="from">Starts from <strong>{e(B["from"])}</strong> <span class="sticker">Add egg £1<br><small>fried or boiled</small></span></p>
  <ol class="steps">
    <li><span class="n">1</span><h4>Choose a base</h4><div class="bases">{"".join(f'<span>{e(b)}</span>' for b in B["bases"])}</div></li>
    <li><span class="n">2</span><h4>Choose a main</h4><ul class="rows two">{"".join(row(i) for i in B["mains"])}</ul></li>
    <li><span class="n">3</span><h4>Choose a sauce</h4><p class="tags">{"".join(f'<span>{e(x)}</span>' for x in B["sauces"])}</p></li>
    <li><span class="n">4</span><h4>Sides &amp; toppings</h4><p class="tags">{"".join(f'<span>{e(x)}</span>' for x in B["toppings"])}</p></li>
  </ol>
</section>"""

rice_html = f"""
<section class="menu-sec" id="m-riceset" aria-labelledby="h-riceset">
  <h3 class="tab" id="h-riceset">Rice Set Meal</h3>
  <p class="from">From <strong>{e(R["from"])}</strong> · Rice, one choice of meat and three veg. <span class="sticker inline">Add egg £1</span></p>
  <div class="cols">
    <div><h4>Meat</h4><ul class="rows">{"".join(row(i) for i in R["meat"])}</ul></div>
    <div><h4>Veg (pick three)</h4><ul class="plain">{"".join(f'<li>{e(v)}</li>' for v in R["veg"])}</ul></div>
  </div>
</section>"""

weekly_html = "".join(
    f'<article class="card special"><p class="label">{e(d)}</p><h3>{e(n)}</h3><p class="big">{e(p)}</p></article>'
    for d, n, p in M["weekly"])
student_rows = "".join(row(i) for i in M["student"])

chips = [("box", "Box"), ("starters", "Starters"), ("specials", "Specials"), ("mains", "Mains"),
         ("curries", "Curries"), ("riceset", "Rice Set"), ("breads", "Rice & Breads"),
         ("weekly", "Weekly"), ("student", "Student Box"), ("drinks", "Drinks"), ("desserts", "Desserts")]
chip_html = "".join(f'<a href="#m-{i}" data-target="m-{i}">{e(t)}</a>' for i, t in chips)

hours = [("Monday", "11:00", "21:00"), ("Tuesday", "11:00", "21:00"), ("Wednesday", "11:00", "21:00"),
         ("Thursday", "11:00", "21:00"), ("Friday", "11:00", "22:00"), ("Saturday", "11:00", "22:00"),
         ("Sunday", "11:00", "22:00")]
hours_rows = "".join(f'<tr data-day="{i}"><th scope="row">{d}</th><td>{o} to {c}</td></tr>' for i, (d, o, c) in enumerate(hours))

PHOTO = lambda label: f'<div class="photo-slot" role="img" aria-label="Photo coming soon: {e(label)}"><span>Photo</span><strong>{e(label)}</strong><em>coming soon</em></div>'

page = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Lankaners | Sri Lankan Street Food in Tolworth</title>
<meta name="description" content="Sri Lankan street food in Tolworth. Kothu, biryani, short eats and build-your-own boxes from £7. Takeaway at 96 Red Lion Road, open 7 days.">
<meta name="robots" content="noindex, nofollow"><!-- TEMP DRAFT: remove when it moves to the real domain -->
<meta name="theme-color" content="#0B3326">
<meta property="og:title" content="Lankaners | Sri Lanka's Soul. London's Flavours.">
<meta property="og:description" content="Sri Lankan street food on Red Lion Road, Tolworth. Open 7 days.">
<meta property="og:type" content="restaurant">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='29' fill='%230B3326' stroke='%23C9A24A' stroke-width='4'/%3E%3Ctext x='32' y='42' text-anchor='middle' font-family='Georgia' font-weight='700' font-size='30' fill='%23F4EAD5'%3EL%3C/text%3E%3C/svg%3E">
<script type="application/ld+json">{json.dumps({
  "@context": "https://schema.org", "@type": "Restaurant", "name": "Lankaners",
  "servesCuisine": "Sri Lankan", "priceRange": "£", "email": EMAIL,
  "address": {"@type": "PostalAddress", "streetAddress": "96 Red Lion Road", "addressLocality": "Tolworth, Surbiton", "postalCode": "KT6 7QN", "addressCountry": "GB"},
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday"], "opens": "11:00", "closes": "21:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday","Saturday","Sunday"], "opens": "11:00", "closes": "22:00"}],
  "sameAs": [INSTA], "hasMenu": "#menu"})}</script>
</head>
<body>
<a class="skip" href="#menu">Skip to menu</a>

<header class="top">
  <div class="wrap top-in">
    <a class="pill" href="#top">LANKANERS</a>
    <nav aria-label="Main"><a href="#menu">Menu</a><a href="#visit">Visit</a><a href="#catering">Catering</a>
      <a class="btn btn-gold sm" href="{DIRECTIONS}" rel="noopener" target="_blank">Directions</a></nav>
    <span class="place">Tolworth</span>
  </div>
</header>

<main id="top">
<section class="hero">
  {LEAF.format(cls="leaf-r")}
  <div class="wrap hero-in">
    <p class="eyebrow">New in Tolworth · Open 7 days</p>
    <div class="logo" role="img" aria-label="Lankaners logo: Sri Lanka's Soul. London's Flavours.">
      <span class="logo-word">LANKANERS</span><span class="logo-rule"></span><span class="logo-tag">Sri Lanka's Soul. London's Flavours.</span>
    </div>
    <h1>Sri Lankan street food, <em>packed into a proper box.</em></h1>
    <p class="lede">Kothu off the griddle, short eats from the counter and curries made fresh. Takeaway on Red Lion Road.</p>
    <p class="today" id="today" hidden></p>
    <div class="ctas">
      <a class="btn btn-gold" href="#menu">See the menu</a>
      <a class="btn btn-line" href="{DIRECTIONS}" rel="noopener" target="_blank">Get directions</a>
      <!-- DELIVERY: add Deliveroo / Uber Eats buttons here once the links are confirmed -->
    </div>
  </div>
  {SKYLINE}
</section>

<section class="quick wrap" aria-label="At a glance">
  <div><p class="label">Short eats</p><p class="big">from 50p</p></div>
  <div><p class="label">Lankaners Box</p><p class="big">from £7</p></div>
  <div><p class="label">Google rating</p><p class="big">4.7<span aria-hidden="true">★</span><span class="sr"> out of 5</span></p></div>
</section>

<section class="menu" id="menu" aria-labelledby="menu-h">
  <div class="wrap">
    <p class="label center">The menu</p>
    <h2 id="menu-h" class="center">What's cooking</h2>
    {DIVIDER}
    <p class="note center">Prices from our menu boards, December 2026. Prices may change, so check at the counter.</p>
  </div>
  <nav class="chips" aria-label="Menu sections"><div class="chips-in">{chip_html}</div></nav>
  <div class="wrap menu-grid">
    {box_html}
    {section(secs["starters"])}
    {section(secs["specials"])}
    {section(secs["mains"])}
    {section(secs["curries"])}
    {rice_html}
    {section(secs["breads"])}
    <section class="menu-sec weekly" id="m-weekly" aria-labelledby="h-weekly">
      {LEAF.format(cls="leaf-l")}
      <h3 class="tab" id="h-weekly">Weekly Specials</h3>
      <div class="specials">{weekly_html}</div>
    </section>
    <section class="menu-sec" id="m-student" aria-labelledby="h-student">
      <h3 class="tab" id="h-student">Student Box</h3>
      <p class="from">Every day. Seasoned rice or fries served with:</p>
      <ul class="rows">{student_rows}</ul>
    </section>
    {section(secs["drinks"])}
    {section(secs["desserts"])}
  </div>
  <p class="wrap note center allergy">Allergies or dietary needs? Please ask us before you order. <abbr class="v" title="Marked (v) on our menu">v</abbr> as marked on our menu boards.</p>
</section>

<section class="story" id="story" aria-labelledby="story-h">
  <div class="wrap story-in">
    <div>
      <p class="label">Our story</p>
      <h2 id="story-h">Same corner. <em>New soul.</em></h2>
      <p>Lankaners opened on 19 December 2026 on the old chip-shop corner of Red Lion Road. We kept the fish and chips, gave them a Jaffna twist, and brought Sri Lankan street food in alongside: kothu, biryani, rolls and patties, and boxes built your way.</p>
      <p>Our first customers keep mentioning the warm welcome and the generous portions. Come and say hello.</p>
    </div>
    {PHOTO("the team at the counter")}
  </div>
</section>

<section class="reviews" aria-labelledby="rev-h">
  <div class="wrap center">
    <p class="label">What Tolworth says</p>
    <h2 id="rev-h" class="rating">4.7<span aria-hidden="true">★</span><span class="sr"> out of 5</span></h2>
    <p>on Google, from our first 12 reviews (December 2026)</p>
    <ul class="themes"><li>Friendly, welcoming team</li><li>Generous portions</li><li>Great value</li></ul>
    <div class="ctas center"><a class="btn btn-line" href="{GOOGLE}" rel="noopener" target="_blank">Read our Google reviews</a></div>
    <p class="note">Visited already? A Google review helps a new local more than you know.</p>
  </div>
</section>

<section class="visit" id="visit" aria-labelledby="visit-h">
  <div class="wrap visit-in">
    <div>
      <p class="label">Visit us</p>
      <h2 id="visit-h">96 Red Lion Road</h2>
      <p class="addr">Tolworth, Surbiton KT6 7QN</p>
      <table class="hours"><caption class="sr">Opening hours</caption><tbody>{hours_rows}</tbody></table>
      <p class="note">Christmas and New Year hours may change. Check <a href="{INSTA}" rel="noopener" target="_blank">our Instagram</a> before you travel.</p>
      <p class="note">Order at the counter and take it away.</p>
      <div class="ctas"><a class="btn btn-gold" href="{DIRECTIONS}" rel="noopener" target="_blank">Get directions</a></div>
    </div>
    <div class="map" id="map">
      <button type="button" class="map-btn" id="map-btn">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>
        <span>Tap to load the map</span><small>Loads Google Maps</small>
      </button>
    </div>
  </div>
</section>

<section class="catering" id="catering" aria-labelledby="cat-h">
  <div class="wrap card cat-in">
    <div>
      <p class="label">Party catering</p>
      <h2 id="cat-h">Feeding a crowd?</h2>
      <p>Birthdays, family gatherings and office lunches. Tell us the date and how many you're feeding, and we'll come back to you.</p>
    </div>
    <a class="btn btn-gold" href="mailto:{EMAIL}?subject=Catering%20enquiry">Email {EMAIL}</a>
  </div>
</section>
</main>

<footer class="foot">
  {SKYLINE}
  <div class="wrap foot-in">
    <p class="pill">LANKANERS</p>
    <p class="tagline">Sri Lanka's Soul. London's Flavours.</p>
    <p><a href="{INSTA}" rel="noopener" target="_blank">Instagram @lankaners</a> · <a href="https://linktr.ee/lankaners" rel="noopener" target="_blank">Linktree</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p>96 Red Lion Road, Tolworth, Surbiton KT6 7QN</p>
    <p class="small">Prices may change, please check at the counter. © 2026 Lankaners</p>
  </div>
</footer>

<nav class="actionbar" aria-label="Quick actions">
  <a href="{DIRECTIONS}" rel="noopener" target="_blank"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>Directions</a>
  <a href="#menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v2H4zm0 6h16v2H4zm0 6h10v2H4z"/></svg>Menu</a>
  <a href="{INSTA}" rel="noopener" target="_blank"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.5 5.8a1 1 0 1 1 0 2 1 1 0 0 1 0-2z"/></svg>Instagram</a>
  <!-- DELIVERY: swap Instagram for an Order button once delivery links are confirmed -->
</nav>
<script src="app.js" defer></script>
</body>
</html>
"""

out = ROOT / "docs"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(page)
print("wrote", out / "index.html", len(page), "bytes")
