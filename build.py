#!/usr/bin/env python3
"""Static site generator for Cyrus Steakhouse & Bar. Run: python3 build.py"""
import os
import json
from html import escape
from menu_data import FOOD, DRINKS, NOTE
from events_data import EVENTS, VENUE, ADDRESS, VENUE_NAME, VENUE_PHONE, VENUE_TEL
from icons import svg as icon_svg

ROOT = os.path.dirname(os.path.abspath(__file__))
PHONE = "(918) 622-4000"
TEL = "tel:+19186224000"
PHONE_EXT = "(918) 622-4000 Ext. 7143"
TEL_EXT = "tel:+19186224000,7143"
PHONES = f'<a href="{TEL_EXT}">{PHONE_EXT}</a>'
ADDR1 = "3332 South 79th East Avenue"
ADDR2 = "Tulsa, OK, 74145"
RES = "index.html#reservations-section"
DIRECTIONS = "https://goo.gl/maps/1gngZWDQNXr"
FACEBOOK = "https://www.facebook.com/profile.php?id=1738184636271248&ref=br_rs"
TWITTER = "https://twitter.com/CyrusSteakhouse"
MAP = ("https://www.google.com/maps?sll=36.114981,-95.892804&q=3332+South+79th+East+Avenue+"
       "Tulsa,+OK,+74145,+United+States&z=15&output=embed")

NAV = [("Home", "index.html#home-section"), ("Restaurant", "index.html#restaurant-section"),
       ("Menu", "food.html"), ("Events", "events.html"), ("Banquets", "banquets.html"),
       ("Gallery", "gallery.html"),
       ("Contact Us", "contact.html")]

SLIDES = [
    ("hero-dining", "The Dining Room", "Riveted steel, reclaimed wood & a warm fireplace", "Interior"),
    ("hangar-steak", "Aged & Grilled", "Premium beef, cooked to maximize flavor", "Steaks"),
    ("bar", "The Bar", "Classic cocktails, craft & local beer", "Bar"),
    ("shrimp", "Smoked Shrimp Cocktail", "Horseradish tomato sauce", "Firsts"),
    ("lounge", "The Lounge", "Tufted leather & a quiet corner", "Interior"),
    ("heirloom", "Heirloom Tomatoes", "Burrata cheese, balsamic glaze", "Greens"),
    ("private-dining", "Private Dining", "Celebrations, large & small", "Events"),
    ("farm-chicken", "Farm Chicken", "Warm potato salad, black truffle reduction", "Entrées"),
]

GALLERY = [  # file, alt, category, w, h
    ("hero-dining", "Dining room with riveted steel fireplace wall and longhorn skull", "interiors", 1800, 1201),
    ("hangar-steak", "Sliced grilled steak with rosemary and roasted garlic", "food", 1400, 934),
    ("bar", "Bar with leather stools and shelves of spirits", "interiors", 1400, 933),
    ("shrimp", "Chilled shrimp with horseradish tomato sauce and lemon", "food", 1400, 934),
    ("chef", "Chef standing in front of a beef cuts wall mural", "team", 750, 500),
    ("lounge", "Lounge with tufted leather banquette and pendant lights", "interiors", 750, 500),
    ("heirloom", "Heirloom tomatoes with burrata and basil", "food", 1400, 934),
    ("dining-fireplace", "Dining room and fireplace wall", "interiors", 750, 500),
    ("farm-chicken", "Farm chicken with mushrooms and warm potato salad", "food", 750, 1125),
    ("short-rib-close", "Crispy onions over braised meat and potatoes", "food", 1400, 934),
    ("private-dining", "Private dining table beneath the longhorn wall", "interiors", 750, 500),
    ("meat-cheese", "Cured ham, artisan cheeses and whole grain mustard", "food", 1400, 934),
    ("booths", "High-back leather booths with wall sconces", "interiors", 500, 333),
    ("short-rib", "Plate topped with crispy fried onions", "food", 750, 500),
    ("dining-windows", "Main dining room with stone columns and windows", "interiors", 500, 333),
    ("heirloom-small", "Heirloom tomato salad on an oval plate", "food", 500, 333),
    ("dining-mural", "Dining room with vintage Route 66 gas station mural", "interiors", 750, 500),
    ("pork-chop", "Cheshire pork chop with mustard cream and fingerling potatoes", "food", 750, 500),
    ("bar-marble", "Bar with black marble counter and leather stools", "interiors", 750, 500),
    ("ribeye", "Grilled ribeye with rosemary and roasted garlic", "food", 750, 1125),
    ("lounge-fireplace", "Lounge seating by the stone fireplace", "interiors", 750, 500),
    ("shrimp-top", "Chilled shrimp cocktail with lemon and chives", "food", 500, 333),
    ("private-mural", "Long private dining table beside the mural wall", "interiors", 500, 333),
    ("rock-shrimp", "Crispy rock shrimp with cherry pepper aioli", "food", 750, 500),
    ("meat-cheese-board", "Meat and cheese board with olives and pickles", "food", 500, 333),
]

FAQS = [
    ("What are your hours?",
     "Our restaurant is open daily from 5p–10p. Room service is available 5p–11p, and the bar is open 5p–11p."),
    ("Do I need a reservation?",
     "Reservations are required for parties of 6 or more. For smaller groups they are recommended. Reserve online with the reservation form on our home page, or call (918) 622-4000 Ext. 7143 from 5p–10p daily."),
    ("Where are you located?",
     "We are at 3332 South 79th East Avenue, Tulsa, OK, 74145. Tap “Get directions” in the Visit section for a map."),
    ("Can you accommodate dietary preferences or food allergies?",
     "Yes. Please let us know of any dietary preferences or food allergies when you order, and ask your server for vegetarian options."),
    ("How can I prepare my steak?",
     "Choose from 9 preparation additions: Oscar, Shrimp, Lobster, Bleu Cheese Crust, Garlic Horseradish Crust, Bacon Peppercorn Crust, Bearnaise, Chimichurri and Truffle Butter."),
    ("What is on the drinks menu?",
     "Classic cocktails made with premium spirits, a large selection of craft and local beers on draft and in bottles, and a variety of unique wines by the glass and bottle."),
]

