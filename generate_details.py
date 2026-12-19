#!/usr/bin/env python3
"""Generates static portfolio project and article pages from assets/js/data.js,
and injects static cards into the home, portfolio, insights, and service pages.
Run after build_site.py:  python3 build_site.py && python3 generate_details.py"""
import importlib.util
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote_plus

OUT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build_site", OUT / "build_site.py")
bs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bs)


def load_data():
    script = (
        "const fs=require('fs');global.window={};"
        "eval(fs.readFileSync('assets/js/data.js','utf8'));"
        "console.log(JSON.stringify(window.INKFORGE_DATA))"
    )
    out = subprocess.run(["node", "-e", script], cwd=str(OUT), capture_output=True, text=True, timeout=30)
    if out.returncode != 0:
        raise RuntimeError(f"Could not read data.js via node: {out.stderr[:400]}")
    return json.loads(out.stdout)


def safe_desc(text):
    return text.replace('"', "'").replace("\n", " ")


def cover_html(p):
    return (
        f'<div class="book-cover {p["coverClass"]}">'
        f'<div class="cover-top">{p["coverTop"]}</div>'
        f'<div><div class="cover-title">{p["coverTitle"]}</div></div>'
        f'<div class="cover-bottom">Inkforge Studio · Concept</div></div>'
    )


def project_card_html(p):
    return (
        f'<article class="book-card"><a href="project-{p["slug"]}.html" aria-label="View project: {p["title"]}">{cover_html(p)}</a>'
        f'<div class="book-meta"><div class="genre">{p["genreLabel"]}</div>'
        f'<h3><a href="project-{p["slug"]}.html">{p["title"]}</a></h3><p>{p["short"]}</p>'
        f'<span class="concept-tag">{p["status"]}</span></div></article>'
    )


def article_card_html(a):
    return (
        f'<article class="article-card"><a class="img-wrap" href="article-{a["slug"]}.html">'
        f'<img src="{a["image"]}" alt="" loading="lazy"></a>'
        f'<div class="meta cat">{a["category"]}<span class="dot">·</span>{a["minutes"]} min read</div>'
        f'<h3><a href="article-{a["slug"]}.html">{a["title"]}</a></h3><p>{a["excerpt"]}</p>'
        f'<p class="mt"><a class="link-arrow" href="article-{a["slug"]}.html">Read Article <span aria-hidden="true">→</span></a></p></article>'
    )


def static_project_page(p):
    services = "".join(f"<li>{s}</li>" for s in p["services"])
    deliverables = "".join(f"<li>{s}</li>" for s in p["deliverables"])
    before = "".join(f"<li>{s}</li>" for s in p["before"])
    after = "".join(f"<li>{s}</li>" for s in p["after"])
    inquiry = f'contact.html?genre={quote_plus(p["genreLabel"])}&book={quote_plus(p["title"])}'
    body = f"""
<main id="main">
  <nav class="crumbs container" style="padding-top:44px"><a href="portfolio.html">Portfolio</a><span>/</span>{p['genreLabel']}</nav>
  <div class="project-layout container" style="padding:18px 0 0">
    <div class="project-cover">{cover_html(p)}
      <p class="hint mt" style="text-align:center;max-width:420px;margin-left:auto;margin-right:auto">Cover shown as a studio concept presentation. Client work is shared only with permission.</p>
    </div>
    <div>
      <div class="eyebrow">{p['genreLabel']}</div>
      <h1 style="margin:16px 0 14px">{p['title']}</h1>
      <p class="lead">{p['long']}</p>
      <h3 style="margin-top:30px">Services provided</h3>
      <ul class="tick-list">{services}</ul>
      <h3 style="margin-top:30px">What was delivered</h3>
      <ul class="tick-list">{deliverables}</ul>
      <span class="concept-tag" style="margin-top:22px">{p['status']}</span>
      <div style="margin-top:28px;display:flex;gap:14px;flex-wrap:wrap">
        <a class="btn btn-dark" href="{inquiry}">Start a Similar Project</a>
        <a class="btn" href="portfolio.html">Back to Portfolio</a>
      </div>
    </div>
  </div>
  <section class="section">
    <div class="container">
      <div class="section-head"><div class="eyebrow">Interior Preview</div><h2 style="margin-top:16px">How the pages feel</h2><p class="lead">{p['interiorNote']}</p></div>
      <div class="interior-preview"><div><h4>Chapter Opening</h4><div class="text-lines"></div></div><div><h4>Body Pages</h4><div class="text-lines"></div></div></div>
      <p class="hint mt">Interior shown as a typographic concept preview.</p>
    </div>
  </section>
  <section style="padding-bottom:100px">
    <div class="container">
      <div class="section-head"><div class="eyebrow">Before and After</div><h2 style="margin-top:16px">What changed</h2></div>
      <div class="ba">
        <div class="ba-box before"><h3>Before</h3><ul>{before}</ul></div>
        <div class="ba-box"><h3>After</h3><ul>{after}</ul></div>
      </div>
    </div>
  </section>
  {bs.cta()}
</main>
"""
    title = f"{p['title']} | Inkforge Studio"
    return bs.head(title, safe_desc(p["short"])) + bs.header("portfolio.html") + body + bs.footer()


