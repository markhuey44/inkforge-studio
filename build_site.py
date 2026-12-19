#!/usr/bin/env python3
"""Generates the Inkforge Studio static site. Run: python3 build_site.py"""
from pathlib import Path
OUT = Path(__file__).resolve().parent
EMAIL = "inkforgestudio07@gmail.com"

def head(title, desc, path="index.html"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Inkforge Studio">
<meta property="og:image" content="assets/images/hero-desk.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="theme-color" content="#171717">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Inkforge Studio","slogan":"Where Your Words Become Something Extraordinary","email":"inkforgestudio07@gmail.com"}}</script>
<link rel="icon" href="assets/images/logo-emblem.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
"""

def header(active="index.html"):
    def cur(page):
        return ' class="nav-link active"' if active == page else ' class="nav-link"'
    items = [
        ("index.html", "Home"), ("about.html", "About Us"), ("services.html", "Services"),
        ("portfolio.html", "Portfolio"), ("process.html", "Our Process"),
        ("insights.html", "Insights"), ("contact.html", "Contact"),
    ]
    desktop_nav = ""
    for href, label in items:
        if href == "services.html":
            desktop_nav += f"""<li class="has-drop"><a{cur(href)} href="services.html" aria-haspopup="true">Services {chr(9662)}</a>
              <div class="drop">
                <a href="service-editorial.html">Editorial Services<small>Developmental, line, copyediting and proofreading</small></a>
                <a href="service-design.html">Book Design and Illustration<small>Covers, interiors, children's illustration</small></a>
                <a href="service-formatting.html">Book Formatting<small>Paperback, hardcover, eBook and print-ready files</small></a>
                <a href="service-publishing.html">Publishing Support<small>KDP, IngramSpark and Lulu preparation</small></a>
                <a href="service-writing.html">Writing and Content Support<small>Ghostwriting, blurbs and author bios</small></a>
              </div></li>"""
        else:
            desktop_nav += f'<li><a{cur(href)} href="{href}">{label}</a></li>'
    mobile = "".join(f'<li><a href="{h}">{l}<span aria-hidden="true">→</span></a></li>' for h, l in items if h != "services.html")
    mobile_services = """<li class="sub"><a href="services.html">All Services</a></li>
      <li class="sub"><a href="service-editorial.html">Editorial Services</a></li>
      <li class="sub"><a href="service-design.html">Book Design and Illustration</a></li>
      <li class="sub"><a href="service-formatting.html">Book Formatting</a></li>
      <li class="sub"><a href="service-publishing.html">Publishing Support</a></li>
      <li class="sub"><a href="service-writing.html">Writing and Content Support</a></li>"""
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="logo" href="index.html" aria-label="Inkforge Studio home"><img class="logo-img" src="assets/images/logo.png" alt="Inkforge Studio" width="720" height="640"></a>
    <nav class="main-nav" aria-label="Main navigation">
      <ul>{desktop_nav}</ul>
      <a class="btn btn-dark header-cta" href="contact.html">Start Your Project</a>
    </nav>
    <button class="menu-btn" id="menuBtn" aria-label="Open navigation menu" aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span><span></span></button>
  </div>
  <div class="mobile-menu" id="mobileMenu">
    <div class="container"><ul>{mobile}{mobile_services}
      <li><a href="contact.html" style="color:var(--bronze-dark)">Start Your Project<span aria-hidden="true">→</span></a></li></ul>
    </div>
  </div>
</header>
"""

def footer():
    return f"""<footer>
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="logo" href="index.html" aria-label="Inkforge Studio home"><img class="logo-img" src="assets/images/logo-light.png" alt="Inkforge Studio" width="720" height="640"></a>
        <p>An independent creative publishing and editorial studio helping authors turn manuscripts into polished, beautifully designed, publication-ready books.</p>
        <p style="margin-top:14px;font-family:var(--serif);font-style:italic;font-size:17px;color:#C9B48A">Where Your Words Become Something Extraordinary.</p>
      </div>
      <nav aria-label="Footer navigation">
        <h4>Explore</h4>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="about.html">About Us</a></li>
          <li><a href="portfolio.html">Portfolio</a></li>
          <li><a href="process.html">Our Process</a></li>
          <li><a href="insights.html">Insights</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </nav>
      <nav aria-label="Publishing services">
        <h4>Services</h4>
        <ul>
          <li><a href="service-editorial.html">Editorial Services</a></li>
          <li><a href="service-design.html">Book Design and Illustration</a></li>
          <li><a href="service-formatting.html">Book Formatting</a></li>
          <li><a href="service-publishing.html">Publishing Support</a></li>
          <li><a href="service-writing.html">Writing and Content Support</a></li>
        </ul>
      </nav>
      <div>
        <h4>Begin a Conversation</h4>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="contact.html">Project Inquiry Form</a></li>
          <li><a href="admin.html">Studio Admin</a></li>
          <li><a href="insights.html">Guides for Authors</a></li>
        </ul>
        <p style="margin-top:18px;font-size:13.5px;line-height:1.7">Whether your manuscript is finished or still taking shape, we would like to hear about it.</p>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© Inkforge Studio. All rights reserved.</span>
      <span><a href="privacy.html">Privacy Policy</a> &nbsp;·&nbsp; <a href="terms.html">Terms of Service</a></span>
    </div>
  </div>
</footer>
<script src="assets/js/config.js"></script>
<script src="assets/js/data.js"></script>
<script src="assets/js/main.js"></script>
</body>
</html>
"""

def write(name, html):
    (OUT / name).write_text(html, encoding="utf-8")
    print("built", name)

def faq_html(faqs, scope=True):
    items = ""
    for q, a in faqs:
        items += f"""<div class="faq-item"><button class="faq-q" aria-expanded="false">{q}<span class="plus" aria-hidden="true">+</span></button><div class="faq-a"><div>{a}</div></div></div>"""
    faq_attr = ' data-accordion' if scope else ''
    return f'<div class="faq"{faq_attr}>{items}</div>'

def cta():
    return """<section class="cta"><div class="container reveal">
      <div class="eyebrow">Begin When You Are Ready</div>
      <h2>Your Manuscript Is the Beginning. <em>Let&apos;s Create Something Extraordinary.</em></h2>
      <p>Your manuscript may be finished, nearly finished, or still living in notebooks and voice memos. Whatever stage it is in, a conversation about it is a good place to start.</p>
      <a class="btn btn-bronze" href="contact.html">Tell Us About Your Book</a>
    </div></section>"""

HOME_FAQ = [
    ("What type of editing does my manuscript need?", "It depends on where the manuscript is. Developmental editing strengthens structure and story. Line editing improves sentences and flow. Copyediting checks accuracy and consistency. Proofreading is the final check of finished pages. If you are unsure, a manuscript assessment will recommend the right starting point without wasting your budget on the wrong pass."),
    ("Do you work with first-time authors?", "Yes, gladly. Many of our projects begin with a first book. We explain each stage in plain language, agree on scope before work begins, and never assume you already know publishing vocabulary."),
    ("Will my original writing voice be preserved?", "Yes. Preserving your voice is a central part of our work. Editors suggest rather than overwrite, and tracked changes keep you in control of every decision. The goal is a clearer version of your book, not a different book written by someone else."),
    ("Can I request editing and formatting together?", "Absolutely. Many authors combine editing, cover design, and formatting in one project. We can also work in stages if you prefer, and we will help you sequence the work so nothing is done twice."),
    ("Do you format books for Amazon KDP, IngramSpark, and Lulu?", "Yes. We prepare print and digital files to each platform's specifications, including trim sizes, margins, bleed, spine width calculations, and eBook structure. We also proof the files against platform requirements before delivery."),
    ("Do you design children's picture books?", "Yes. Our children's book work covers illustration direction, page-by-page pacing for reading aloud, and print-ready layout with correct bleed and safe areas. See the Book Design and Illustration service page for details."),
    ("How are project costs determined?", "Costs depend on word count, the services required, image count, and timeline. After an initial conversation and a look at a sample of your manuscript, we provide a clear, itemized quotation. There are no surprise additions halfway through a project."),
    ("Will I retain full ownership of my manuscript?", "Yes. Your manuscript and your book remain entirely yours. We work on your project under terms that respect your copyright, and your files are treated as confidential throughout and after the engagement."),
    ("Can I request revisions?", "Yes. Editing and design include review rounds so you can respond, ask questions, and request adjustments within the agreed scope. We will always confirm what is included before work begins, so expectations are clear on both sides."),
    ("What files will I receive after completion?", "That depends on your chosen services and platform, and we confirm the full list in advance. Typical deliverables include edited manuscripts with tracked changes, print-ready PDF files, eBook files such as EPUB, and cover files sized for each edition."),
]

def home_page():
    body = f"""
<main id="main">
  <section class="hero paper">
    <div class="container hero-grid">
      <div class="hero-copy reveal in">
        <div class="eyebrow">Inkforge Studio · Creative Publishing and Editorial</div>
        <h1>Every Story Deserves an <em>Extraordinary</em> Finish.</h1>
        <p class="lead">At Inkforge Studio, we help authors turn their ideas and manuscripts into polished, beautifully designed, publication-ready books through professional editing, creative design, and personalized publishing support.</p>
        <div class="hero-actions">
          <a class="btn btn-dark" href="contact.html">Start Your Project</a>
          <a class="btn" href="portfolio.html">Explore Our Work</a>
        </div>
        <p class="hero-note">Editing, design, and formatting, handled with care from first draft to finished book.</p>
      </div>
      <div class="hero-media reveal in">
        <img class="hero-main-img" src="assets/images/hero-desk.jpg" alt="A writer's desk by a window with open manuscripts, books, and a brass lamp">
        <img class="hero-img-small" src="assets/images/open-pages-dark.jpg" alt="Open book with pages fanned in warm light">
        <div class="hero-caption"><span>Our Promise</span><p>Your voice, preserved. Your book, perfected.</p></div>
      </div>
    </div>
  </section>

  <div class="tagline-band"><div class="container" style="display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;width:100%">
    <span>Developmental Editing</span><span>Cover Design</span><span>Children's Illustration</span><span>Print and eBook Formatting</span><span>Publishing Guidance</span>
  </div></div>

  <section class="section">
    <div class="container intro-grid">
      <div class="img-frame reveal"><img class="intro-img" loading="lazy" src="assets/images/workspace-top.jpg" alt="Editorial desk with handwritten notes, notebooks, and coffee in warm lamplight"></div>
      <div class="reveal">
        <div class="eyebrow">A Creative Partner, Not Just a Service</div>
        <h2 style="margin:18px 0 20px">Behind every manuscript is a <em>life poured onto the page.</em></h2>
        <p class="dropcap">A manuscript is never just a document. It holds years of thought, memory, imagination, and quiet determination, often written in the margins of an ordinary life. We treat it that way. At Inkforge Studio we work as creative partners beside the author, reading closely, asking honest questions, and refining the work until it reads and looks the way it deserves to.</p>
        <p style="margin-top:18px">Our commitment is simple to state and exacting to practice: preserve the voice that makes the book yours, and improve everything around that voice. Structure, sentences, pages, and presentation. When a reader finally holds the finished book, it should feel unmistakably like the work they found instead of the work they went looking for.</p>
        <ul class="tick-list">
          <li>Your voice stays yours at every stage</li>
          <li>Plain language explanations, with no publishing jargon walls</li>
          <li>Careful quality checks before any file leaves the studio</li>
        </ul>
        <p style="margin-top:30px"><a class="link-arrow" href="about.html">More About the Studio <span aria-hidden="true">→</span></a></p>
      </div>
    </div>
  </section>

  <section class="section dark">
    <div class="container">
      <div class="section-head split reveal">
        <div><div class="eyebrow">What We Do</div><h2 style="margin-top:18px">Editorial and design care, <em>under one roof.</em></h2></div>
        <p class="lead">Five connected areas of craft, arranged around a single book. Choose one service, or let us guide the whole journey from draft to shelf.</p>
      </div>
      <div class="service-index reveal">
        <a class="service-row" href="service-editorial.html"><span class="service-num">01</span><h3>Editorial Services</h3><p>Developmental editing, line editing, copyediting, proofreading, beta reading, and manuscript assessment.</p><span class="service-arrow" aria-hidden="true">→</span></a>
        <a class="service-row" href="service-design.html"><span class="service-num">02</span><h3>Book Design and Illustration</h3><p>Custom covers, children's illustration, interior design, typography, 3D mockups, and author branding.</p><span class="service-arrow" aria-hidden="true">→</span></a>
        <a class="service-row" href="service-formatting.html"><span class="service-num">03</span><h3>Book Formatting</h3><p>Paperback, hardcover, eBook and EPUB, children's books, Canva layouts, journals, and print-ready interiors.</p><span class="service-arrow" aria-hidden="true">→</span></a>
        <a class="service-row" href="service-publishing.html"><span class="service-num">04</span><h3>Publishing Support</h3><p>Amazon KDP, IngramSpark, and Lulu preparation, file checks, and calm guidance through self-publishing.</p><span class="service-arrow" aria-hidden="true">→</span></a>
        <a class="service-row" href="service-writing.html"><span class="service-num">05</span><h3>Writing and Content Support</h3><p>Ghostwriting, manuscript refinement, book blurbs, author biographies, and creative content development.</p><span class="service-arrow" aria-hidden="true">→</span></a>
      </div>
      <p style="margin-top:36px"><a class="btn btn-light" href="services.html">View All Services</a></p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head split reveal">
        <div><div class="eyebrow">Featured Work</div><h2 style="margin-top:18px">Books we have <em>loved shaping.</em></h2></div>
        <p class="lead">A selection of studio concept projects across fiction, memoir, poetry, and children's books. Client work is shared only with permission, and every project below is clearly labelled.</p>
      </div>
      <div class="book-grid reveal" id="featuredGrid"></div>
      <p class="text-center" style="margin-top:52px"><a class="btn btn-dark" href="portfolio.html">Explore the Portfolio</a></p>
    </div>
  </section>

  <section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
    <div class="container">
      <div class="section-head reveal"><div class="eyebrow">Why Inkforge Studio</div><h2 style="margin-top:18px">The principles behind <em>every page.</em></h2></div>
      <div class="principles reveal">
        <div class="principle"><span>i.</span><div><h3>Respect for your voice</h3><p>Editing that clarifies what you meant to say, in the way only you would say it.</p></div></div>
        <div class="principle"><span>ii.</span><div><h3>Personal attention</h3><p>Your project is read and handled by people who know your book by name and by chapter.</p></div></div>
        <div class="principle"><span>iii.</span><div><h3>Professional standards</h3><p>Manuscript, cover, and files prepared to the specifications real printers and platforms require.</p></div></div>
        <div class="principle"><span>iv.</span><div><h3>Original, thoughtful design</h3><p>Covers and interiors designed for your book specifically, never assembled from stock shortcuts.</p></div></div>
        <div class="principle"><span>v.</span><div><h3>Clear communication</h3><p>Honest timelines, itemized quotations, and explanations you can actually follow.</p></div></div>
        <div class="principle"><span>vi.</span><div><h3>Careful quality assurance</h3><p>Every file is proofed and checked before delivery, because readers notice the details we miss.</p></div></div>
        <div class="principle"><span>vii.</span><div><h3>Support from start to finish</h3><p>From the first conversation to the final files, you will not be navigating publishing alone.</p></div></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head reveal"><div class="eyebrow">Our Process</div><h2 style="margin-top:18px">A calm, considered <em>journey to publication.</em></h2><p class="lead">Five stages, each with a clear purpose, so you always know what is happening to your book and why.</p></div>
      <div class="process-grid reveal">
        <div class="step"><div class="step-num">1</div><h3>Discovery</h3><p>We listen first: your manuscript, your goals, your readers, and your hopes for the book.</p></div>
        <div class="step"><div class="step-num">2</div><h3>Assessment</h3><p>We review the project and recommend the right services, with a clear scope and quotation.</p></div>
        <div class="step"><div class="step-num">3</div><h3>Creation and Refinement</h3><p>Editing, designing, illustrating, or formatting, carried out with care and craft.</p></div>
        <div class="step"><div class="step-num">4</div><h3>Review</h3><p>We collaborate with you, discuss every suggestion, and implement the agreed revisions.</p></div>
        <div class="step"><div class="step-num">5</div><h3>Delivery</h3><p>Professionally prepared final files, delivered according to the agreed project scope.</p></div>
      </div>
      <p class="text-center" style="margin-top:52px"><a class="link-arrow" href="process.html">Read About Our Process <span aria-hidden="true">→</span></a></p>
    </div>
  </section>

  <section class="section-tight" style="padding-bottom:30px">
    <div class="container">
      <div class="testi-box reveal">
        <h3>Kind words from authors are on their way</h3>
        <p>This space is reserved for verified feedback from authors we have worked with. We believe testimonials should be genuine and shared with permission, so this section will grow only as real client words arrive. Until then, we would rather say nothing than invent praise.</p>
        <p style="margin-top:22px"><a class="link-arrow" href="contact.html">Start the Conversation <span aria-hidden="true">→</span></a></p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head split reveal">
        <div><div class="eyebrow">From the Journal</div><h2 style="margin-top:18px">Insights for <em>authors.</em></h2></div>
        <a class="link-arrow" href="insights.html">All Articles <span aria-hidden="true">→</span></a>
      </div>
      <div class="article-grid reveal" id="latestArticles"></div>
    </div>
  </section>

  <section class="section" style="background:var(--paper);border-top:1px solid var(--line)">
    <div class="container">
      <div class="section-head reveal" style="margin-left:auto;margin-right:auto;text-align:center">
        <div class="eyebrow center">Questions Authors Ask Us</div>
        <h2 style="margin-top:18px">Frequently Asked <em>Questions</em></h2>
      </div>
      <div class="reveal">{faq_html(HOME_FAQ)}</div>
    </div>
  </section>
  {cta()}
</main>
"""
    html = head("Inkforge Studio | Where Your Words Become Something Extraordinary", "Inkforge Studio helps authors transform manuscripts into polished, beautifully designed, publication-ready books through professional editing, book design, formatting, and publishing support.") + header("index.html") + body + footer()
    write("index.html", html)

def about_page():
    body = f"""
<main id="main">
  <section class="page-hero paper">
    <div class="container">
      <nav class="crumbs"><a href="index.html">Home</a><span>/</span>About Us</nav>
      <div class="eyebrow">About Inkforge Studio</div>
      <h1>A studio built on a simple belief: <em>every story deserves to be told beautifully.</em></h1>
      <p class="lead">Inkforge Studio is an independent creative publishing and editorial studio. We help authors move from first draft to finished book with editing, design, and publishing support that treats every manuscript as the personal work it is.</p>
    </div>
  </section>

  <section class="section">
    <div class="container intro-grid">
      <div class="reveal">
        <p class="dropcap">At Inkforge Studio, we believe every story deserves to be told beautifully. We are a creative publishing studio dedicated to helping authors transform their manuscripts into professionally polished, beautifully designed, and publication-ready books.</p>
        <p style="margin-top:18px">From the first draft to the finished book, we work closely with authors to preserve their unique voices, refine their ideas, and bring their creative visions to life. We approach every project with care, creativity, attention to detail, and a genuine commitment to excellence.</p>
        <p style="margin-top:18px">Whether you are a first-time author or an established writer, we are here to make your publishing journey smoother, more rewarding, and truly personal.</p>
      </div>
      <div class="img-frame reveal"><img class="intro-img" loading="lazy" src="assets/images/editorial-room.jpg" alt="A warm editorial workspace with books, a lamp, and writing materials"></div>
    </div>
  </section>

  <section style="padding:30px 0 90px">
    <div class="container reveal">
      <p class="drop-quote">“We do not ask a book to become something else. We help it become the clearest, most beautiful version of itself.”</p>
    </div>
  </section>

  <section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
    <div class="container">
      <div class="section-head reveal"><div class="eyebrow">Mission, Vision, and Values</div><h2 style="margin-top:18px">What guides <em>the work.</em></h2></div>
      <div style="display:grid;gap:54px" class="reveal">
        <div class="two-col" style="gap:40px">
          <div><h3 style="margin-bottom:12px">Our Mission</h3><p>To give authors professional editorial and design support that honours their voice, strengthens their work, and produces books readers can trust and enjoy holding.</p></div>
          <div><h3 style="margin-bottom:12px">Our Vision</h3><p>A publishing culture where independent authors receive the same craft, care, and respect as any traditionally published writer, without losing ownership or creative control.</p></div>
        </div>
      </div>
      <div class="values-grid reveal" style="margin-top:48px">
        <div class="value"><span>i.</span><h3>Voice First</h3><p>The author's voice leads. Our craft follows, clarifies, and supports without replacing.</p></div>
        <div class="value"><span>ii.</span><h3>Care in Detail</h3><p>Margins, line breaks, and sentence rhythm all shape how a book feels. We attend to each.</p></div>
        <div class="value"><span>iii.</span><h3>Honest Guidance</h3><p>Clear recommendations, itemized quotations, and no services sold that a book does not need.</p></div>
        <div class="value"><span>iv.</span><h3>Respect for Ownership</h3><p>Your manuscript is yours. We work confidentially and return everything we produced for you.</p></div>
        <div class="value"><span>v.</span><h3>Design With Meaning</h3><p>Covers and pages designed around the story, its readers, and the physical book in the hand.</p></div>
        <div class="value"><span>vi.</span><h3>Personal Partnership</h3><p>You will know who is working on your book, and you can always ask us anything about it.</p></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container split-img-text">
      <img class="reveal" loading="lazy" src="assets/images/writing-hand2.jpg" alt="A hand writing with a fountain pen on paper">
      <div class="reveal">
        <div class="eyebrow">Our Creative Philosophy</div>
        <h2 style="margin:18px 0 18px">Editing is a <em>conversation,</em> not a correction.</h2>
        <p>A manuscript arrives carrying its author's experience, beliefs, humor, and imagination. Our role is to read it deeply enough to protect what makes it distinctive, then to strengthen structure, language, and presentation around that center.</p>
        <p style="margin-top:16px">That philosophy shapes practical choices: suggestions instead of silent rewrites, design concepts explained before they are finalized, and quality checks performed as if our own names were on the cover. Because in a sense, they are. Every book we touch carries our reputation with it.</p>
        <p style="margin-top:16px">Authors come to us as novelists, memoirists, poets, Christian writers, children's authors, and first-time storytellers with a single finished chapter. Each project receives the same unhurried attention, whatever its size.</p>
      </div>
    </div>
  </section>

  <section style="padding-bottom:110px">
    <div class="container">
      <div class="founder reveal">
        <div class="eyebrow" style="color:#C9B48A">A Message from the Founder</div>
        <h2>Why this studio exists</h2>
        <p>I started Inkforge Studio because I kept meeting writers with genuinely good books who felt overwhelmed by everything that happens after the writing stops. The editing choices, the design decisions, the platform rules, the quiet fear of getting the final files wrong.</p>
        <p>Authors should not have to become publishing experts to release a book they are proud of. Our work is to carry the technical and craft burdens, explain what we are doing in plain language, and return a book that feels like yours at its very best.</p>
        <p>If you have a manuscript, a half-finished draft, or simply an idea you cannot put down, you are welcome here. Tell us where you are. We will meet you there.</p>
        <div class="signature"><strong>Mark</strong><span>CEO, Inkforge Studio</span></div>
      </div>
    </div>
  </section>
  {cta()}
</main>
"""
    html = head("About Us | Inkforge Studio", "Meet Inkforge Studio, an independent creative publishing and editorial studio helping authors preserve their voice and produce polished, beautifully designed books.") + header("about.html") + body + footer()
    write("about.html", html)

SERVICES = [
  {
    "file": "service-editorial.html", "key": "editorial", "num": "01", "title": "Editorial Services",
    "short": "Developmental editing, line editing, copyediting, proofreading, beta reading, manuscript assessment, and editorial consultation for books at every stage.",
    "image": "assets/images/writing-hand.jpg", "image_alt": "A hand writing with a fountain pen, representing close editorial work",
    "headline": "Editing that strengthens the book <em>and protects the voice.</em>",
    "lead": "Professional editing is not one activity but a sequence of distinct crafts, each doing work the others cannot. We help you choose the right pass, in the right order, for the book you are actually writing.",
    "intro": [
      "Some manuscripts need structural help. Others need sentence-level clarity, a careful accuracy check, or simply a fresh reader's honest response. Sending a draft for the wrong kind of edit wastes time and money, so our editorial work always begins with understanding where the manuscript is and where it needs to go.",
      "Whatever the pass, your voice remains the authority. Suggestions arrive as tracked changes and comments you can accept, reject, or discuss. No silent rewrites, no house style imposed over your personality."
    ],
    "suitable": ["First-time authors with a complete draft who do not know which edit comes first", "Novelists whose beta readers describe the story as promising but uneven", "Memoir and nonfiction writers who need structure and clarity without losing their personal voice", "Authors preparing a book for design and formatting who need a clean, consistent text first"],
    "included": [
      ("Developmental Editing", "The big-picture pass. We examine structure, pacing, chapter order, character or argument arcs, and whether the book delivers on its opening promise. Expect substantive recommendations and, where agreed, substantive restructuring."),
      ("Line Editing", "Sentence by sentence attention to clarity, rhythm, word choice, and flow. We tighten repetition, untangle overloaded sentences, and sharpen dialogue or narration while keeping your phrasing recognisably yours."),
      ("Copyediting", "Accuracy and consistency. Grammar, spelling, punctuation, factual checks, timeline and name consistency, and a consistent style standard applied throughout the manuscript."),
      ("Proofreading", "The final read of finished pages. We catch the stray typo, the orphan line, and the awkward page break that only appear once the book looks like a book. Proofreading assumes the text is already edited."),
      ("Beta Reading", "An honest reader's response before professional editing begins. We report where interest rises and falls, what confuses, and what lingers, so revisions are guided by real reading experience."),
      ("Manuscript Assessment", "A structured evaluation of your draft with a written report: strengths, structural issues, market positioning, and a recommended editorial path with an honest scope for each stage."),
      ("Editorial Consultation", "Focused conversation about your book. Structure questions, a difficult chapter, a voice concern, or planning the order of work. Useful before committing to a full edit."),
    ],
    "deliverables": [
      ("Edited Manuscript", "Your manuscript returned with tracked changes and comments, plus a summary note explaining the decisions made and the questions worth your attention."),
      ("Editorial Report", "For developmental work and assessments, a written report covering structure, strengths, priorities, and recommended next steps in plain language."),
      ("A Clear Path Forward", "A written recommendation of the next pass your book needs, so you invest in the right editing at the right time."),
    ],
    "faqs": [
      ("What is the difference between line editing and copyediting?", "Line editing improves how sentences read: rhythm, clarity, and word choice. Copyediting checks that the text is accurate and consistent: grammar, spelling, facts, and names. Most books benefit from both, in that order."),
      ("Should I proofread my own manuscript instead?", "A proofread by the author is valuable, but we all read what we meant to write. A professional proofreader reads what is actually on the page, which is why the final pass is best done by fresh eyes."),
      ("Can you edit a partial manuscript?", "Yes. Many authors consult us mid-draft. We can assess completed chapters, advise on structure, and help you finish the book with a clearer editorial plan for the full manuscript later."),
      ("Will I see and approve every change?", "Completely. All editing is delivered with tracked changes. You accept, reject, or query each suggestion during the review stage, and nothing is finalized without your agreement."),
    ],
    "portfolio": ["stillwater-grace", "a-table-in-the-wilderness", "building-a-life-that-lasts"],
    "extra": "editing_table",
  },
  {
    "file": "service-design.html", "key": "design", "num": "02", "title": "Book Design and Illustration",
    "short": "Custom book covers, children's book illustration, interior design, typography and typesetting, professional 3D mockups, and author branding.",
    "image": "assets/images/open-pages-light.jpg", "image_alt": "An open book with pages fanned in soft warm light",
    "headline": "Covers and pages designed <em>for your story, not a template.</em>",
    "lead": "A cover is a promise made in half a second, and an interior is where that promise is kept. We design both with equal care, for the physical book in the hand and the thumbnail on a crowded digital shelf.",
    "intro": [
      "Readers judge books by their covers, unfairly but inevitably. A professional cover signals genre, mood, and quality before a single word is read, and a well-designed interior keeps readers comfortable for hundreds of pages. Both must be built for real printing and real screens, not just for looking pleasing on a designer's monitor.",
      "Our design work begins with your book's actual content and audience. Title, genre, comparable titles, and where the book will be sold all shape the design. The result is original artwork and typography made for your title alone."
    ],
    "suitable": ["Authors who need a cover that finally looks as serious as the book inside", "Children's authors who need illustration and layout planned together from the start", "Writers designing workbooks, journals, or devotionals where layout carries the function", "Authors building a recognisable identity across a series or backlist"],
    "included": [
      ("Custom Book Cover Design", "Original front, spine, and back cover design sized for your chosen editions. We explore directions with you, refine the chosen concept, and prepare print wraps and digital covers from the same artwork."),
      ("Children's Book Illustration", "Illustration planned spread by spread for reading aloud, with character consistency, page-turn pacing, and art directed to the correct trim, bleed, and safe areas from the first sketch."),
      ("Interior Book Design", "Chapter openings, headings, lists, tables, and running elements designed for comfortable reading in your genre, whether that is a novel meant to disappear or a workbook meant to be written in."),
      ("Typography and Typesetting", "Typefaces chosen for genre and legibility, then set with disciplined spacing, hierarchy, and page rhythm. Poetry and heavily structured nonfiction receive line-by-line setting care."),
      ("Professional 3D Book Mockups", "Realistic presentations of your finished cover on hardcover, paperback, and eBook devices, prepared for announcements, retailer pages, and promotional use."),
      ("Author Branding", "A coherent visual identity across your covers, interior elements, and promotional materials, so readers recognize your books as yours at a glance."),
    ],
    "deliverables": [
      ("Final Cover Files", "Print-ready cover wraps with correct spine calculations, plus digital cover files sized for retailer shelves."),
      ("Designed Interior", "A typeset interior proof showing chapter openings, headings, and page flow in your chosen trim size."),
      ("Promotional Mockups", "3D presentations of the finished book for launch announcements and author platforms, where included in scope."),
    ],
    "faqs": [
      ("Can you redesign the cover of a published book?", "Yes. Redesigns are common when a book has changed, a series is being unified, or the original cover no longer matches its genre or audience. We begin by analysing what the current cover communicates and where it falls short."),
      ("Do I own the final cover artwork?", "Your finished book files are yours to use for your book. Any third-party elements, such as licensed fonts or stock imagery if used and agreed, remain subject to their licenses, which we will explain clearly before design begins."),
      ("How many cover concepts will I see?", "The number of initial directions and revision rounds is agreed in your quotation before design starts. We would rather show fewer, considered directions and refine one well than present a wall of near-identical options."),
      ("Can you design for both print and eBook?", "Yes, and we recommend it. Print wraps and digital covers are related but not identical files, and preparing both together keeps your book consistent everywhere it appears."),
    ],
    "portfolio": ["the-night-atlas", "milo-finds-the-moon", "where-light-remains"],
    "extra": "design_notes",
  },
  {
    "file": "service-formatting.html", "key": "formatting", "num": "03", "title": "Book Formatting",
    "short": "Paperback, hardcover, eBook and EPUB, children's book, and Canva formatting, plus workbooks, journals, devotionals, and print-ready interior layout.",
    "image": "assets/images/books-stack.jpg", "image_alt": "A neat stack of beige hardcover books on a wooden table",
    "headline": "Interiors built to print beautifully <em>and read effortlessly.</em>",
    "lead": "Formatting is where a manuscript quietly becomes a physical and digital object. Done well, readers never notice it. Done poorly, they notice on every page. We handle the invisible craft: margins, hierarchy, page breaks, and files printers accept without complaint.",
    "intro": [
      "Every edition asks different questions of the same text. A paperback must respect its gutter. A hardcover must hide its hinge. An eBook must reflow gracefully on a five-inch phone screen. A workbook must leave real room for a real pen. Formatting means answering each question correctly for each edition.",
      "We build interiors from clean, finalized text, apply a consistent design system for headings and breaks, and export files checked against the specifications of your chosen printer or platform."
    ],
    "suitable": ["Authors with an edited manuscript ready to become a physical book", "Writers publishing the same title in both print and digital editions", "Workbook, journal, and devotional creators whose layouts must function in handwriting", "Authors whose Canva draft needs professional restructuring for print"],
    "included": [
      ("Paperback Formatting", "Interior layout for standard paperback trims with correct gutter margins, widows and orphans control, chapter openings, and front and back matter ordered for print."),
      ("Hardcover Formatting", "Layout adjusted for hardcover binding, with deeper inside margins, dust jacket considerations, and endpaper planning so nothing disappears into the hinge."),
      ("eBook and EPUB Formatting", "A reflowable digital edition with linked contents, consistent scene breaks, and a type scale tested on small screens, ready for Kindle and other retailers."),
      ("Children's Book Formatting", "Picture book layout with bleed, trim, and safe area discipline, text placed for reading aloud, and spreads paced so the page turn carries the story."),
      ("Canva Book Formatting", "Your Canva design restructured and rebuilt to print standards, preserving your look while fixing margins, resolution, and export settings that commonly cause print problems."),
      ("Workbooks, Journals, and Devotionals", "Functional interiors with writing lines spaced for handwriting, prompts, trackers, and repeatable daily or weekly structures tested at finished size."),
      ("Print-Ready Interior Layout", "Final print PDF prepared to your printer's specification, including embedded fonts, correct color settings, and page count confirmed before export."),
    ],
    "deliverables": [
      ("Print-Ready Interior PDF", "Built to your trim size and printer specification, with margins, bleed, and fonts handled correctly."),
      ("eBook File", "A tested EPUB (and Kindle-ready file where required) that reflows cleanly across devices."),
      ("Layout Proof", "A viewable proof of the interior so you can review every page before final files are produced."),
    ],
    "faqs": [
      ("Can you format a book I started in Canva?", "Yes. Canva is a popular starting point, but its exports often need restructuring for print. We keep your visual direction and rebuild the layout to professional standards, explaining any changes that affect the design."),
      ("What trim size should I choose?", "It depends on genre, word count, and where the book will be sold. Novels often use 5 by 8 or 5.5 by 8.5 inches, while workbooks and children's books follow different norms. We recommend a trim during the assessment stage."),
      ("Do you calculate spine width for the cover?", "Yes. Spine width is calculated from the final page count and paper thickness for your printer, so the wrap-around cover fits exactly when printed."),
      ("Can you format the same book for print and eBook?", "Absolutely, and we recommend preparing both together. The text and design decisions inform each other, and preparing them in one project keeps the editions consistent."),
    ],
    "portfolio": ["morning-mercy", "rooted-workbook", "milo-finds-the-moon"],
    "extra": "formatting_notes",
  },
  {
    "file": "service-publishing.html", "key": "publishing", "num": "04", "title": "Publishing Support",
    "short": "Amazon KDP, IngramSpark, and Lulu preparation, print and digital file preparation, self-publishing guidance, and prepublication quality assurance.",
    "image": "assets/images/library-wide.jpg", "image_alt": "A bright bookstore interior with tall wooden shelves full of books",
    "headline": "Platform rules handled quietly, <em>so you can focus on the book.</em>",
    "lead": "Each self-publishing platform has its own technical requirements, and files rejected for a spine width or margin problem can stall a launch for days. We prepare, check, and guide so your book passes first time.",
    "intro": [
      "Amazon KDP, IngramSpark, and Lulu each print and distribute differently, with their own trim sizes, paper options, bleed rules, and cover calculators. A file that is perfect for one platform can be rejected by another. Publishing support means preparing your book correctly for the platforms you have actually chosen.",
      "Beyond file preparation, we offer calm guidance through the self-publishing sequence itself: what to prepare, in what order, and what your first proof copies should be checked for."
    ],
    "suitable": ["Authors about to upload their first book and unsure of the technical steps", "Writers whose files were rejected by a platform and need correcting", "Authors publishing across multiple platforms from one set of source files", "Anyone who wants a prepublication check before announcing a launch date"],
    "included": [
      ("Amazon KDP Preparation", "Print and eBook files prepared to KDP specifications, including cover spine calculations for your page count and paper, margin and bleed compliance, and EPUB structure."),
      ("IngramSpark Preparation", "Files prepared for IngramSpark's wider distribution requirements, with attention to its stricter interior and cover tolerances and revision considerations."),
      ("Lulu Publishing Preparation", "Print-ready files built to Lulu's trim, margin, and cover guidelines, with the same pre-upload checking applied."),
      ("Print and Digital File Preparation", "A coordinated final file set for every edition you plan to release, exported and checked against each specification in advance."),
      ("Self-Publishing Guidance", "A plain-language walkthrough of the publishing sequence for your chosen platform: accounts, metadata, proof copies, and launch order of operations."),
      ("Prepublication Quality Assurance", "A systematic final check of interiors, covers, and file settings against platform rules and print standards before you upload or announce."),
    ],
    "deliverables": [
      ("Platform-Ready File Set", "Print PDF, eBook file, and cover files, each exported to the exact specification of your chosen platform."),
      ("Guidance Notes", "A plain-language summary of what was prepared, what each file is for, and the order in which to upload them."),
      ("Prepublication Check", "A completed quality checklist covering margins, bleed, spine width, fonts, and image resolution before you publish."),
    ],
    "faqs": [
      ("Which platform is right for my book?", "It depends on your goals. KDP suits Amazon-centered sales, IngramSpark suits wide retail and library distribution, and Lulu offers flexible print options. We will talk through your book's goals and recommend honestly, including when a platform is more than you need."),
      ("My files were rejected. Can you fix them?", "Usually yes. Rejections most often concern spine width, margins, bleed, or image resolution, all of which are correctable once the cause is identified. Send us the message you received and we will explain the fix."),
      ("Do you upload the book for me?", "Our standard service prepares and checks your files and guides you through each upload step. Because accounts and passwords should remain entirely yours, the final upload is always completed by you with our guidance."),
      ("Should I order proof copies?", "Yes, always. A proof copy reveals spacing, color, and binding issues no screen can show. We will tell you exactly what to look for when yours arrives."),
    ],
    "portfolio": ["where-light-remains", "the-night-atlas", "rooted-workbook"],
    "extra": "publishing_notes",
  },
  {
    "file": "service-writing.html", "key": "writing", "num": "05", "title": "Writing and Content Support",
    "short": "Ghostwriting, manuscript refinement, book blurb development, author biography writing, and creative content development.",
    "image": "assets/images/workspace-top.jpg", "image_alt": "A desk with notebooks and handwritten notes beside a cup of coffee",
    "headline": "Words for the parts of the book <em>around the book.</em>",
    "lead": "Some pages of a book are written by its author alone, and some, like the blurb a reader meets first, benefit from a specialist's hand. We write and refine the supporting words that help your book find its readers.",
    "intro": [
      "A blurb has roughly one hundred words to convince a stranger, honestly, that your book is worth their evening. An author biography must be credible without reading like a curriculum vitae. These are small texts with outsized jobs, and they are exercises in compression that professional writers practice daily.",
      "For larger undertakings, ghostwriting and manuscript refinement pair your ideas, stories, and voice with dedicated writing support, developed through interviews and close collaboration with you throughout."
    ],
    "suitable": ["Authors who have a story and expertise but stall when writing the blurb or bio", "Authors with scattered notes and source material that need a writing partner to shape into a book", "Writers preparing launch materials that must sound like them, only clearer", "Authors developing series, companion journals, or related content around a book"],
    "included": [
      ("Ghostwriting", "Book-length writing developed from your ideas, interviews, notes, and materials, written in your voice and refined with you chapter by chapter until it reads as entirely yours."),
      ("Manuscript Refinement", "Partial drafts and developed ideas shaped into coherent chapters through structural editing and developmental writing support, preparing the work for formal editing passes."),
      ("Book Blurb Development", "A compelling, honest back-cover and retailer blurb, written for your genre's readers and tested for length against print spine and online listing needs."),
      ("Author Biography Writing", "Biographies in several lengths for covers, retailer pages, and speaking invitations, consistent in tone and fact, and written to sound human rather than monumental."),
      ("Creative Content Development", "Companion content around your book: launch copy, discussion questions, reading group guides, and related written materials that extend the book's reach."),
    ],
    "deliverables": [
      ("Finished Written Materials", "Blurbs, biographies, or manuscript sections delivered as clean, ready-to-use documents in the lengths and formats agreed."),
      ("Revision Rounds", "Structured opportunities to adjust tone, emphasis, and detail so every piece sounds like you at your best."),
      ("Usage-Ready Formats", "Separate lengths prepared for print covers, retailer pages, and author platforms, where included in scope."),
    ],
    "faqs": [
      ("How does ghostwriting work in practice?", "We begin with interviews and any materials you have: notes, journals, recordings, or partial drafts. Writing proceeds in sections you review continuously, so the voice develops with your input rather than arriving as a surprise at the end."),
      ("Will a ghostwritten book sound like me?", "That is the explicit goal. We study your speaking and writing patterns before drafting and refine against your reactions throughout. You approve every section, and the finished language remains under your control."),
      ("Can you write just the blurb or biography?", "Yes. These are among our most requested smaller services. A short conversation about the finished book is usually enough to draft a blurb or biography that fits it properly."),
      ("Is the work confidential?", "Completely. Writing support engagements are handled discreetly, and authorship arrangements, including credit and disclosure, are agreed with you in advance and respected without exception."),
    ],
    "portfolio": ["stillwater-grace", "building-a-life-that-lasts", "a-table-in-the-wilderness"],
    "extra": "writing_notes",
  },
]

EDITING_TABLE = """
<section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="container">
    <div class="section-head reveal"><div class="eyebrow">A Simple Comparison</div><h2 style="margin-top:18px">Four editing passes, <em>four different jobs.</em></h2>
    <p class="lead">Most confusion comes from treating these as interchangeable. They are stages in a sequence, and order matters.</p></div>
    <div class="table-wrap reveal"><table>
      <tr><th>Pass</th><th>What it examines</th><th>Typical stage</th><th>Outcome</th></tr>
      <tr><td>Developmental Editing</td><td>Structure, plot or argument, chapter order, pacing, character arcs</td><td>Early, on a complete draft</td><td>A book whose shape serves its story or message</td></tr>
      <tr><td>Line Editing</td><td>Sentences, rhythm, word choice, clarity, flow, dialogue</td><td>After structure is settled</td><td>Prose that reads smoothly in your voice</td></tr>
      <tr><td>Copyediting</td><td>Grammar, spelling, facts, consistency, style standards</td><td>Near-final manuscript</td><td>An accurate, consistent text</td></tr>
      <tr><td>Proofreading</td><td>Finished pages: typos, breaks, widows, layout errors</td><td>Last, on designed pages</td><td>Clean pages ready to print or publish</td></tr>
    </table></div>
    <p class="hint mt">A manuscript assessment tells you which stage your book is ready for, and in what order the others should follow.</p>
  </div>
</section>"""

FORMATTING_NOTES = """
<section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="container">
    <div class="section-head reveal"><div class="eyebrow">Edition by Edition</div><h2 style="margin-top:18px">One text, <em>four different objects.</em></h2></div>
    <div class="values-grid reveal">
      <div class="value"><span>i.</span><h3>Paperback</h3><p>Light, affordable, and the most common first edition. Margins protect text from the gutter, and the spine width is calculated from page count and paper.</p></div>
      <div class="value"><span>ii.</span><h3>Hardcover</h3><p>Built to last and to sit on shelves with pride. Deeper inside margins keep text clear of the hinge, and the dust jacket needs its own carefully measured wrap.</p></div>
      <div class="value"><span>iii.</span><h3>eBook and EPUB</h3><p>A reflowable file, not a print PDF. Headings, scene breaks, and a linked contents page are structured so the book reads beautifully on phones and tablets.</p></div>
      <div class="value"><span>iv.</span><h3>Canva Layouts</h3><p>Canva is a fine sketchpad and a risky printing press. We rebuild Canva designs with correct margins, bleed, and export settings so the printed book matches your screen.</p></div>
      <div class="value"><span>v.</span><h3>Children's Books</h3><p>Square trims, generous safe areas, and text placed for reading aloud. Artwork bleeds to the edge while words stay well inside it.</p></div>
      <div class="value"><span>vi.</span><h3>Workbooks and Journals</h3><p>Lines spaced for real handwriting, prompts with room to answer, and structures that repeat predictably day after day.</p></div>
    </div>
  </div>
</section>"""

PUBLISHING_TABLE = """
<section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="container">
    <div class="section-head reveal"><div class="eyebrow">Choosing a Platform</div><h2 style="margin-top:18px">Three platforms, <em>three strengths.</em></h2></div>
    <div class="table-wrap reveal"><table>
      <tr><th>Platform</th><th>Best known for</th><th>Preparation note</th></tr>
      <tr><td>Amazon KDP</td><td>Amazon retail reach and Kindle eBooks</td><td>Cover spine depends on page count and paper choice; EPUB must be Kindle-ready</td></tr>
      <tr><td>IngramSpark</td><td>Wide retail and library distribution</td><td>Stricter tolerances on margins and images; allow room for revision cycles</td></tr>
      <tr><td>Lulu</td><td>Flexible print options and author copies</td><td>Confirm trim and paper options early, as they set the interior dimensions</td></tr>
    </table></div>
    <p class="hint mt">Many authors publish on more than one platform. Preparing files for each correctly, from the start, avoids rebuilding the book later.</p>
  </div>
</section>"""

DESIGN_NOTES = """
<section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="container">
    <div class="note-box reveal"><strong>Design begins with reading.</strong> We cannot design a cover for a book we have not understood. Every design project starts with your manuscript or a detailed brief: genre, audience, comparable titles, and the feeling the book should leave in a reader's hands. Concepts are presented with honest reasoning, refined through your feedback, and only finalized once the printed object, at real size and in real light, has been considered.</div>
  </div>
</section>"""

WRITING_NOTES = """
<section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="container">
    <div class="note-box reveal"><strong>Small texts, serious craft.</strong> A blurb must be accurate enough to respect the reader and compelling enough to earn their time. A biography must be truthful without becoming a list of credentials. We draft, test the length against your actual cover and listings, and revise with you until the words sound like the book and the author they represent.</div>
  </div>
</section>"""

def extra_html(kind):
    return {"editing_table": EDITING_TABLE, "formatting_notes": FORMATTING_NOTES, "publishing_notes": PUBLISHING_TABLE, "design_notes": DESIGN_NOTES, "writing_notes": WRITING_NOTES}.get(kind, "")

def service_page(s):
    suitable = "".join(f"<li>{x}</li>" for x in s["suitable"])
    included = "".join(f'<div class="detail-item"><h3>{name}</h3><p>{desc}</p></div>' for name, desc in s["included"])
    deliverables = "".join(f'<div class="deliver"><h3>{h}</h3><p>{p}</p></div>' for h, p in s["deliverables"])
    intro = "".join(f"<p>{p}</p>" for p in s["intro"])
    portfolio_cards = "".join(
        '<div class="book-card" data-portfolio-card="' + slug + '"></div>' for slug in s["portfolio"])
    body = f"""
<main id="main">
  <section class="page-hero paper">
    <div class="container hero-split">
      <div>
        <nav class="crumbs"><a href="index.html">Home</a><span>/</span><a href="services.html">Services</a><span>/</span>{s['title']}</nav>
        <div class="eyebrow">{s['num']} · {s['title']}</div>
        <h1 style="margin:18px 0 18px">{s['headline']}</h1>
        <p class="lead">{s['lead']}</p>
        <p style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><a class="btn btn-dark" href="contact.html?service={s['key']}">Start Your Project</a><a class="btn" href="process.html">How We Work</a></p>
      </div>
      <img src="{s['image']}" alt="{s['image_alt']}">
    </div>
  </section>

  <section class="section">
    <div class="container two-col">
      <div class="reveal"><div class="eyebrow">The Service</div><h2 style="margin:16px 0 18px">What this involves</h2>{intro}</div>
      <div class="suitable reveal"><h3>Who this is for</h3><ul class="tick-list">{suitable}</ul></div>
    </div>
  </section>

  <section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
    <div class="container">
      <div class="section-head reveal"><div class="eyebrow">Included</div><h2 style="margin-top:18px">What is <em>included</em></h2></div>
      <div class="detail-list reveal" style="max-width:920px">{included}</div>
    </div>
  </section>
  {extra_html(s["extra"])}

  <section class="section">
    <div class="container">
      <div class="section-head reveal"><div class="eyebrow">How It Unfolds</div><h2 style="margin-top:18px">The working <em>process</em></h2></div>
      <div class="process-grid four reveal">
        <div class="step"><div class="step-num">1</div><h3>Conversation</h3><p>You tell us about the book and where it stands. We ask the questions that shape an honest scope.</p></div>
        <div class="step"><div class="step-num">2</div><h3>Agreement</h3><p>A clear written scope and quotation: services, deliverables, timeline, and review rounds.</p></div>
        <div class="step"><div class="step-num">3</div><h3>The Work</h3><p>The craft itself, with progress shared at agreed milestones rather than silence until the end.</p></div>
        <div class="step"><div class="step-num">4</div><h3>Review and Delivery</h3><p>You review, we revise within scope, and final files are delivered prepared and checked.</p></div>
      </div>
    </div>
  </section>

  <section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line)">
    <div class="container">
      <div class="section-head reveal"><div class="eyebrow">Deliverables</div><h2 style="margin-top:18px">What you <em>receive</em></h2></div>
      <div class="deliverables reveal">{deliverables}</div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head reveal"><div class="eyebrow">Related Work</div><h2 style="margin-top:18px">From the <em>portfolio</em></h2><p class="lead">Studio concept projects showing the flavour of this work. Client projects are shared only with permission.</p></div>
      <div class="book-grid" id="relatedGrid">{portfolio_cards}</div>
    </div>
  </section>

  <section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
    <div class="container">
      <div class="section-head reveal" style="margin-left:auto;margin-right:auto;text-align:center"><div class="eyebrow center">Good Questions</div><h2 style="margin-top:18px">Frequently Asked <em>Questions</em></h2></div>
      <div class="reveal">{faq_html(s["faqs"])}</div>
      <p class="text-center" style="margin-top:48px"><a class="btn btn-dark" href="contact.html?service={s['key']}">Discuss Your Project</a></p>
    </div>
  </section>
  {cta()}
</main>
"""
    html = head(f"{s['title']} | Inkforge Studio", s["short"]) + header("services.html") + body + footer()
    write(s["file"], html)

def services_overview():
    rows = ""
    for s in SERVICES:
        rows += f"""<a class="service-row" href="{s['file']}"><span class="service-num">{s['num']}</span><h3>{s['title']}</h3><p>{s['short']}</p><span class="service-arrow" aria-hidden="true">→</span></a>"""
    body = f"""
<main id="main">
  <section class="page-hero paper"><div class="container">
    <nav class="crumbs"><a href="index.html">Home</a><span>/</span>Services</nav>
    <div class="eyebrow">Our Services</div>
    <h1 style="margin:18px 0 18px">Everything between <em>first draft and finished book.</em></h1>
    <p class="lead">Five areas of craft that work together around a single manuscript. Start with one, combine several, or let an assessment map the whole journey for you.</p>
  </div></section>
  <section class="section dark"><div class="container">
    <div class="service-index">{rows}</div>
    <div class="note-box reveal" style="margin-top:52px;background:var(--forest-2,#1B2F28);border-color:rgba(248,245,238,.2);color:#E9E4D8"><strong style="color:#fff">Not sure which service your book needs?</strong> That is exactly what a manuscript assessment is for. Send us a short description of where the book stands, and we will recommend a sensible order of work before you commit to anything.</div>
    <p style="margin-top:36px"><a class="btn btn-bronze" href="contact.html">Ask for Guidance</a></p>
  </div></section>
  <section class="section">
    <div class="container">
      <div class="section-head reveal"><div class="eyebrow">How Services Connect</div><h2 style="margin-top:18px">A typical book\'s journey through <em>the studio</em></h2></div>
      <div class="process-grid reveal">
        <div class="step"><div class="step-num">1</div><h3>Assess and Edit</h3><p>Structure first, then sentences, then accuracy. The text becomes the book it means to be.</p></div>
        <div class="step"><div class="step-num">2</div><h3>Design</h3><p>A cover and interior designed around the finished text and its intended readers.</p></div>
        <div class="step"><div class="step-num">3</div><h3>Format</h3><p>Print and digital interiors built edition by edition, with spine and margins calculated.</p></div>
        <div class="step"><div class="step-num">4</div><h3>Prepare</h3><p>Files checked against KDP, IngramSpark, or Lulu requirements before upload.</p></div>
        <div class="step"><div class="step-num">5</div><h3>Proof and Publish</h3><p>Physical proof copies read and approved, then the book goes out into the world.</p></div>
      </div>
      <p class="text-center" style="margin-top:52px"><a class="link-arrow" href="process.html">See Our Full Process <span aria-hidden="true">→</span></a></p>
    </div>
  </section>
  {EDITING_TABLE}
  {cta()}
</main>
"""
    html = head("Services | Inkforge Studio", "Editorial services, book design and illustration, formatting, publishing support, and writing support for authors at every stage.") + header("services.html") + body + footer()
    write("services.html", html)

def process_page():
    stages = [
        ("Discovery", "Understanding your book before anything else happens", ["A conversation about the manuscript, its audience, and what publication means to you", "Your questions answered in plain language, with no obligation to proceed", "An initial sense of which services the book may need"], "A shared understanding of the project and its goals."),
        ("Assessment", "Reading honestly, then recommending sensibly", ["Review of your manuscript sample or full draft, according to the agreed scope", "A written recommendation: which editing or design passes are needed, and in what order", "A clear, itemized quotation with deliverables defined before work begins"], "A quotation you can evaluate calmly, and a plan with no surprises."),
        ("Creation and Refinement", "The craft work itself, done with care", ["Editing, designing, illustrating, or formatting according to the agreed scope", "Progress shared at agreed milestones, with questions raised as they arise", "Your voice and decisions respected throughout every pass"], "Work in progress you can see, question, and approve as it develops."),
        ("Review", "Collaborating on the details together", ["Tracked changes, design proofs, or draft layouts presented for your review", "A structured conversation about every suggestion, with no pressure to accept blindly", "Agreed revisions implemented carefully within the project scope"], "A version of the book that carries your approval on every page."),
        ("Delivery", "Finished files, prepared and checked", ["Final files exported and checked against printer and platform specifications", "A clear summary of what each file is for and what happens next", "Your complete project files returned to you, ready for proofing or publication"], "A book ready for its proof copy, its platform, and its readers."),
    ]
    blocks = ""
    for i, (title, sub, bullets, outcome) in enumerate(stages, 1):
        lis = "".join(f"<li>{b}</li>" for b in bullets)
        img_side = i % 2 == 0
        text = f"""<div class="reveal"><div class="eyebrow">Stage {i} of 5</div><h2 style="margin:16px 0 8px">{title}</h2><p class="serif" style="font-style:italic;font-size:22px;color:var(--bronze-dark);margin-bottom:18px">{sub}</p><ul class="tick-list">{lis}</ul><div class="note-box" style="margin-top:26px"><strong>Outcome:</strong> {outcome}</div></div>"""
        imgs = ["assets/images/editorial-dusk.jpg", "assets/images/writing-hand.jpg", "assets/images/open-pages-light.jpg", "assets/images/books-stack.jpg", "assets/images/library-tall.jpg"]
        alts = ["A dim editorial desk with a lamp and books", "A hand writing with a fountain pen", "An open book in warm light", "A stack of hardcover books", "Tall library shelves full of books"]
        image = f'<img class="reveal" style="width:100%;aspect-ratio:4/3.2;object-fit:cover" loading="lazy" src="{imgs[i-1]}" alt="{alts[i-1]}">'
        cols = f"{image}{text}" if img_side else f"{text}{image}"
        blocks += f'<div class="split-img-text" style="margin-bottom:84px">{cols}</div>'
    body = f"""
<main id="main">
  <section class="page-hero paper"><div class="container">
    <nav class="crumbs"><a href="index.html">Home</a><span>/</span>Our Process</nav>
    <div class="eyebrow">Our Process</div>
    <h1 style="margin:18px 0 18px">Five stages from manuscript <em>to finished book.</em></h1>
    <p class="lead">Publishing can feel like a maze of unfamiliar steps. Ours is deliberately simple: understand the book, agree on the work, do it carefully, review it together, and deliver files that are ready for the real world.</p>
  </div></section>
  <section class="section"><div class="container">
    <div class="process-grid reveal" style="margin-bottom:90px">
      <div class="step"><div class="step-num">1</div><h3>Discovery</h3><p>Your manuscript, goals, audience, and expectations.</p></div>
      <div class="step"><div class="step-num">2</div><h3>Assessment</h3><p>Review and a recommended, itemized scope.</p></div>
      <div class="step"><div class="step-num">3</div><h3>Creation and Refinement</h3><p>Editing, designing, illustrating, or formatting.</p></div>
      <div class="step"><div class="step-num">4</div><h3>Review</h3><p>Collaboration and agreed revisions.</p></div>
      <div class="step"><div class="step-num">5</div><h3>Delivery</h3><p>Final, checked files ready for publication.</p></div>
    </div>
    {blocks}
    <div class="note-box reveal"><strong>A note on timelines.</strong> Every book is different, so we agree on a realistic timeline in writing during assessment, based on word count, services, and review rounds. If anything changes along the way, you hear it from us early and plainly, never as a surprise at the deadline.</div>
    <p class="text-center" style="margin-top:52px"><a class="btn btn-dark" href="contact.html">Begin with Discovery</a></p>
  </div></section>
  {cta()}
</main>
"""
    html = head("Our Process | Inkforge Studio", "The five stages of working with Inkforge Studio: discovery, assessment, creation and refinement, review, and delivery of publication-ready files.") + header("process.html") + body + footer()
    write("process.html", html)

def portfolio_page():
    chips = [("all", "All Projects"), ("christian-fiction", "Christian Fiction"), ("nonfiction", "Nonfiction"), ("memoir", "Memoir"), ("children", "Children's Picture Books"), ("romance", "Romance"), ("fantasy", "Fantasy"), ("poetry", "Poetry"), ("devotional", "Devotionals"), ("journal-workbook", "Journals and Workbooks")]
    chip_html = "".join(f'<button class="chip{" active" if i==0 else ""}" data-filter="{v}">{l}</button>' for i, (v, l) in enumerate(chips))
    body = f"""
<main id="main">
  <section class="page-hero paper"><div class="container">
    <nav class="crumbs"><a href="index.html">Home</a><span>/</span>Portfolio</nav>
    <div class="eyebrow">Portfolio</div>
    <h1 style="margin:18px 0 18px">A library of <em>books in the making.</em></h1>
    <p class="lead">Cover, interior, and editorial concept projects across the genres we serve. Each project is clearly labelled: client work appears here only with permission, and studio concepts are marked as such.</p>
  </div></section>
  <section class="section">
    <div class="container">
      <form class="search-box" role="search" onsubmit="return false">
        <input type="search" id="portfolioSearch" placeholder="Search titles, genres, or services…" aria-label="Search portfolio">
        <button type="submit" aria-label="Search">Search</button>
      </form>
      <div class="filters" role="group" aria-label="Filter projects by genre">{chip_html}</div>
      <p class="meta" id="portfolioCount" aria-live="polite"></p>
      <div class="book-grid reveal in" id="portfolioGrid" style="margin-top:26px"></div>
      <div class="no-results" id="noResults"><h3 style="margin-bottom:10px">No projects match that search</h3><p>Try a different genre, or clear the search box to browse the full library.</p></div>
      <noscript><div class="note-box" style="margin-top:40px">The portfolio gallery is interactive. Please enable JavaScript to browse projects, or browse titles by genre using the links in our <a href="services.html" style="color:var(--bronze-dark);font-weight:600">service pages</a>.</div></noscript>
      <div class="note-box" style="margin-top:64px"><strong>Your book could be next.</strong> Client manuscripts and covers are confidential by default and are shared here only with explicit permission. If you would like to discuss a project, a conversation costs nothing and commits you to nothing. <a class="link-arrow" href="contact.html" style="margin-left:10px">Start a Project <span aria-hidden="true">→</span></a></div>
    </div>
  </section>
  {cta()}
</main>
"""
    html = head("Portfolio | Inkforge Studio", "Browse Inkforge Studio portfolio projects across Christian fiction, memoir, fantasy, poetry, devotionals, children's books, and more. Filter by genre and view project details.") + header("portfolio.html") + body + footer()
    write("portfolio.html", html)

def project_shell():
    body = """
<main id="main">
  <div id="projectDetail">
    <div class="container" style="padding:90px 0;text-align:center"><h1>Portfolio Project</h1><p class="lead" style="margin-top:14px">Loading project details…</p><noscript><p class="hint">Project details need JavaScript enabled. Return to the <a href="portfolio.html">portfolio</a> to browse titles.</p></noscript></div>
  </div>
  <section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line)">
    <div class="container text-center">
      <div class="eyebrow center">Your Book Belongs Here Too</div>
      <h2 style="margin:16px 0 14px">Have a manuscript in mind?</h2>
      <p class="lead" style="max-width:640px;margin:0 auto 30px">Tell us where it stands and what kind of help it needs. We will reply with honest next steps.</p>
      <a class="btn btn-dark" href="contact.html">Tell Us About Your Book</a>
    </div>
  </section>
</main>
"""
    html = head("Project | Inkforge Studio", "View project details from the Inkforge Studio portfolio, including services provided and deliverables.") + header("portfolio.html") + body + footer()
    write("portfolio-project.html", html)

def insights_page():
    chips = [("all", "All Topics"), ("Editing", "Editing"), ("Formatting", "Formatting"), ("Design", "Design"), ("Self-Publishing", "Self-Publishing"), ("Writing Craft", "Writing Craft")]
    chip_html = "".join(f'<button class="chip{" active" if i==0 else ""}" data-cat="{v}">{l}</button>' for i, (v, l) in enumerate(chips))
    body = f"""
<main id="main">
  <section class="page-hero paper"><div class="container">
    <nav class="crumbs"><a href="index.html">Home</a><span>/</span>Insights</nav>
    <div class="eyebrow">Insights</div>
    <h1 style="margin:18px 0 18px">Notes from the <em>editorial desk.</em></h1>
    <p class="lead">Practical, honest guides for authors at every stage: editing explained plainly, formatting demystified, and the common mistakes that are easiest to avoid once someone points them out.</p>
  </div></section>
  <section class="section">
    <div class="container">
      <form class="search-box" role="search" onsubmit="return false">
        <input type="search" id="articleSearch" placeholder="Search articles…" aria-label="Search articles">
        <button type="submit" aria-label="Search">Search</button>
      </form>
      <div class="filters" role="group" aria-label="Filter articles by category">{chip_html}</div>
      <div class="article-grid" id="articlesGrid"></div>
      <div class="no-results" id="noArticles"><h3 style="margin-bottom:10px">No articles match that search</h3><p>Try a different term, or browse all topics above.</p></div>
      <noscript><div class="note-box" style="margin-top:40px">Article browsing is interactive. Please enable JavaScript, or contact us and we will happily point you to the right guide.</div></noscript>
    </div>
  </section>
  {cta()}
</main>
"""
    html = head("Insights | Inkforge Studio", "Guides for authors on editing, formatting, cover design, KDP preparation, children's books, and self-publishing, from Inkforge Studio.") + header("insights.html") + body + footer()
    write("insights.html", html)

def article_shell():
    body = """
<main id="main">
  <div id="articleDetail">
    <div class="container" style="padding:90px 0;text-align:center"><h1>Insights Article</h1><p class="lead" style="margin-top:14px">Loading article…</p><noscript><p class="hint">Articles need JavaScript enabled. Return to <a href="insights.html">Insights</a> to browse.</p></noscript></div>
  </div>
</main>
"""
    html = head("Article | Inkforge Studio", "An Inkforge Studio guide for authors on editing, formatting, design, and publishing.") + header("insights.html") + body + footer()
    write("article.html", html)

def contact_page():
    service_checks = ""
    for label, hint in [
        ("Editorial Services", "Developmental, line, copyediting, proofreading, assessment"),
        ("Book Design and Illustration", "Covers, interiors, children's illustration, mockups"),
        ("Book Formatting", "Paperback, hardcover, eBook, Canva, journals"),
        ("Publishing Support", "KDP, IngramSpark, Lulu preparation and guidance"),
        ("Writing and Content Support", "Ghostwriting, blurbs, biographies, refinement"),
    ]:
        service_checks += f'<label class="check"><input type="checkbox" name="services" value="{label}"><span><strong>{label}</strong><br><span class="hint">{hint}</span></span></label>'
    body = f"""
<main id="main">
  <section class="page-hero paper"><div class="container">
    <nav class="crumbs"><a href="index.html">Home</a><span>/</span>Contact</nav>
    <div class="eyebrow">Contact</div>
    <h1 style="margin:18px 0 18px">Tell us about <em>your book.</em></h1>
    <p class="lead">Whether your manuscript is finished, nearly there, or still an idea taking shape, this form starts the conversation. A thoughtful reply will follow, with honest next steps and no pressure.</p>
  </div></section>

  <section class="section">
    <div class="container form-shell">
      <aside class="contact-aside reveal">
        <div><div class="eyebrow">Prefer Email?</div><h3 class="mt">Write to us directly</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p class="hint" style="margin-top:8px">You are welcome to skip the form and simply write. A few sentences about your book are plenty to begin.</p></div>
        <div><h3>What happens next</h3><p>We read every inquiry personally. Expect a reply that acknowledges your project specifically, outlines sensible next steps, and explains costs and timelines honestly before any work is agreed.</p></div>
        <div><h3>Manuscript privacy</h3><p>Please do not attach a full manuscript to your first message. If a sample is useful, we will tell you exactly what to send and how it will be handled. Your work remains your copyright at all times.</p></div>
        <div><h3>New authors welcome</h3><p>First book? Partial draft? Perfectly normal starting points. Questions are welcome at every stage, and plain language is our house rule.</p></div>
      </aside>

      <div class="form-card reveal">
        <div class="eyebrow">Project Inquiry</div>
        <h2 style="margin:14px 0 10px;font-size:2.8rem">Start your project</h2>
        <p class="hint" style="margin-bottom:32px">Fields marked <span style="color:var(--bronze-dark)">*</span> help us reply well. Please be as honest as you like about budget and timeline; there are no wrong answers, only the right scope for your book.</p>
        <form id="inquiryForm" novalidate>
          <div class="form-grid">
            <div class="field"><label for="f_name">Full Name <span>*</span></label><input type="text" id="f_name" name="full_name" autocomplete="name" required><p class="err" role="alert"></p></div>
            <div class="field"><label for="f_email">Email Address <span>*</span></label><input type="email" id="f_email" name="email" autocomplete="email" required><p class="err" role="alert"></p></div>
            <div class="field"><label for="f_title">Book Title <span>*</span></label><input type="text" id="f_title" name="book_title" placeholder="A working title is fine"><p class="err" role="alert"></p></div>
            <div class="field"><label for="f_genre">Book Genre <span>*</span></label>
              <select id="f_genre" name="genre" required>
                <option value="">Select a genre…</option>
                <option>Novel / Fiction</option><option>Christian Fiction</option><option>Romance</option><option>Fantasy / Science Fiction</option>
                <option>Memoir / Biography</option><option>Nonfiction</option><option>Poetry</option><option>Children's Picture Book</option>
                <option>Devotional</option><option>Journal / Workbook</option><option>Other</option>
              </select><p class="err" role="alert"></p></div>
            <div class="field"><label for="f_wordcount">Word Count</label><input type="number" id="f_wordcount" name="word_count" min="0" placeholder="Approximate is fine"><p class="err" role="alert"></p></div>
            <div class="field"><label for="f_status">Current Manuscript Status <span>*</span></label>
              <select id="f_status" name="manuscript_status" required>
                <option value="">Select status…</option>
                <option>Idea stage, not yet writing</option><option>Partial draft in progress</option><option>Complete first draft</option>
                <option>Draft has been edited before</option><option>Ready for design or formatting</option><option>Previously published, revising or redesigning</option>
              </select><p class="err" role="alert"></p></div>
            <div class="field full" id="servicesField"><span class="legend">Required Services <span>*</span></span><span class="hint">Select all that may apply. We will help you narrow the scope.</span>
              <div class="checks">{service_checks}</div><p class="err" role="alert"></p></div>
            <div class="field"><label for="f_platform">Preferred Publishing Platform <span>*</span></label>
              <select id="f_platform" name="platform" required>
                <option value="">Select a platform…</option>
                <option>Amazon KDP</option><option>IngramSpark</option><option>Lulu</option><option>Multiple platforms</option><option>Not decided yet</option>
              </select><p class="err" role="alert"></p></div>
            <div class="field"><label for="f_budget">Estimated Budget <span>*</span></label>
              <select id="f_budget" name="budget" required>
                <option value="">Select a range…</option>
                <option>Under $500</option><option>$500 to $1,500</option><option>$1,500 to $3,000</option><option>$3,000 to $5,000</option><option>$5,000 or more</option><option>Not sure yet; please advise</option>
              </select><p class="err" role="alert"></p></div>
            <div class="field"><label for="f_date">Desired Completion Date</label><input type="date" id="f_date" name="desired_date"><p class="hint">Flexible is a perfectly good answer.</p></div>
            <div class="field"><label for="f_file">Manuscript or Reference File <span style="text-transform:none;letter-spacing:0">(optional)</span></label><input type="file" id="f_file" name="reference_file" accept=".pdf,.doc,.docx,.txt,.md"><p class="hint">Up to 10 MB. If email delivery is used, please attach the file to your outgoing email. For a first conversation, a short sample is usually enough.</p><p class="err" role="alert"></p></div>
            <div class="field full"><label for="f_desc">About Your Project <span>*</span></label><textarea id="f_desc" name="project_description" placeholder="Tell us about the book: what it is, who it is for, where it stands, and what kind of help you imagine it needs."></textarea><p class="err" role="alert"></p></div>
            <div class="field full"><label class="consent"><input type="checkbox" id="f_consent" required><span>I consent to Inkforge Studio using the details and file I provide here solely to respond to this inquiry and discuss a possible project. I understand my manuscript remains my copyright and will be treated confidentially. <span>*</span></span></label><p class="err" role="alert"></p></div>
          </div>
          <input type="text" name="company_website" class="honeypot" tabindex="-1" autocomplete="off" aria-hidden="true">
          <button type="submit" class="btn btn-dark" id="submitBtn" style="margin-top:30px"><span class="spinner" aria-hidden="true"></span><span>Send Project Inquiry</span></button>
          <p class="hint" style="margin-top:16px">Submitting prepares your inquiry for email delivery to {EMAIL}. Protected by validation and a spam check. Please review our <a href="privacy.html" style="color:var(--bronze-dark);font-weight:600">Privacy Policy</a> for how your information is handled.</p>
          <div class="form-status" id="formStatus" role="status" aria-live="polite"></div>
        </form>
      </div>
    </div>
  </section>
  {cta()}
</main>
"""
    html = head("Contact and Project Inquiry | Inkforge Studio", f"Tell Inkforge Studio about your book. Editing, design, formatting, and publishing support for authors. Email {EMAIL} or complete the project inquiry form.") + header("contact.html") + body + footer()
    write("contact.html", html)

def legal_pages():
    privacy = f"""
<main id="main">
  <section class="page-hero paper"><div class="container"><nav class="crumbs"><a href="index.html">Home</a><span>/</span>Privacy Policy</nav><div class="eyebrow">Privacy Policy</div><h1 style="margin:18px 0 10px">How we handle <em>your information.</em></h1><p class="lead">Plainly stated, because trust matters when someone sends you a manuscript.</p></div></section>
  <section class="section"><div class="container legal">
    <h2>What we collect</h2>
    <p>When you complete the project inquiry form or email us, you may provide your name, email address, book details, genre, word count, manuscript status, requested services, platform preference, budget range, desired timeline, project description, and optionally a manuscript or reference file.</p>
    <h2>How we use it</h2>
    <p>We use this information solely to respond to your inquiry, discuss a possible project, prepare quotations, and, if we work together, to carry out the agreed services. We do not sell your information, and we do not add you to marketing lists without your permission.</p>
    <h2>Manuscripts and confidentiality</h2>
    <p>Your manuscript remains your copyright at all times. Any manuscript material you share with us is treated as confidential, is accessed only by the people working on your project, and is never published, shared, or used for any other purpose. We recommend sharing only a sample at the inquiry stage.</p>
    <h2>How inquiries are delivered</h2>
    <p>This website does not yet operate its own submission server. When you submit the inquiry form, your details are prepared in your own email application, addressed to {EMAIL}, and are sent only when you choose to send that email. Copies you make for your own records remain under your control.</p>
    <h2>Retention and deletion</h2>
    <p>Inquiry emails are kept so we can continue the conversation they began. If you would like your inquiry email or any files deleted, email us at {EMAIL} and we will confirm deletion.</p>
    <h2>Your choices</h2>
    <ul><li>Ask what information we hold about you</li><li>Correct any detail that is inaccurate</li><li>Request deletion of your inquiry and files</li><li>Withdraw consent for further contact at any time</li></ul>
    <p>To exercise any of these, write to <a href="mailto:{EMAIL}" style="color:var(--bronze-dark);font-weight:600">{EMAIL}</a>.</p>
    <h2>Changes to this policy</h2>
    <p>If our practices change, this page will be updated and the change noted here. Substantive changes affecting manuscripts will be communicated to active clients directly.</p>
    <p class="hint" style="margin-top:30px">Last updated: December 2026.</p>
  </div></section>
</main>
"""
    write("privacy.html", head("Privacy Policy | Inkforge Studio", "How Inkforge Studio handles inquiry information and manuscripts, including confidentiality, retention, and your choices.") + header("") + privacy + footer())
    terms = f"""
<main id="main">
  <section class="page-hero paper"><div class="container"><nav class="crumbs"><a href="index.html">Home</a><span>/</span>Terms of Service</nav><div class="eyebrow">Terms of Service</div><h1 style="margin:18px 0 10px">Working together, <em>clearly understood.</em></h1><p class="lead">The principles that govern projects with Inkforge Studio, stated before any work begins.</p></div></section>
  <section class="section"><div class="container legal">
    <h2>Your manuscript and rights</h2>
    <p>You retain full ownership and copyright of your manuscript and finished book at all times. Inkforge Studio claims no rights over your work beyond delivering the services agreed with you. Client work is never displayed in our portfolio without your explicit permission.</p>
    <h2>Scope and quotations</h2>
    <p>Each project is defined in a written quotation agreed before work begins, covering services, deliverables, review rounds, and timeline. Work outside that scope is quoted separately and never added silently to an invoice.</p>
    <h2>Revisions</h2>
    <p>Editing and design engagements include the review rounds stated in your quotation. Suggestions are delivered for your approval, and final decisions on your text and design remain yours. Additional revision rounds can be arranged where needed.</p>
    <h2>Payment</h2>
    <p>Payment terms, including any deposit schedule, are stated in your quotation. Final print and digital files are delivered to your chosen recipients once the agreed balances for completed stages are settled, unless otherwise agreed in writing.</p>
    <h2>Confidentiality</h2>
    <p>Manuscripts, ideas, and inquiry details shared with the studio are treated as confidential and used only for your project. This obligation continues after a project ends.</p>
    <h2>Platforms and third parties</h2>
    <p>We prepare files to the specifications of platforms and printers such as Amazon KDP, IngramSpark, and Lulu. Final approval of proof copies and the decision to publish rest with you, and platform policies may change after delivery.</p>
    <h2>Website content</h2>
    <p>The text, design, and imagery on this website belong to Inkforge Studio unless otherwise noted. Concept projects in the portfolio are labelled as concepts and do not represent published client books.</p>
    <h2>Contact</h2>
    <p>Questions about these terms are welcome at <a href="mailto:{EMAIL}" style="color:var(--bronze-dark);font-weight:600">{EMAIL}</a>.</p>
    <p class="hint" style="margin-top:30px">Last updated: December 2026.</p>
  </div></section>
</main>
"""
    write("terms.html", head("Terms of Service | Inkforge Studio", "Terms governing work with Inkforge Studio, including manuscript ownership, scope, revisions, payment, and confidentiality.") + header("") + terms + footer())

def not_found():
    body = """
<main id="main">
  <section class="container notfound">
    <div class="big" aria-hidden="true">404</div>
    <h1>This page seems to have wandered off.</h1>
    <p class="lead" style="max-width:560px;margin:0 auto 34px">Even good books have missing pages. Let us take you back to a chapter that exists.</p>
    <p style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="btn btn-dark" href="index.html">Return Home</a><a class="btn" href="insights.html">Browse Insights</a></p>
  </section>
</main>
"""
    write("404.html", head("Page Not Found | Inkforge Studio", "The page you requested could not be found. Return to the Inkforge Studio home page or browse our guides for authors.") + header("") + body + footer())

def sitemap_and_robots():
    # Change BASE to the production domain before deploying.
    BASE = "https://inkforgestudio.com"
    pages = ["index.html", "about.html", "services.html", "service-editorial.html", "service-design.html", "service-formatting.html", "service-publishing.html", "service-writing.html", "portfolio.html", "portfolio-project.html", "process.html", "insights.html", "article.html", "contact.html", "privacy.html", "terms.html"]
    urls = "".join(f"  <url><loc>{BASE}/{p}</loc></url>\n" for p in pages)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    print("built sitemap.xml and robots.txt")

if __name__ == "__main__":
    home_page()
    about_page()
    services_overview()
    for s in SERVICES:
        service_page(s)
    process_page()
    portfolio_page()
    project_shell()
    insights_page()
    article_shell()
    contact_page()
    legal_pages()
    not_found()
    sitemap_and_robots()
    print("Site generation complete.")