IC = {  # inline icons
    "phone": '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 00-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 119.5 9 2.5 2.5 0 0112 11.5z"/></svg>',
    "clock": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1010 10A10 10 0 0012 2zm4.2 14.2L11 13V7h1.5v5.2l4.5 2.7z"/></svg>',
    "fb": '<svg viewBox="0 0 24 24"><path d="M13.5 21v-7.5h2.5l.5-3h-3V8.6c0-.9.3-1.5 1.6-1.5h1.5V4.2c-.3 0-1.2-.1-2.200-.1-2.200 0-3.700 1.300-3.700 3.800v2.600H8v3h2.500V21z"/></svg>',
    "x": '<svg viewBox="0 0 24 24"><path d="M18.200 2.500h3.100l-6.800 7.700 8 10.600h-6.300l-4.900-6.400-5.600 6.400H2.600l7.300-8.300L2.300 2.500h6.400l4.400 5.900zm-1.100 16.500h1.700L7.500 4.300H5.700z"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24"><path d="M5 12h14m-6-6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#120e0b">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="images/hero-dining.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400&display=swap">
<link rel="stylesheet" href="css/style.css">
<link rel="icon" href="images/logo.webp" type="image/webp">
</head>
<body class="{body}">
<div class="preloader" aria-hidden="true"><img src="images/logo.webp" alt="" width="180" height="93"></div>
<div class="progress" aria-hidden="true"></div>
"""


def header(active):
    items = ""
    for label, href in NAV:
        cls = ' class="active"' if label == active else ""
        if label == "Menu":
            items += (f'<li class="has-sub"><a href="{href}"{cls}>{label}<i class="caret"></i></a><ul class="sub">'
                      f'<li><a href="food.html">{icon_svg("chef")}<span><b>Food Menu</b><small>Firsts · Steaks · Entrées · Sides</small></span></a></li>'
                      f'<li><a href="drinks.html">{icon_svg("martini")}<span><b>Drinks Menu</b><small>Cocktails · Beer · Wine</small></span></a></li></ul></li>')
        else:
            items += f'<li><a href="{href}"{cls}>{label}</a></li>'
    return f"""<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a class="brand" href="index.html#home-section" aria-label="Cyrus Steakhouse &amp; Bar — Home"><img src="images/logo.webp" alt="Cyrus Steakhouse Tulsa" width="120" height="62"></a>
    <nav aria-label="Main"><ul class="menu" id="menu">{items}<li class="menu-cta"><a class="btn btn-sm" href="{RES}">Reserve a Table</a></li></ul></nav>
    <button class="burger" id="burger" aria-label="Toggle menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
  </div>
</header>
"""


def footer():
    return f"""<footer class="footer">
  <div class="wrap foot-grid">
    <div class="foot-brand"><img src="images/logo.webp" alt="Cyrus Steakhouse Tulsa" width="170" height="88" decoding="async">
      <p>Locally Sourced × Crafted with Love</p></div>
    <div><h4>Visit</h4><address>Cyrus Steakhouse &amp; Bar<br>{ADDR1}<br>{ADDR2}<br>United States<br><a href="{TEL_EXT}">{PHONE_EXT}</a></address>
      <a class="text-link" href="{DIRECTIONS}" target="_blank" rel="noopener">Get Directions {IC['arrow']}</a></div>
    <div><h4>Explore</h4><ul class="foot-links"><li><a href="food.html">Food Menu</a></li><li><a href="drinks.html">Drinks Menu</a></li><li><a href="events.html">Events</a></li><li><a href="banquets.html">Banquets</a></li><li><a href="gallery.html">Gallery</a></li><li><a href="contact.html">Contact Us</a></li><li><a href="{RES}">Reservations</a></li></ul></div>
    <div><h4>Hours</h4><ul class="foot-hours"><li><span>Restaurant</span>5p–10p</li><li><span>Room Service</span>5p–11p</li><li><span>Bar</span>5p–11p</li></ul>
      <div class="social"><a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{IC['fb']}</a><a href="{TWITTER}" target="_blank" rel="noopener" aria-label="Twitter / X">{IC['x']}</a></div></div>
  </div>
  <div class="foot-bar"><div class="wrap"><span>© <span id="year">2026</span> Cyrus Steakhouse &amp; Bar. All rights reserved.</span><span>{ADDR1}, {ADDR2}</span></div></div>
</footer>
<a href="#" class="to-top" id="toTop" aria-label="Back to top">{IC['arrow']}</a>
<script src="js/main.js" defer></script>
</body>
</html>
"""


def item(it):
    price, name, desc = it
    d = f'<p class="mi-desc">{escape(desc)}</p>' if desc else ""
    return (f'<li class="mi reveal"><div class="mi-top"><span class="mi-name">{escape(name)}</span>'
            f'<span class="mi-dots"></span><span class="mi-price">{escape(price)}</span></div>{d}</li>')


def items(lst):
    return "".join(item(i) for i in lst)


def head(title, desc, body="", extra=""):
    return HEAD.format(title=title, desc=desc, body=body).replace("</head>", extra + "</head>", 1)


def deco(*specs):
    """specs: (icon, css-position-style)"""
    return '<div class="deco" aria-hidden="true">' + "".join(
        f'<span style="{st}">{icon_svg(n, sw=0.6)}</span>' for n, st in specs) + '</div>'


def section_head(eyebrow, title, light=False, center=True):
    return (f'<div class="sec-head{" center" if center else ""}{" on-dark" if light else ""} reveal">'
            f'<span class="eyebrow">{eyebrow}</span><h2>{title}</h2><span class="orn"><i></i></span></div>')


def page_hero(eyebrow, title, img, sub=""):
    return f"""<section class="page-hero" style="--bg:url(../images/{img}.webp)">
  <div class="ph-bg" data-speed="0.25"></div>
  <div class="wrap ph-in"><span class="eyebrow">{eyebrow}</span><h1>{title}</h1>{f'<p>{sub}</p>' if sub else ''}
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b>{eyebrow}</b></nav></div>
</section>
"""


# ───────────────────────── HOME ─────────────────────────
def home():
    marquee_txt = "".join(
        f"<span>{t}</span><i>✦</i>" for t in
        ["Locally Sourced × Crafted with Love", "Premium Aged Beef", "Farm-Fresh Sides", "Classic Cocktails",
         "Craft &amp; Local Beer", "Tulsa’s Mother Road Spirit"] * 2)

    slides = "".join(
        f'<figure class="slide" data-i="{i}"><img src="images/{f}.webp" alt="{escape(t)}" decoding="async" draggable="false">'
        f'<figcaption><small>{c}</small><b>{escape(t)}</b><span>{escape(s)}</span></figcaption></figure>'
        for i, (f, t, s, c) in enumerate(SLIDES))

    faq_html = "".join(
        f'<div class="faq-item reveal" data-delay="{k*70}"><button class="faq-q" aria-expanded="false" aria-controls="fa{k}" id="fq{k}"><span>{escape(q)}</span><i></i></button>'
        f'<div class="faq-a" id="fa{k}" role="region" aria-labelledby="fq{k}"><div><p>{escape(a)}</p></div></div></div>'
        for k, (q, a) in enumerate(FAQS))
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}, ensure_ascii=False).replace("</", "<\\/")

    gal = [("hangar-steak", "Aged &amp; grilled", "g-a"), ("bar", "The bar", "g-b"), ("rock-shrimp", "Crispy rock shrimp", "g-c"),
           ("ribeye", "Ribeye", "g-d"), ("lounge-fireplace", "The lounge", "g-e"), ("dining-mural", "Dining room", "g-f")]
    gal_html = "".join(
        f'<a class="gp {c} tilt" href="gallery.html"><img src="images/{f}.webp" alt="{t}" decoding="async">'
        f'<span class="gp-cap"><b>{t}</b><i>+</i></span></a>' for k, (f, t, c) in enumerate(gal))

    return head("Cyrus Steakhouse & Bar | Tulsa, Oklahoma",
                "Exceptional food and drink, excellent service, casually elegant. Premium aged steaks, craft cocktails and local favorites in Tulsa, OK.",
                "home", '<link rel="preload" as="image" href="images/hero-dining.webp">') + header("Home") + f"""
<main>
<!-- HERO -->
<section class="hero" id="home-section">
  <div class="hero-slides" aria-hidden="true"><i style="--img:url(../images/hero-dining.webp)"></i><i style="--img:url(../images/bar.webp)"></i><i style="--img:url(../images/hangar-steak.webp)"></i></div><div class="hero-shade"></div>
  <span class="ember e1"></span><span class="ember e2"></span><span class="ember e3"></span><span class="ember e4"></span><span class="ember e5"></span>
  <div class="wrap hero-in">
    <img class="hero-logo" src="images/logo.webp" alt="Cyrus Steakhouse Tulsa" width="260" height="134" fetchpriority="high">
    <p class="hero-kicker"><span></span>Steakhouse &amp; Bar · Tulsa, Oklahoma<span></span></p>
    <h1 class="hero-title"><span class="line"><em>unique</em> culinary</span><span class="line">experience</span></h1>
    <div class="hero-btns"><a class="btn" href="{RES}">Reserve a Table</a><a class="btn btn-ghost" href="food.html">View Our Menu</a></div>
  </div>
  <a class="scroll-cue" href="#restaurant-section" aria-label="Scroll down"><span></span></a>
</section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee_txt}</div></div>