def static_article_page(a, articles):
    sections = ""
    for s in a["sections"]:
        sections += f"<h2>{s['h']}</h2>" + "".join(f"<p>{par}</p>" for par in s["p"])
    related = [x for x in articles if x["slug"] != a["slug"] and x["category"] == a["category"]]
    related += [x for x in articles if x["slug"] != a["slug"] and x["category"] != a["category"]]
    related_html = "".join(article_card_html(x) for x in related[:3])
    body = f"""
<main id="main">
  <div class="container">
    <nav class="crumbs" style="padding-top:44px"><a href="insights.html">Insights</a><span>/</span>{a['category']}</nav>
    <div style="max-width:860px">
      <div class="eyebrow">{a['category']}</div>
      <h1 style="margin:18px 0 16px">{a['title']}</h1>
      <p class="meta">{a['minutes']} min read<span class="dot">·</span>Inkforge Studio</p>
    </div>
    <img class="article-hero-img" src="{a['image']}" alt="">
    <div class="prose">{sections}
      <div class="note-box" style="margin-top:44px"><strong>Thinking about your own manuscript?</strong><br>Every project begins with a conversation. Tell us where your book stands and what kind of help it needs, and we will reply with honest next steps. <a class="link-arrow mt" href="contact.html">Start Your Project <span aria-hidden="true">→</span></a></div>
    </div>
    <div class="related">
      <div class="section-head"><div class="eyebrow">Keep Reading</div><h2 style="margin-top:16px">Related Articles</h2></div>
      <div class="article-grid">{related_html}</div>
    </div>
  </div>
  <div style="height:90px"></div>
  {bs.cta()}
</main>
"""
    title = f"{a['title']} | Inkforge Studio"
    return bs.head(title, safe_desc(a["excerpt"])) + bs.header("insights.html") + body + bs.footer()


def inject_static_cards(data):
    projects = {p["slug"]: p for p in data["projects"]}

    def replace_in(filename, old, new):
        path = OUT / filename
        if not path.exists():
            print("skip missing", filename)
            return
        text = path.read_text(encoding="utf-8")
        if old in text:
            path.write_text(text.replace(old, new), encoding="utf-8")
            print("static cards injected:", filename)
        else:
            print("marker not found in", filename)

    picks = ["stillwater-grace", "milo-finds-the-moon", "poems-for-the-quiet-hours"]
    featured = "".join(project_card_html(projects[s]) for s in picks if s in projects)
    replace_in("index.html", '<div class="book-grid reveal" id="featuredGrid"></div>',
               f'<div class="book-grid reveal" id="featuredGrid">{featured}</div>')
    latest = "".join(article_card_html(a) for a in data["articles"][:3])
    replace_in("index.html", '<div class="article-grid reveal" id="latestArticles"></div>',
               f'<div class="article-grid reveal" id="latestArticles">{latest}</div>')
    all_projects = "".join(project_card_html(p) for p in data["projects"])
    replace_in("portfolio.html", '<div class="book-grid reveal in" id="portfolioGrid" style="margin-top:26px"></div>',
               f'<div class="book-grid reveal in" id="portfolioGrid" style="margin-top:26px">{all_projects}</div>')
    all_articles = "".join(article_card_html(a) for a in data["articles"])
    replace_in("insights.html", '<div class="article-grid" id="articlesGrid"></div>',
               f'<div class="article-grid" id="articlesGrid">{all_articles}</div>')

    # Service pages: replace JS placeholder cards with static cards.
    for path in sorted(OUT.glob("service-*.html")):
        text = path.read_text(encoding="utf-8")

        def repl(m):
            p = projects.get(m.group(1))
            return project_card_html(p) if p else m.group(0)

        new_text = re.sub(r'<div class="book-card" data-portfolio-card="([^"]+)"></div>', repl, text)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            print("static related cards injected:", path.name)


def extend_sitemap(data):
    path = OUT / "sitemap.xml"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    base_match = re.search(r"<loc>(https://[^<]+)/index\.html</loc>", text)
    base = base_match.group(1) if base_match else "https://inkforgestudio.com"
    extra = []
    for p in data["projects"]:
        url = f"{base}/project-{p['slug']}.html"
        if url not in text:
            extra.append(f"  <url><loc>{url}</loc></url>\n")
    for a in data["articles"]:
        url = f"{base}/article-{a['slug']}.html"
        if url not in text:
            extra.append(f"  <url><loc>{url}</loc></url>\n")
    if extra:
        text = text.replace("</urlset>", "".join(extra) + "</urlset>")
        path.write_text(text, encoding="utf-8")
        print(f"sitemap extended with {len(extra)} static pages")


def main():
    data = load_data()
    for p in data["projects"]:
        bs.write(f"project-{p['slug']}.html", static_project_page(p))
    for a in data["articles"]:
        bs.write(f"article-{a['slug']}.html", static_article_page(a, data["articles"]))
    inject_static_cards(data)
    extend_sitemap(data)
    print("Static detail generation complete.")


if __name__ == "__main__":
    main()
