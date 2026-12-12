"""Builds the Finpulse marketing website.

    python3 src/build.py            -> ./docs    (the folder GitHub Pages serves at finpulse.co.uk)
    python3 src/build.py --preview  -> ./preview (flat .html files with relative links, for a private preview)
    python3 src/build.py --out=DIR  -> a staging copy (live layout, search engines kept out, no domain file)
    python3 src/build.py --dry=DIR  -> the exact live build written to DIR for inspection (allowed while a draft passage remains)

Pages are written in pages_a.py and pages_b.py; layout, navigation and the recreated product screens are in lib.py.
"""
import pathlib
import re
import shutil
import sys

import pages_a as a
import pages_b as b

SITE = "https://finpulse.co.uk"
SRC = pathlib.Path(__file__).parent
ROOT = SRC.parent
ASSETS = ("site.css", "site.js", "live.js", "hero3d.js", "three.min.js")
PAGES = {
    "index": a.home, "founders": a.founders, "investors": a.investors, "features": b.features, "organisations": b.organisations,
    "readiness": b.readiness, "discovery": b.discovery, "engagement": b.engagement, "data-room": b.dataroom,
    "closing": b.closing, "investor-relations": b.ir, "pricing": b.pricing, "trust": b.trust,
    "about": b.about, "faq": b.faqpage, "contact": b.contact,
}


def url(name):
    return "/" if name == "index" else f"/{name}/"


def for_production(name, html):
    """Clean addresses (/pricing/ not pricing.html), root-relative assets, canonical and sharing tags."""
    def link(m):
        page, frag = m.group(1), m.group(2) or ""
        return f'href="{url(page)}{frag}"'
    html = re.sub(r'href="([a-z-]+)\.html(#[a-z0-9-]+)?"', link, html)
    for f in ASSETS:
        html = html.replace(f'href="{f}"', f'href="/{f}"').replace(f'src="{f}"', f'src="/{f}"')
    html = html.replace('href="fonts/', 'href="/fonts/')
    html = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", html)
    title = re.search(r"<title>(.*?)</title>", html).group(1)
    desc = re.search(r'<meta name="description" content="(.*?)">', html).group(1)
    head = (f'<link rel="canonical" href="{SITE}{url(name)}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Finpulse">\n'
            f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{SITE}{url(name)}">\n'
            f'<meta property="og:image" content="{SITE}/og.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="Finpulse. Two sides. One pulse.">\n<meta name="twitter:card" content="summary_large_image">\n'
            f'<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            f'<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n')
    return html.replace('<link rel="preload"', head + '<link rel="preload"', 1)


def main():
    preview = "--preview" in sys.argv
    test_out = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--out=")), None)   # a production-style build somewhere else, for testing
    dry = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--dry=")), None)        # the exact live build, written elsewhere to be inspected; never served
    test_out = test_out or dry
    out = pathlib.Path(test_out) if test_out else ROOT / ("preview" if preview else "docs")
    built = {name: fn() for name, fn in PAGES.items()}
    drafts = [n for n, h in built.items() if "data-draft" in h]
    if drafts and not preview and not test_out:   # nothing is touched if a page still holds unfinished wording
        raise SystemExit(f"Not built: {', '.join(drafts)} still hold a passage marked as a draft (data-draft). Finish or remove it before building the live site.")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for name, html in built.items():
        if preview:
            (out / f"{name}.html").write_text(html, encoding="utf-8")
        else:
            target = out / "index.html" if name == "index" else out / name / "index.html"
            target.parent.mkdir(exist_ok=True)
            target.write_text(for_production(name, html), encoding="utf-8")
    for f in ASSETS:
        shutil.copy(SRC / f, out / f)
    shutil.copytree(SRC / "fonts", out / "fonts")   # Sora is served from the site itself
    if preview:
        (out / "404.html").write_text(b.notfound(), encoding="utf-8")
        for f in out.glob("*.html"):   # a review copy is never for search engines
            f.write_text(f.read_text(encoding="utf-8").replace("<head>", '<head><meta name="robots" content="noindex,nofollow">', 1), encoding="utf-8")
    if not preview:
        for icon in (SRC / "icons").iterdir():   # the tab icon: the brand mark, in the sizes browsers and phones ask for
            shutil.copy(icon, out / icon.name)
        urls = "".join(f"<url><loc>{SITE}{url(n)}</loc></url>" for n in PAGES)
        (out / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>', encoding="utf-8")
        (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
        (out / "CNAME").write_text("finpulse.co.uk\n", encoding="utf-8")   # GitHub Pages custom domain
        (out / ".nojekyll").write_text("", encoding="utf-8")                # serve the files exactly as they are
        nf = for_production("index", b.notfound())      # a real not-found page, kept out of search results
        nf = re.sub(r'<link rel="canonical"[^>]*>\n<meta property="og:type"[^>]*>\n', '<meta name="robots" content="noindex">\n', nf).replace(f'content="{SITE}/">', f'content="{SITE}/404.html">')
        (out / "404.html").write_text(nf, encoding="utf-8")
        if test_out and not dry:   # staging: keep search engines out, and do not claim the live domain
            (out / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
            (out / "CNAME").unlink()
            for f in out.rglob("*.html"):
                f.write_text(f.read_text(encoding="utf-8").replace("<head>", '<head><meta name="robots" content="noindex,nofollow">', 1), encoding="utf-8")
    print("built", len(PAGES), "pages into", out.name)


if __name__ == "__main__":
    main()