<!-- RESTAURANT -->
<section class="sec light pattern-diamond" id="restaurant-section">
    <div class="wrap about">
    <div class="about-media">
      <div class="frame f1"><img src="images/dining-fireplace.webp" alt="Cyrus dining room with fireplace" width="750" height="500" decoding="async"></div>
      <div class="frame f2"><img src="images/farm-chicken.webp" alt="Farm chicken with mushrooms and warm potato salad" width="750" height="1125" decoding="async"></div>
      <div class="badge-spin" aria-hidden="true"><svg viewBox="0 0 120 120"><defs><path id="c" d="M60,60 m-44,0 a44,44 0 1,1 88,0 a44,44 0 1,1 -88,0"/></defs><text><textPath href="#c">Locally Sourced · Crafted with Love · </textPath></text></svg><b>✦</b></div>
    </div>
    <div class="about-text">
      <div class="sec-head reveal"><span class="eyebrow">The Restaurant</span><h2>A Tulsa-centric food experience</h2><span class="orn"><i></i></span></div>
      <p class="lead reveal">Exceptional food and drink — excellent service, all in a casually elegant setting. Your culinary adventure awaits!</p>
      <p class="reveal">From an intimate dinner for 2 or a special celebration for a group, you can enjoy a Tulsa-centric food experience that embraces the spirit of the “Mother Road”.</p>
      <p class="reveal">Our carefully curated menu features the finest premium beef, aged and prepared to maximize flavor and tenderness. Choose the way we prepare your steak…perhaps with a savory Garlic Horseradish Crust or a rich, elegant Truffle Butter. We offer 9 delicious, imaginative preparation additions, including Oscar, Lobster and a Bacon Peppercorn Crust. The possibilities are endless!</p>
      <p class="reveal">While our steaks are the centerpiece of the menu, you will also find outstanding alternate options, including local favorites such as Farm Chicken, Braised Short Rib and Cheshire Pork Chop. Add a selection or two from our family style sides to enhance your meal. Choose farm-fresh vegetables from the local area, prepared specifically to enhance our steaks, a 1lb Baked Potato or a creamy smoked Gouda Mac &amp; Cheese. Order a few and be prepared to share!</p>
      <p class="reveal">An exceptional meal includes your favorite libation, and we offer a variety of classic cocktails made with premium spirits, a large selection of craft and local beers, as well as a variety of unique, interesting wines.</p>
    </div>
  </div>
  <div class="wrap vst reveal">
    <div class="vst-photo">
      <img src="images/bar.webp" alt="The bar at Cyrus Steakhouse" decoding="async">
      <div class="vst-over"><small>Plan Your Visit</small><h3>Come Hungry,<br><em>Leave Happy</em></h3><p class="open-now" id="openNow" hidden></p></div>
    </div>
    <div class="vst-list">
      <div class="v-row"><span class="v-ico">{IC['phone']}</span><div class="v-txt"><small>Call Us</small><a href="{TEL_EXT}">{PHONE_EXT}</a></div><a class="v-btn" href="{TEL_EXT}" aria-label="Call now">{IC['arrow']}</a></div>
      <div class="v-row"><span class="v-ico">{IC['pin']}</span><div class="v-txt"><small>Find Us</small><address>{ADDR1}<br>{ADDR2}</address></div><a class="v-btn" href="{DIRECTIONS}" target="_blank" rel="noopener" aria-label="Get directions">{IC['arrow']}</a></div>
      <div class="v-row v-hours"><span class="v-ico">{IC['clock']}</span><div class="v-txt"><small>Hours · Daily</small>
        <div class="hrs"><div><b>5p–10p</b><span>Restaurant</span></div><div><b>5p–11p</b><span>Room Service</span></div><div><b>5p–11p</b><span>Bar</span></div></div></div></div>
    </div>
  </div>
</section>

<!-- SLIDER -->
<section class="sec dark slider-sec" id="slider-section">
  <div class="wrap">{section_head("Inside Cyrus", "Taste the <em>atmosphere</em>", light=True)}</div>
  <div class="vslider" id="vslider" aria-roledescription="carousel" aria-label="Photo slider">
    <div class="vtrack">{slides}</div>
    <div class="vctrl wrap">
      <button class="vbtn" id="vprev" aria-label="Previous slide">{IC['arrow']}</button>
      <div class="vmeta"><span id="vcur">01</span><div class="vbar"><i id="vprog"></i></div><span id="vtot">{len(SLIDES):02d}</span></div>
      <button class="vbtn" id="vnext" aria-label="Next slide">{IC['arrow']}</button>
    </div>
  </div>
</section>

<!-- GALLERY -->
<section class="sec light gal-sec" id="gallery-section">
  <div class="wrap">{section_head("Gallery", "Moments at <em>Cyrus</em>")}
    <div class="gal-grid">{gal_html}</div>
    <div class="center reveal"><a class="btn btn-dark" href="gallery.html">View Gallery {IC['arrow']}</a></div>
  </div>
</section>

{events_home()}{reservation_section()}
</main>
""" + footer()


# ───────────────────────── MENU PAGES (food / drinks) ─────────────────────────
def menu_pages(kind):
    drink = kind == "drinks"
    cats = DRINKS if drink else FOOD

    def block(cat):
        k, n, sub, l = cat
        ul = f'<ul class="menu-list{" dark-list" if drink else ""} cols">{items(l)}</ul>'
        return (f'<section class="mcat" id="{k}"><div class="mcat-head reveal"><h2>{n}</h2>'
                f'{f"<span>{sub}</span>" if sub else ""}</div>{ul}</section>')

    switch = (f'<a class="sw{"" if drink else " on"}" href="food.html">{icon_svg("steak")}Food</a>'
              f'<a class="sw{" on" if drink else ""}" href="drinks.html">{icon_svg("martini")}Drinks</a><span class="sep"></span>')
    chips = switch + "".join(f'<a href="#{k}" data-spy="{k}">{n}</a>' for k, n, *_ in cats)
    if drink:
        title, desc = "Drinks Menu | Cyrus Steakhouse & Bar, Tulsa", "Cocktails, draft and bottled beer, and wine at Cyrus Steakhouse & Bar in Tulsa."
        hero = page_hero("Drinks Menu", "Drinks <em>Menu</em>", "bar", "Classic cocktails, craft &amp; local beer, unique wines")
        deco_html = deco(("bottle", "left:-20px;top:80px;--r:-8deg"), ("wine", "right:-10px;top:30%;--r:10deg"),
                         )
        body = (f'<section class="sec dark menu-page">{deco_html}<div class="wrap narrow">'
                f'<div class="group-title on-dark reveal"><span>Drinks</span></div>{"".join(block(c) for c in cats)}</div></section>')
    else:
        title, desc = "Food Menu | Cyrus Steakhouse & Bar, Tulsa", "Firsts, soups & greens, steaks, entrées and sides at Cyrus Steakhouse & Bar in Tulsa."
        hero = page_hero("Food Menu", "Food <em>Menu</em>", "hangar-steak", "Premium aged beef, local favorites &amp; family style sides")
        deco_html = deco(("steak", "right:-40px;top:90px;--r:-10deg"), ("fork", "left:-10px;top:40%;--r:14deg"),
                         )
        body = (f'<section class="sec light menu-page">{deco_html}<div class="wrap narrow">'
                f'<div class="group-title reveal"><span>Food</span></div>{"".join(block(c) for c in cats)}'
                f'<p class="note reveal">{NOTE}</p></div></section>')
    return head(title, desc, "subpage") + header("Menu") + hero + f"""
<div class="chipbar" id="chipbar"><div class="wrap"><div class="chips-scroll">{chips}</div></div></div>
<main>
{body}
<section class="cta-strip"><div class="wrap"><h3>Hungry yet?</h3><a class="btn btn-dark" href="{RES}">Reserve a Table</a><span>or call <a href="{TEL_EXT}">{PHONE_EXT}</a></span></div></section>
</main>
""" + footer()


# ───────────────────────── GALLERY ─────────────────────────
def gallery_page():
    figs = ""
    for i, (f, alt, cat, w, h) in enumerate(GALLERY):
        figs += (f'<a class="g-item" href="images/{f}.webp" data-cat="{cat}" data-alt="{escape(alt)}">'
                 f'<img src="images/{f}.webp" alt="{escape(alt)}" width="{w}" height="{h}" decoding="async">'
                 f'<span class="g-cap"><i>+</i>{escape(alt)}</span></a>')
    return head("Gallery | Cyrus Steakhouse & Bar, Tulsa",
                "Photos of the dining room, bar, lounge, chef and the food at Cyrus Steakhouse & Bar in Tulsa.",
                "subpage") + header("Gallery") + page_hero("Gallery", "Our <em>Gallery</em>", "bar",
                "A look at the room, the plates &amp; the people") + f"""
<main>
<section class="sec light">
  <div class="wrap">
    <div class="filters reveal" role="tablist"><button class="fbtn is-active" data-f="all">All</button><button class="fbtn" data-f="interiors">Interiors</button><button class="fbtn" data-f="food">Food</button><button class="fbtn" data-f="team">Chef</button></div>
    <div class="masonry" id="masonry">{figs}</div>
  </div>
</section>
</main>
<div class="lightbox" id="lb" role="dialog" aria-modal="true" aria-label="Image viewer" hidden>
  <button class="lb-x" id="lbx" aria-label="Close">×</button>
  <button class="lb-n lb-prev" id="lbp" aria-label="Previous">{IC['arrow']}</button>
  <figure><img id="lbi" alt=""><figcaption id="lbc"></figcaption></figure>
  <button class="lb-n lb-next" id="lbn" aria-label="Next">{IC['arrow']}</button>
</div>
""" + footer()


# ───────────────────────── CONTACT ─────────────────────────
def contact_page():
    return head("Contact Us | Cyrus Steakhouse & Bar, Tulsa",
                "Contact Cyrus Steakhouse & Bar, 3332 South 79th East Avenue, Tulsa, OK 74145. Call (918) 622-4000 Ext. 7143.",
                "subpage") + header("Contact Us") + page_hero("Contact Us", "Get in <em>Touch</em>", "lounge",
                "We’d love to hear from you") + f"""
<main>
<section class="sec light">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <div class="sec-head reveal"><span class="eyebrow">Our Location</span><h2>Come <em>visit</em> us</h2><span class="orn"><i></i></span></div>
      <address class="loc reveal">{ADDR1}<br>{ADDR2}<br>United States</address>
      <div class="info reveal"><span class="ico">{IC['phone']}</span><h4>Phone</h4>{PHONES}</div>
      <div class="info reveal"><span class="ico">{IC['clock']}</span><h4>Hours</h4><ul><li><span>Restaurant</span> 5p–10p</li><li><span>Room Service</span> 5p–11p</li><li><span>Bar</span> 5p–11p</li></ul></div>
      <a class="btn btn-dark reveal" href="{DIRECTIONS}" target="_blank" rel="noopener">Get Directions {IC['arrow']}</a>
    </div>
    <div class="form-card reveal">
      <h3>Contact Us</h3>
      <p>Send us a message and we’ll get back to you as soon as possible. You can also reach us by phone at {PHONE_EXT}. Looking forward to hearing from you.</p>
      <form id="cform" novalidate>
        <fieldset><legend>Name <b>*</b></legend>
          <div class="row2"><div class="field"><input id="fn" name="first" type="text" placeholder=" " autocomplete="given-name" required><label for="fn">First Name</label><em></em></div>
          <div class="field"><input id="ln" name="last" type="text" placeholder=" " autocomplete="family-name" required><label for="ln">Last Name</label><em></em></div></div></fieldset>
        <div class="field"><input id="em" name="email" type="email" placeholder=" " autocomplete="email" required><label for="em">Email Address *</label><em></em></div>
        <div class="field"><input id="sb" name="subject" type="text" placeholder=" " required><label for="sb">Subject *</label><em></em></div>
        <div class="field"><textarea id="ms" name="message" rows="5" placeholder=" " required></textarea><label for="ms">Message *</label><em></em></div>
        <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;top:auto;width:1px;height:1px;opacity:0;pointer-events:none;border:0;padding:0">
        <button class="btn btn-lg" type="submit"><span>Send Message</span></button>
        <p class="form-status" id="fstatus" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>
<section class="map-sec"><iframe title="Map to Cyrus Steakhouse &amp; Bar" src="{MAP}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe><a class="btn map-link" href="https://www.google.com/maps?q=3332+South+79th+East+Avenue+Tulsa,+OK,+74145" target="_blank" rel="noopener">Open in Google Maps</a></section>
</main>
""" + footer()


# ───────────────────────── RESERVATION FORM + EVENTS ─────────────────────────
from urllib.parse import quote
from datetime import datetime, timedelta

IC.update({
    "cal": '<svg viewBox="0 0 24 24"><path d="M7 2v2H5a2 2 0 00-2 2v14a2 2 0 002 2h14a2 2 0 002-2V6a2 2 0 00-2-2h-2V2h-2v2H9V2zm12 8v10H5V10zM7 12h4v4H7z"/></svg>',
    "lock": '<svg viewBox="0 0 24 24"><path d="M12 2a5 5 0 00-5 5v3H6a2 2 0 00-2 2v8a2 2 0 002 2h12a2 2 0 002-2v-8a2 2 0 00-2-2h-1V7a5 5 0 00-5-5zm-3 8V7a3 3 0 016 0v3z"/></svg>',
    "note": '<svg viewBox="0 0 24 24"><path d="M12 3v10.500A3.500 3.500 0 1010 17V7h6V3z"/></svg>',
    "ticket": '<svg viewBox="0 0 24 24"><path d="M3 7a2 2 0 012-2h14a2 2 0 012 2v2a2 2 0 000 4v2a2 2 0 01-2 2H5a2 2 0 01-2-2v-2a2 2 0 000-4z"/></svg>',
    "list": '<svg viewBox="0 0 24 24"><path d="M4 6h2v2H4zm4 0h12v2H8zm-4 5h2v2H4zm4 0h12v2H8zm-4 5h2v2H4zm4 0h12v2H8z"/></svg>',
    "check": '<svg viewBox="0 0 24 24"><path d="M9 16.200L4.800 12l-1.400 1.400L9 19 21 7l-1.400-1.400z"/></svg>',
    "user": '<svg viewBox="0 0 24 24"><path d="M12 12a5 5 0 100-10 5 5 0 000 10zm0 2c-4 0-8 2-8 5v3h16v-3c0-3-4-5-8-5z"/></svg>',
})


def res_form(fid, event=None, banquet=False):
    """Reservation form. event=None → normal reservation. event=dict → date locked to the event, time editable."""
    locked = f' data-locked="1" data-value="{event["date"]}"' if event else ""
    kind = "event" if event else ("banquet" if banquet else "reservation")
    ename = escape(f'{event["title"]} – {event["sub"].replace("featuring ", "")}') if event else ""
    slots = "17:00-21:00" if event else ("08:00-22:00" if banquet else "17:00-21:30")
    dlabel = "Event Date" if banquet else "Reservation Date"
    gattr = ' data-min="10" data-max="500" data-step="10"' if banquet else ""
    gval = "50" if banquet else "2"
    mph = "Tell us about your event: type, setup, catering, A/V…" if banquet else "Special occasion, dietary needs, seating preference…"
    sub = "Send Inquiry" if banquet else ("Reserve for This Event" if event else "Reserve a Table")
    ok = "We’ll be in touch shortly to plan your event." if banquet else "We’ll confirm your reservation shortly."
    dflt = f' data-default="{event["start"]}"' if event else ""
    hint = '<small class="hint">Date is fixed for this event</small>' if event else ""
    return f"""<form class="rform" id="{fid}" data-kind="{kind}" data-event="{ename}" novalidate>
  <div class="rgrid">
    <div class="rf picker" data-picker="date"{locked}>
      <label>{dlabel} <b>*</b></label>
      <button type="button" class="pk-trigger" aria-haspopup="dialog" aria-expanded="false">{IC['lock'] if event else IC['cal']}<span class="pk-val" data-ph="Select a date">Select a date</span><i class="pk-caret"></i></button>
      <input type="hidden" name="date"><div class="pk-pop" role="dialog" aria-label="Choose date" hidden></div>{hint}<em class="err"></em>
    </div>
    <div class="rf picker" data-picker="time" data-slots="{slots}"{dflt}>
      <label>Time <b>*</b></label>
      <button type="button" class="pk-trigger" aria-haspopup="dialog" aria-expanded="false">{IC['clock']}<span class="pk-val" data-ph="Select a time">Select a time</span><i class="pk-caret"></i></button>
      <input type="hidden" name="time"><div class="pk-pop" role="dialog" aria-label="Choose time" hidden></div><em class="err"></em>
    </div>
    <div class="rf">
      <label for="{fid}-g">Number of Guests <b>*</b></label>
      <div class="stepper"{gattr}><button type="button" data-d="-1" aria-label="Fewer guests">−</button><input id="{fid}-g" name="guests" type="text" inputmode="numeric" value="{gval}" readonly><button type="button" data-d="1" aria-label="More guests">+</button></div><em class="err"></em>
    </div>
    <div class="rf"><label for="{fid}-n">Guest Name <b>*</b></label><input id="{fid}-n" name="name" type="text" autocomplete="name" placeholder="Your full name"><em class="err"></em></div>
    <div class="rf"><label for="{fid}-p">Contact Number <b>*</b></label><input id="{fid}-p" name="phone" type="tel" autocomplete="tel" placeholder="(918) 000-0000"><em class="err"></em></div>
    <div class="rf"><label for="{fid}-e">Email ID <b>*</b></label><input id="{fid}-e" name="email" type="email" autocomplete="email" placeholder="you@example.com"><em class="err"></em></div>
    <div class="rf full"><label for="{fid}-m">Message</label><textarea id="{fid}-m" name="message" rows="3" placeholder="{mph}"></textarea></div>
  </div>
  <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;top:auto;width:1px;height:1px;opacity:0;pointer-events:none;border:0;padding:0">
  <button class="btn btn-lg rsubmit" type="submit"><span>{sub}</span></button>
  <p class="form-status" role="status" aria-live="polite"></p>
  <div class="rsuccess" hidden><span class="rs-check">{IC['check']}</span><h4>Request received!</h4><p class="rs-sum"></p><p>{ok}</p></div>
</form>"""


def fmt_date(iso, long=False):
    d = datetime.strptime(iso, "%Y-%m-%d")
    return d.strftime("%A, %B %-d, %Y") if long else d


def event_card(e):
    d = fmt_date(e["date"])
    return (f'<a class="ecard" href="event-{e["slug"]}.html" data-date="{e["date"]}">'
            f'<div class="ec-img"><img src="images/{e["img"]}.webp" alt="{escape(e["alt"])}" width="1400" height="788" decoding="async">'
            f'<span class="ec-date"><b>{d.day}</b><i>{d.strftime("%b")}</i></span><span class="ec-tag">{e["tag"]}</span>'
            f'<span class="ec-status"></span></div>'
            f'<div class="ec-body"><small>{d.strftime("%A")} · {e["time_label"].split(" to ")[0]}</small>'
            f'<h3>{escape(e["title"])}</h3><p>{escape(e["sub"])}</p>'
            f'<div class="ec-foot"><span class="ec-free">{IC["ticket"]}Entry Free</span><span class="ec-go">View Details {IC["arrow"]}</span></div></div></a>')


def events_home():
    cards = "".join(event_card(e) for e in EVENTS)
    return f"""<!-- EVENTS -->
<section class="sec dark events-sec" id="events-section">
  <div class="wrap">{section_head("Events", "What’s <em>happening</em>", light=True)}
    <div class="ev-grid" id="homeEvents">{cards}</div>
    <div class="center reveal"><a class="btn" href="events.html">View All Events {IC['arrow']}</a></div>
  </div>
</section>

"""


def reservation_section():
    return f"""<!-- RESERVATIONS -->
<section class="reserve" id="reservations-section">
  <div class="reserve-bg" data-speed="0.2" style="--bg:url(../images/private-dining.webp)"></div><div class="reserve-shade"></div>
  <div class="wrap reserve-in">
    <div class="reserve-card rcard reveal">
      <span class="eyebrow">Book Your Table</span>
      <h2>Make a Reservation</h2><span class="orn"><i></i></span>
      <p class="r-note">Call <a href="{TEL_EXT}">{PHONE_EXT}</a> from 5p – 10p daily, or reserve online below.<br><b>Reservations required for parties of 6 or more.</b></p>
      {res_form("resForm")}
    </div>
  </div>
</section>
"""


def events_page():
    cards = "".join(event_card(e) for e in EVENTS)
    return head("Events | Cyrus Steakhouse & Bar", "Live music, trivia nights and special events. See present, upcoming and past events and reserve your table.",
                "subpage") + header("Events") + page_hero("Events", "Our <em>Events</em>", "bar", "Live music, trivia &amp; special evenings") + f"""
<main>
<section class="sec light events-page">
  <div class="wrap">
    <div class="etabs reveal" role="tablist" id="etabs">
      <button class="etab" role="tab" data-s="present">Present <i>0</i></button>
      <button class="etab" role="tab" data-s="upcoming">Upcoming <i>0</i></button>
      <button class="etab" role="tab" data-s="past">Past <i>0</i></button>
      <span class="etab-ind"></span>
    </div>
    <div class="ev-grid ev-light" id="eventGrid">{cards}</div>
    <div class="ev-empty" id="evEmpty" hidden><span>{IC['cal']}</span><h3>No events here yet</h3><p>Check the other tabs or come back soon — we’re always planning something.</p></div>
  </div>
</section>
</main>
""" + footer()


def gcal_link(e):
    s = datetime.strptime(e["date"] + " " + e["start"], "%Y-%m-%d %H:%M")
    en = datetime.strptime(e["date"] + " " + e["end"], "%Y-%m-%d %H:%M") if e["end"] else s + timedelta(hours=2)
    f = "%Y%m%dT%H%M%S"
    return ("https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + quote(f'{e["title"]} – {e["sub"].replace("featuring ", "")}')
            + f"&dates={s.strftime(f)}/{en.strftime(f)}&ctz=America/Chicago&location=" + quote(f"{VENUE}, {ADDRESS}")
            + "&details=" + quote(e["tagline"]))


def event_page(e):
    name = f'{e["title"]} – {e["sub"].replace("featuring ", "")}'
    short = [(ic, k, v) for ic, k, v in e["facts"] if len(v) <= 40]
    long_ = [(ic, k, v) for ic, k, v in e["facts"] if len(v) > 40]
    strip = [("cal", "Date", fmt_date(e["date"], True)), ("clock", "Time", e["time_label"])] + short + [("ticket", "Entry", "Free"), ("pin", "Venue", VENUE_NAME)]
    tix = "".join(f'<div class="tk"><span class="tk-i">{IC[i]}</span><small>{k}</small><b>{escape(v)}</b></div>' for i, k, v in strip)
    bill = "".join(f'<div class="bill-i"><span class="fi">{IC[i]}</span><div><small>{k}</small><p>{escape(v)}</p></div></div>' for i, k, v in long_)
    bill = f'<div class="bill">{bill}</div>' if bill else ""
    body = "".join(f"<p>{escape(p)}</p>" for p in e["body"])
    others = "".join(event_card(o) for o in EVENTS if o is not e)
    gm = f"https://www.google.com/maps/search/?api=1&query={quote(ADDRESS)}"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Event", "name": name, "startDate": f'{e["date"]}T{e["start"]}:00-06:00',
                     "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "image": f'images/{e["img"]}.webp',
                     "description": e["tagline"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                     "location": {"@type": "Place", "name": VENUE_NAME, "address": ADDRESS, "telephone": VENUE_PHONE}}, ensure_ascii=False).replace("</", "<\\/")
    return head(f"{name} | Events", e["tagline"], "subpage event-body") + header("Events") + f"""
<section class="ev2-hero" style="--bg:url(../images/{e["img"]}.webp)">
  <div class="evh-bg"></div>
  <div class="wrap ev2-in">
    <div class="ev2-text">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="events.html">Events</a><span>/</span><b>{escape(e["title"])}</b></nav>
      <span class="ec-tag solid">{e["tag"]}</span>
      <h1>{escape(e["title"])}<em>{escape(e["sub"])}</em></h1>
      <p class="ev2-tag">{escape(e["tagline"])}</p>
      <div class="ev-actions">
        <a class="btn" href="#event-reserve">Reserve a Table {IC['arrow']}</a>
        <a class="btn btn-ghost" href="{gcal_link(e)}" target="_blank" rel="noopener">Add to Calendar</a>
      </div>
    </div>
    <div class="ev2-poster"><img src="images/{e["img"]}.webp" alt="{escape(e["alt"])}" width="1400" height="788" decoding="async" fetchpriority="high"></div>
  </div>
</section>
<main class="event-page" data-date="{e["date"]}">
<div class="wrap"><div class="ticket" role="list">{tix}</div></div>
<section class="sec light ev2-sec">
  <div class="wrap ev-layout">
    <div class="ev-main">
      <div class="ev-past-note" hidden>This event has ended. See our <a href="events.html">upcoming events</a>.</div>
      <div class="sec-head reveal"><span class="eyebrow">About the experience</span><h2>{escape(e["tagline"])}</h2><span class="orn"><i></i></span></div>
      <div class="ev-copy">{body}</div>
      {bill}
      <div class="venue-card">
        <div class="vc-text">
          <span class="eyebrow">The Venue</span>
          <h3>{escape(VENUE_NAME)}</h3>
          <p>Inside Hotel Indigo Irving Las Colinas</p>
          <address>{IC['pin']}<span>{escape(ADDRESS)}</span></address>
          <a class="vc-phone" href="{VENUE_TEL}">{IC['phone']}<span>{VENUE_PHONE}</span></a>
          <div class="ev-actions"><a class="btn btn-sm" href="{gm}" target="_blank" rel="noopener">Get Directions {IC['arrow']}</a><a class="btn btn-sm btn-ghost" href="{VENUE_TEL}">Call Venue</a></div>
        </div>
        <iframe title="Map to {escape(VENUE_NAME)}" src="https://www.google.com/maps?q={quote(ADDRESS)}&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
    </div>
    <aside class="ev-side" id="event-reserve">
      <div class="rcard">
        <span class="eyebrow">Reserve</span>
        <h3>Book Your Table</h3>
        <p class="r-note">{fmt_date(e["date"], True)} · {e["time_label"]}<br>Choose the time you plan to arrive.</p>
        {res_form("evForm", e)}
      </div>
    </aside>
  </div>
</section>
<section class="sec dark events-sec more-events">
  <div class="wrap">{section_head("More Events", "Don’t <em>miss</em>", light=True)}
    <div class="ev-grid">{others}</div>
  </div>
</section>
</main>
<script type="application/ld+json">{ld}</script>
""" + footer()


# ───────────────────────── BANQUETS ─────────────────────────
ROOMS = [
    ("Embassy Ballroom", 3330, [250, 0, 0, 400, 220, 350, 0]),
    ("Embassy Ballroom – Ambassador", 1290, [100, 30, 40, 150, 75, 150, 40]),
    ("Embassy Ballroom – Diplomat", 1020, [64, 20, 40, 125, 64, 100, 25]),
    ("Embassy Ballroom – Premier", 1020, [64, 20, 40, 125, 64, 100, 25]),
    ("The Consulate", 720, [32, 15, 0, 75, 25, 75, 0]),
    ("Upper Cyrus", 594, [20, 20, 20, 45, 25, 30, 20]),
    ("Atrium Terrace", 450, [30, 0, 0, 50, 0, 60, 0]),
]
LAYOUTS = ["Banquet", "Conference", "Square", "Reception", "School Room", "Theatre", "U-Shape"]
HOST = [
    ("Host an event", "Book or request a proposal online to start planning your event.", "cal"),
    ("Book a meeting space", "Find and book a meeting space for your attendees.", "pin"),
    ("Stay together", "Reserve a room block in the hotel and pay later. One booking for your whole group.", "check"),
    ("Create an attendee website", "Build a custom page to share with your group.", "list"),
]


def sq(n, tag="b"):
    return f'<{tag} class="sq" data-sqft="{n}">{n:,}</{tag}>'


def banquet_page():
    stats = [("4", "", "Meeting rooms", None), ("248", "", "Guest rooms", None),
             ("3330", "", "Largest room setup", 3330), ("4050", "", "Total event space", 4050)]
    st = "".join(
        f'<div class="bq-stat reveal"><b><span class="count" data-to="{v}"{f" data-sqft={sf}" if sf else ""}>0</span></b>'
        f'{"<i class=u>sq. ft.</i>" if sf else ""}<span>{lbl}</span></div>' for v, _, lbl, sf in stats)
    host = "".join(
        f'<div class="host-card reveal"><span class="hc-n">0{n}</span><span class="hc-i">{IC[ic]}</span><h3>{t}</h3><p>{d}</p></div>'
        for n, (t, d, ic) in enumerate(HOST, 1))
    mx = 400
    rows = ""
    for nm, sf, vals in ROOMS:
        cells = "".join(
            f'<td class="{"z" if v == 0 else ""}" style="--v:{v / mx:.2f}" data-label="{LAYOUTS[k]}">{v if v else "—"}</td>' for k, v in enumerate(vals))
        rows += f'<tr><th scope="row"><b>{escape(nm)}</b><small><span class="sq" data-sqft="{sf}">{sf:,}</span> <i class="u">sq. ft.</i></small></th>{cells}</tr>'
    ths = "".join(f"<th>{l}</th>" for l in LAYOUTS)
    gal = "".join(f'<figure class="bg bg{i}"><img src="images/{f}.webp" alt="{a}" decoding="async"></figure>' for i, (f, a) in enumerate([
        ("private-dining", "Private dining room"), ("dining-windows", "Dining room with windows"), ("private-mural", "Private room mural"),
        ("booths", "Leather booths"), ("lounge-fireplace", "Lounge fireplace"), ("dining-fireplace", "Dining room fireplace")], 1))
    return head("Banquets & Events | Cyrus Steakhouse & Bar, Tulsa",
                "6,000 sq. ft. of meeting and event space with two ballrooms, on-site catering, A/V and WiFi. Plan your banquet, meeting or celebration.",
                "subpage") + header("Banquets") + page_hero("Banquets", "Meetings &amp; <em>Events</em>", "private-dining",
                "Ballrooms, catering and every detail handled") + f"""
<main class="banquet">
<section class="sec light bq-intro">
  <div class="wrap bq-grid">
    <div class="bq-copy">
      <div class="sec-head reveal"><span class="eyebrow">Meetings and events</span><h2>Space for every <em>occasion</em></h2><span class="orn"><i></i></span></div>
      <p class="reveal">We have <b>{sq(6000, "span")} <i class="u">sq. ft.</i></b> of meeting and event space, including two ballrooms. Make the most of on-site catering, A/V, and WiFi. Our event staff can help you plan every detail.</p>
      <ul class="bq-tags reveal"><li>On-site catering</li><li>A/V</li><li>WiFi</li><li>Two ballrooms</li></ul>
      <div class="unit-toggle reveal" role="group" aria-label="Units"><button type="button" class="on" data-u="ft">sq. ft.</button><button type="button" data-u="m">sq. m.</button></div>
      <a class="btn" href="#banquet-form">Plan Your Event {IC['arrow']}</a>
    </div>
    <div class="bq-pics reveal">
      <img class="p1" src="images/private-dining.webp" alt="Private dining room set for an event" width="900" height="600" decoding="async">
      <img class="p2" src="images/dining-windows.webp" alt="Dining room with large windows" width="900" height="600" decoding="async">
    </div>
  </div>
</section>

<section class="bq-stats pattern-plate"><div class="wrap bq-stat-row">{st}</div></section>


<section class="sec dark cap-sec">
  <div class="wrap">{section_head("Capacity chart", "Room <em>layouts</em>", light=True)}
    <p class="cap-note reveal">Chart displays number of guests per room layout.</p>
    <div class="unit-toggle dark reveal" role="group" aria-label="Units"><button type="button" class="on" data-u="ft">sq. ft.</button><button type="button" data-u="m">sq. m.</button></div>
    <div class="cap-wrap reveal"><table class="cap"><thead><tr><th>Event Room</th>{ths}</tr></thead><tbody>{rows}</tbody></table></div>
  </div>
</section>

<section class="sec light">
  <div class="wrap">{section_head("Host an event", "Start <em>planning</em> today")}
    <div class="host-grid">{host}</div>
    <div class="honors reveal">
      <div><span class="eyebrow">Cyrus Honors</span><h3>Earn double Points when you host with Cyrus</h3>
      <p>Cyrus Honors Members earn double Points on meetings and events. Use your Points for future stays, travel experiences, and more.</p>
      <small>Subject to Terms and Conditions. Available at participating hotels worldwide.</small></div>
    </div>
  </div>
</section>

<section class="reserve banquet-form" id="banquet-form">
  <div class="reserve-bg" data-speed="0.2" style="--bg:url(../images/private-mural.webp)"></div><div class="reserve-shade"></div>
  <div class="wrap reserve-in">
    <div class="reserve-card rcard reveal">
      <span class="eyebrow">Plan Your Event</span>
      <h2>Banquet Inquiry</h2><span class="orn"><i></i></span>
      <p class="r-note">Tell us about your event, or call <a href="{TEL_EXT}">{PHONE_EXT}</a>.</p>
      {res_form("bqForm", banquet=True)}
    </div>
  </div>
</section>

<section class="sec light">
  <div class="wrap">{section_head("Our spaces", "A look <em>inside</em>")}
    <div class="bq-gal">{gal}</div>
  </div>
</section>
<section class="sec dark pattern-plate bq-cta-sec">
      <div class="wrap bq-cta reveal"><h3>Let’s plan something memorable</h3><p>Weddings, rehearsal dinners, corporate meetings and celebrations — tell us about your event.</p>
      <div class="ev-actions"><a class="btn" href="#banquet-form">Send an Inquiry {IC['arrow']}</a><a class="btn btn-ghost" href="{TEL_EXT}">Call {PHONE_EXT}</a></div></div>
</section>
</main>
""" + footer()

# ───────────────────────── THANK-YOU PAGES (one per form) ─────────────────────────
TY = {
    "contact": dict(eyebrow="Message sent", title="Thank <em>you</em>", icon="phone",
        lead="Your message is on its way to our team. We’ll get back to you as soon as we can.",
        steps=[("We read it", "Our team reviews your message."), ("We reply", "You’ll hear from us by email or phone."), ("Come visit", "Steaks, cocktails and a warm fireplace await.")],
        ctas=[("Back to Home", "index.html", True), ("View Menu", "food.html", False)], img="lounge"),
    "reservation": dict(eyebrow="Reservation request received", title="See you <em>soon</em>", icon="cal",
        lead="We’ve received your reservation request and will confirm it shortly by phone or email.",
        steps=[("Request received", "Your table details are with our host team."), ("We confirm", "Expect a call or email to confirm your table."), ("Enjoy your evening", "Dinner is served 5p – 10p daily.")],
        ctas=[("Back to Home", "index.html", True), ("View Menu", "food.html", False)], img="dining-fireplace"),
    "event": dict(eyebrow="Event reservation received", title="You’re on the <em>list</em>", icon="ticket",
        lead="Thanks for reserving a spot at our event. We’ll confirm your table shortly by phone or email.",
        steps=[("Request received", "Your event reservation is with our team."), ("We confirm", "Expect a call or email to confirm."), ("Enjoy the night", "Arrive at your chosen time — entry is free.")],
        ctas=[("Back to the Event", "events.html", True), ("All Events", "events.html", False)], img="bar"),
    "banquet": dict(eyebrow="Banquet inquiry received", title="Let’s plan <em>together</em>", icon="list",
        lead="Thank you for your interest in hosting with us. Our events team will review your details and be in touch shortly.",
        steps=[("Inquiry received", "Your event details are with our events team."), ("We reach out", "We’ll discuss rooms, menus and your date."), ("We plan it all", "Catering, A/V and every detail handled.")],
        ctas=[("Back to Banquets", "banquets.html", True), ("Back to Home", "index.html", False)], img="private-dining"),
}


def thank_you_page(kind):
    t = TY[kind]
    steps = "".join(f'<li><b>{i}</b><div><h4>{a}</h4><p>{b}</p></div></li>' for i, (a, b) in enumerate(t["steps"], 1))
    ctas = "".join(
        f'<a class="btn{"" if main else " btn-ghost"}" href="{h}"{" data-ty=back" if (kind == "event" and main) else ""}>{lbl}</a>'
        for lbl, h, main in t["ctas"])
    return head(f'{t["eyebrow"]} | Cyrus Steakhouse & Bar', "Thank you — Cyrus Steakhouse & Bar, Tulsa.", "subpage",
                '<meta name="robots" content="noindex">') + header("") + f"""
<main>
<section class="ty pattern-plate" data-type="{kind}">
  <div class="ty-bg" style="--bg:url(../images/{t["img"]}.webp)"></div><div class="ty-shade"></div>
  <div class="wrap ty-in">
    <div class="ty-card">
      <span class="ty-ring"><svg viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="24"/><path d="M15 27l8 8 14-16"/></svg></span>
      <span class="eyebrow">{t["eyebrow"]}</span>
      <h1>{t["title"]}<span data-ty="name"></span></h1>
      <p class="ty-lead">{t["lead"]}</p>
      <div class="ty-sum" hidden></div>
      <ol class="ty-steps">{steps}</ol>
      <div class="ty-cta">{ctas}</div>
      <p class="ty-call">Need something sooner? Call <a href="{TEL_EXT}">{PHONE_EXT}</a></p>
    </div>
  </div>
</section>
</main>
""" + footer()


def write(name, html):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name, len(html) // 1024, "KB")


if __name__ == "__main__":
    write("index.html", home())
    write("food.html", menu_pages("food"))
    write("drinks.html", menu_pages("drinks"))
    write("gallery.html", gallery_page())
    write("contact.html", contact_page())
    write("events.html", events_page())
    write("banquets.html", banquet_page())
    for _k in TY:
        write(f"thank-you-{_k}.html", thank_you_page(_k))
    for _e in EVENTS:
        write(f"event-{_e['slug']}.html", event_page(_e))
