"""Shared layout, navigation and the recreated platform screens for the Finpulse marketing site."""
APP = "https://app.finpulse.co.uk"
SIGNUP_F = APP + "/sign-up/founder"
SIGNUP_I = APP + "/sign-up/investor"
SIGNIN = APP + "/sign-in"

LOGO = ('<svg viewBox="0 0 660 440" aria-hidden="true"><circle cx="220" cy="220" r="220" fill="#881bf5"/>'
        '<circle cx="540" cy="220" r="120" fill="#fe822d"/><path pathLength="1" d="M308 220H385L405 168L440 270L463 220H503" fill="none" '
        'stroke="#fff" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/></svg>')
FLAG = ('<svg viewBox="0 0 60 40" aria-hidden="true"><rect width="60" height="40" fill="#012169"/>'
        '<path d="M0 0L60 40M60 0L0 40" stroke="#fff" stroke-width="8"/><path d="M0 0L60 40M60 0L0 40" stroke="#c8102e" stroke-width="3"/>'
        '<path d="M30 0V40M0 20H60" stroke="#fff" stroke-width="13"/><path d="M30 0V40M0 20H60" stroke="#c8102e" stroke-width="7"/></svg>')

ICONS = {
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "lock": '<rect x="4" y="10" width="16" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "check": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "path": '<circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="6" r="2.5"/><path d="M7.5 18H14a4 4 0 0 0 0-8h-4a4 4 0 0 1 0-8h6.5" transform="translate(0 4) scale(1 .78)"/>',
}


def ico(name):
    return f'<span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name].replace(".5", ".5")}</svg></span>'


MENU = [
    ("For founders", "founder", "founders.html", "Build the business. Organise the fundraising around it.",
     "Prepare in private, choose your conversations and keep looking after investors once the round is over.",
     [("Founder overview", "The whole journey, from first profile to shareholder updates", "founders.html"),
      ("Prepare", "Profile, figures, pitch and documents, built in private", "readiness.html"),
      ("Connect", "Investors whose stated criteria fit your round", "discovery.html#founders"),
      ("Engage", "Messages, meetings and a board for every conversation", "engagement.html"),
      ("Close", "Terms, commitments and signed documents per investor", "closing.html#founders"),
      ("Manage", "Shareholder records, updates and reporting requests", "investor-relations.html#founders")]),
    ("For investors", "investor", "investors.html", "Understand the business before deciding on the conversation.",
     "A consistent way to explore companies, choose who to speak to and stay informed about the ones you back.",
     [("Investor overview", "How Finpulse fits the way you invest", "investors.html"),
      ("Discover", "Visible founders set against your own criteria", "discovery.html#investors"),
      ("Evaluate", "Comparable profiles, with what is checked and what is claimed", "discovery.html#evaluate"),
      ("Engage", "One page per company for messages, files and notes", "engagement.html"),
      ("Close", "Your own terms and documents, seen only by you and the founder", "closing.html#investors"),
      ("Manage", "Reporting you set, updates you review, portfolio in context", "investor-relations.html#portfolio")]),
    ("Features", "investor", "features.html", "Six parts of one workspace.",
     "Explore by the job you are trying to get done. Each page shows the real screens and the limits.",
     [("Investment readiness", "Profile, Blueprint, Financial hub, pitch, funding", "readiness.html"),
      ("Discovery and matching", "Criteria, filters, comparison, introductions", "discovery.html"),
      ("Engagement and pipeline", "Relationship pages, messages, meetings, invites", "engagement.html"),
      ("Data rooms and document control", "File-level access, NDAs, codes, viewing records", "data-room.html"),
      ("Fundraising and closing", "Rounds, commitments and private deal records", "closing.html"),
      ("Investor relations and portfolio", "Updates, reporting, certificates, portfolio", "investor-relations.html")]),
    ("Pricing", "founder", "pricing.html", "Start free. Pay when the work calls for it.",
     "Three founder plans. The investor workspace is currently free.",
     [("Founder plans", "Free, Manage and Raise, monthly or annual", "pricing.html#founder-plans"),
      ("Investor workspace", "Currently free", "pricing.html#investors"),
      ("Compare plans", "What each subscription includes, line by line", "pricing.html#compare"),
      ("Billing questions", "Changing plan, cancelling, VAT", "pricing.html#billing")]),
    ("Resources", "investor", "faq.html", "Answers before you sign up.",
     "Plain answers on visibility, matching, verification and documents.",
     [("Frequently asked questions", "Visibility, matching, documents, plans", "faq.html"),
      ("Trust and verification", "What is checked, what you control, what we do not claim", "trust.html"),
      ("Get help", "Contact Finpulse about an account, billing or privacy", "contact.html")]),
    ("Company", "investor", "about.html", "Two sides. One pulse.",
     "Why Finpulse exists and what it believes about fundraising.",
     [("About Finpulse", "Purpose, vision, mission and values", "about.html"),
      ("For organisations", "Accelerators, angel networks, universities and advisers", "organisations.html"),
      ("Contact", "Accounts, organisations and privacy questions", "contact.html"),
      ("Terms of use", "Opens in the Finpulse app", APP + "/terms"),
      ("Privacy notice", "Opens in the Finpulse app", APP + "/privacy")]),
]


LEAD = ["Founder overview", "Investor overview", "See all features", "See pricing", "Read the FAQ", "About Finpulse"]


def header():
    lis = ""
    for i, (label, side, href, lead, sub, links) in enumerate(MENU):
        ll = "".join(f'<li><a href="{h}"><strong>{t}</strong><span>{d}</span></a></li>' for t, d, h in links)
        lis += (f'<li data-side="{side}"><a class="nav-btn" href="{href}" aria-expanded="false" aria-controls="mega{i}">{label}<span class="chev" aria-hidden="true"></span></a>'
                f'<div class="mega" id="mega{i}"><div class="wrap"><div class="mega-in glass"><div class="mega-lead"><h3>{lead}</h3><p>{sub}</p>'
                f'<a class="textlink" href="{href}">{LEAD[i]}</a></div><ul class="mega-links">{ll}</ul></div></div></div></li>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap"><div class="hdr-in glass">
<a class="brand" href="index.html" aria-label="Finpulse home">{LOGO}<span>Finpulse</span></a>
<nav aria-label="Main"><ul class="nav" id="mainnav">{lis}</ul></nav>
<div class="hdr-right">
<span class="uk" title="Built for UK businesses and investors worldwide">{FLAG}UK</span>
<a class="btn btn-ghost btn-sm" href="{SIGNIN}">Sign in</a>
<div class="signup-wrap" data-side="investor"><a class="btn btn-primary btn-sm" href="{APP}/" data-signup aria-expanded="false" aria-controls="chooser">Sign up</a>
<div class="chooser glass" id="chooser" role="group" aria-label="Choose how you will use Finpulse"><h3>How will you use Finpulse?</h3>
<a class="choice" data-side="founder" href="{SIGNUP_F}"><i></i><span><strong>I'm a founder</strong><span>Get investor-ready and run your raise. Free to start.</span></span></a>
<a class="choice" data-side="investor" href="{SIGNUP_I}"><i></i><span><strong>I'm an investor</strong><span>Find, assess and track companies. Currently free.</span></span></a>
<p class="small muted" style="margin:12px 6px 2px">Already have an account? <a href="{SIGNIN}">Sign in</a></p></div></div>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mainnav"><span></span></button>
</div></div></div></header>'''


def footer():
    cols = [
        ("Founders", [("Founder overview", "founders.html"), ("Investment readiness", "readiness.html"), ("Fundraising and closing", "closing.html"), ("Investor relations", "investor-relations.html#founders"), ("Founder plans", "pricing.html#founder-plans")]),
        ("Investors", [("Investor overview", "investors.html"), ("Discovery and matching", "discovery.html#investors"), ("Data rooms", "data-room.html"), ("Portfolio", "investor-relations.html#portfolio"), ("Join as an investor", SIGNUP_I)]),
        ("Platform", [("All features", "features.html"), ("Engagement and pipeline", "engagement.html"), ("Pricing", "pricing.html"), ("Trust and verification", "trust.html"), ("Sign in", SIGNIN)]),
        ("Company", [("About", "about.html"), ("For organisations", "organisations.html"), ("FAQ", "faq.html"), ("Contact", "contact.html"), ("Terms of use", APP + "/terms"), ("Privacy notice", APP + "/privacy"), ("Cookie notice", APP + "/cookie-notice")]),
    ]
    ch = "".join(f'<div><h2 class="fh">{t}</h2><ul>{"".join(f"<li><a href={chr(34)}{h}{chr(34)}>{l}</a></li>" for l, h in ls)}</ul></div>' for t, ls in cols)
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-grid"><div class="stack"><a class="brand" href="index.html">{LOGO}<span>Finpulse</span></a>
<p class="muted" style="max-width:30ch">The fundraising and investor relations workspace for UK businesses and investors worldwide.</p>
<p style="font-weight:600;letter-spacing:-.02em">Two sides. One pulse.</p></div>{ch}</div>
<div class="legal">
<p class="riskline"><strong>Risk warning.</strong> Investing in early-stage companies is high risk: you may lose all the money you invest, shares are hard to sell, and dividends are rare.</p>
<p class="riskline">Finpulse is software: a fundraising and investor relations workspace for founders and investors. It does not give investment, tax or legal advice.</p>
<dl class="co">
<div><dt>Company</dt><dd>Finpulse Solutions Limited<br>Registered in England and Wales</dd></div>
<div><dt>Company number</dt><dd>15698118</dd></div>
<div><dt>Located</dt><dd>Edinburgh, Scotland</dd></div>
<div><dt>ICO registration</dt><dd>ZC260216</dd></div>
<div><dt>Contact us</dt><dd><a href="mailto:info@finpulse.co.uk">info@finpulse.co.uk</a></dd></div>
<div><dt>Find us on</dt><dd><a href="https://www.linkedin.com/company/finpulse-solutions" rel="noopener">LinkedIn</a></dd></div>
</dl>
<p class="copy">© 2026 Finpulse Solutions Limited. All rights reserved.</p>
</div></div></footer>'''


SAMPLE_NOTE = '<p class="sample-note"><i aria-hidden="true"></i>Sample data, for illustration.</p>'


def page(fname, title, desc, body, search=None, scripts=""):
    search = search or desc
    if '<div class="win"' in body:   # one notice beside the first screen; a page that already places one (the home hero) keeps a phone-only copy here
        note = SAMPLE_NOTE.replace('class="sample-note"', 'class="sample-note m-only"') if SAMPLE_NOTE in body else SAMPLE_NOTE
        body = body.replace('<div class="win"', note + '<div class="win"', 1)
    return f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<link rel="preload" href="fonts/sora-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css"></head>
<body>{header()}
<main id="main" style="position:relative"><svg class="thread" aria-hidden="true" width="60"></svg>
{body}
</main>{footer()}<script src="site.js" defer></script><script src="live.js" defer></script>{scripts}</body></html>'''


def sample():
    return ""   # the notice now sits beside the first screen on each page (SAMPLE_NOTE)


def cta_pair(primary="both"):
    return (f'<div class="cta-row"><a class="btn btn-primary" data-side="founder" href="{SIGNUP_F}">Join as a founder</a>'
            f'<a class="btn btn-primary" data-side="investor" href="{SIGNUP_I}">Join as an investor</a></div>')


def closing_band(h="Before the round. During the round. Beyond the round.",
                 p="Whether you are building a business or trying to understand one, Finpulse gives you a place to organise the work around the people involved."):
    return f'''<section class="sec-tight"><div class="wrap"><div class="band stack-lg" data-beat="both"><h2>{h}</h2><p class="lede">{p}</p>{cta_pair()}
<p class="micro">Free to start for founders. The investor workspace is currently free.</p>
<p class="also">Not ready to join? <a href="features.html">Explore the product</a><a href="pricing.html">See pricing</a><a href="organisations.html">Talk about a partnership</a></p></div></div></section>'''


def faq(items):
    return '<div class="faq">' + "".join(f'<details class="glass"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'


# ------------------------------------------------------------------ recreated platform screens
def win(side, title, crumb, body, rail=1, tilt=True):
    r = "".join(f'<i{" class=on" if i == rail else ""}></i>' for i in range(6))
    return (f'<div class="win" data-side="{side}"{" data-tilt" if tilt else ""}><div class="win-body"><div class="rail" aria-hidden="true"><b></b>{r}</div>'
            f'<div class="pane"><div class="pane-top"><p class="h4">{title}</p><span class="crumb">{crumb}</span></div>{body}</div></div></div>')


FACES = {  # drawn portraits for the sample people: skin, hair, top, hair style
    "MO": ("#8d5a3b", "#1d1320", "#fe822d", "bun"), "DR": ("#e2b18c", "#3b2a20", "#881bf5", "short"),
    "PN": ("#c68b5e", "#15101c", "#a855f7", "long"), "TB": ("#f0c9a8", "#b5651d", "#ffa25c", "short"),
    "AR": ("#a86e48", "#221626", "#ef6c12", "long"),
}
HAIR = {
    "short": '<path d="M12.5 15.5c-.6-6.2 3-9.8 7.5-9.8s8.1 3.6 7.5 9.8c-1.4-3.2-4-4.7-7.5-4.7s-6.1 1.5-7.5 4.7z"/>',
    "long": '<path d="M11.8 27V15.5c0-6.2 3.6-9.8 8.2-9.8s8.2 3.6 8.2 9.8V27c-1.6-2-2.2-5.4-2.2-9.6-2.2-.2-5-1.7-6-4.2-1 2.5-3.8 4-6 4.2 0 4.2-.6 7.6-2.2 9.6z"/>',
    "bun": '<circle cx="20" cy="5.5" r="3.6"/><path d="M12.5 15.5c-.6-6.2 3-9.8 7.5-9.8s8.1 3.6 7.5 9.8c-1.4-3.2-4-4.7-7.5-4.7s-6.1 1.5-7.5 4.7z"/>',
}


def face(key):
    skin, hair, top, style = FACES[key]
    return (f'<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="20" fill="{top}" opacity=".16"/>'
            f'<path d="M5 40c.5-8.5 6.5-12.5 15-12.5S34.5 31.5 35 40z" fill="{top}"/><rect x="16.8" y="21" width="6.4" height="9" rx="3.2" fill="{skin}"/>'
            f'<ellipse cx="20" cy="16.5" rx="7.2" ry="8.2" fill="{skin}"/><g fill="{hair}">{HAIR[style]}</g></svg>')


def who(ini, name, sub, cls=""):
    av = f'<span class="av face">{face(ini)}</span>' if ini in FACES else f'<span class="av {cls}">{ini}</span>'
    return f'<div class="who">{av}<div><strong>{name}</strong><span>{sub}</span></div></div>'


def s_readiness():
    rows = "".join(f'<div class="rowx"><span>{a}</span><span class="tag {c}">{b}</span></div>' for a, b, c in [
        ("At a glance", "Done", "ok"), ("Founder and team", "Done", "ok"), ("Purpose of funds", "Done", "ok"),
        ("Pitch deck", "Done", "ok"), ("Business blueprint", "4 of 6 topics", "acc"), ("Financial hub", "Optional", "")])
    return win("founder", "Profile strength", "Tidewell Ltd", f'''<div class="g2">
<div class="card"><div class="rowx" style="justify-content:flex-start;gap:14px"><div class="ring act-ring" style="--v:82"><span>82</span></div>
<div><div class="tag ok">Intro-ready</div><p style="margin-top:8px;font-size:.8rem">70 makes you intro-ready. The rest strengthens your profile.</p></div></div>
<div class="rowx" style="margin-top:14px;padding-top:12px;border-top:1px solid var(--line)"><span><strong>Visible to investors</strong><br><span class="muted" style="font-size:.76rem">Off until you switch it on</span></span><span class="sw on act-sw" role="img" aria-label="On"></span></div></div>
<div class="card"><p class="h5">What makes up your score</p><div class="rows">{rows}</div></div></div>''', 1)


def s_finhub():
    hs = [34, 38, 41, 47, 52, 55, 61, 66]
    fs = [72, 79, 86, 95]
    bars = "".join(f'<i style="height:{h}%"></i>' for h in hs) + "".join(f'<i class="f" style="height:{h}%"></i>' for h in fs)
    return win("founder", "Financial hub", "Overview", f'''<div class="g3" style="margin-bottom:10px">
<div class="card"><p class="h5">Revenue, last 12 months</p><div class="num">£184,200</div><span class="tag">Entered by you</span></div>
<div class="card"><p class="h5">Gross margin</p><div class="num">71%</div><span class="tag">From your figures</span></div>
<div class="card"><p class="h5">Cash runway</p><div class="num">9 months</div><span class="tag">From your figures</span></div></div>
<div class="card"><div class="rowx"><p class="h5" style="margin:0">Monthly revenue</p><span><span class="tag acc">Actual</span> <span class="tag">Your projection</span></span></div>
<div class="bars act-bars" role="img" aria-label="Bar chart: eight months of actual revenue rising from £11,900 to £23,100, then four projected months">{bars}</div>
<div class="axis"><span>May</span><span>Aug</span><span>Dec</span><span>Apr 2027</span></div></div>''', 2)


def s_funding():
    al = "".join(f'<div><div class="rowx"><span>{n}</span><strong>{p}%</strong></div><div class="meter"><i style="width:{p}%"></i></div></div>'
                 for n, p in [("Product and engineering", 45), ("Sales and marketing", 30), ("Operations", 15), ("Working capital", 10)])
    return win("founder", "Funding", "Purpose of funds and dilution", f'''<div class="g2">
<div class="card"><p class="h5">Raising £450,000 for</p><div class="stack" style="gap:10px">{al}</div></div>
<div class="card"><p class="h5">Dilution calculator (a scenario, not a valuation)</p>
<table class="t"><thead><tr><th>Holder</th><th class="n">Before</th><th class="n">After</th></tr></thead><tbody>
<tr><td>Maya Okafor</td><td class="n">85.00%</td><td class="n">72.25%</td></tr>
<tr><td>Existing holders</td><td class="n">15.00%</td><td class="n">12.75%</td></tr>
<tr><td>New investors</td><td class="n">0.00%</td><td class="n">15.00%</td></tr></tbody></table>
<p class="note" style="margin-top:10px">£450,000 at a pre-money valuation of £2,550,000 that you entered.</p></div></div>''', 2)


def s_deck():
    sw = "".join(f'<div class="rowx"><span><strong>{a}</strong><br><span class="muted" style="font-size:.76rem">{b}</span></span><span class="sw {c}" role="img" aria-label="{"On" if c else "Off"}"></span></div>'
                 for a, b, c in [("Share link", "Investors with a valid statement", "on"), ("Public to signed-in users", "Hides the ask slide from some viewers", ""), ("Allow downloads", "View only while this is off", "")])
    return win("founder", "Pitch", "Share link", f'''<div class="g2"><div class="card"><p class="h5">Who can open your deck</p><div class="rows">{sw}</div></div>
<div class="card"><p class="h5">Who's looking</p><table class="t"><thead><tr><th>Viewer</th><th>Opened</th></tr></thead><tbody>
<tr><td>Daniel Reyes</td><td>10 Dec, 14:02</td></tr><tr><td>Priya Nair</td><td>9 Dec, 09:40</td></tr><tr><td>Calder Row Angels</td><td>7 Dec, 17:15</td></tr></tbody></table>
<div class="rowx" style="margin-top:10px"><span class="muted">Deck views</span><strong>14</strong></div></div></div>''', 3)


def s_calendar():
    return win("founder", "Compliance calendar", "Tidewell Ltd", '''<div class="card"><div class="rows">
<div class="rowx"><span><strong>Confirmation statement</strong><br><span class="muted" style="font-size:.76rem">Due 14 February 2027</span></span><span class="tag warn">In 65 days</span></div>
<div class="rowx"><span><strong>Annual accounts</strong><br><span class="muted" style="font-size:.76rem">Due 30 September 2027</span></span><span class="tag">In 293 days</span></div>
<div class="rowx"><span><strong>Reminders</strong><br><span class="muted" style="font-size:.76rem">30, 14 and 3 days before each date</span></span><span class="sw on" role="img" aria-label="On"></span></div></div>
<p class="note"><span class="tag src">Companies House</span> Dates read from the public register.</p></div>''', 4)


def _icard(ini, name, sub, match, ver, extra, cls="p"):
    v = '<span class="tag ok">Verified</span>' if ver else '<span class="tag">Not yet verified</span>'
    return f'<div class="card"><div class="rowx">{who(ini, name, sub, cls)}<span class="num" style="font-size:1.2rem">{match}%</span></div><div class="rowx" style="margin-top:10px">{v}<span class="muted" style="font-size:.74rem">{extra}</span></div></div>'


def s_discover():
    return win("founder", "Discover investors", "Matched to your raise", '<div class="rowx" style="margin-bottom:10px"><span class="seg"><span class="on">Verified</span><span>Not yet verified</span></span><span class="tag">75% or better</span></div><div class="stack act-list" style="gap:10px">'
               + _icard("DR", "Daniel Reyes", "Angel investor, climate and B2B software", 86, True, "Asks for: problem and solution, traction")
               + _icard("CR", "Calder Row Angels", "Angel network, pre-seed and seed", 78, True, "Asks for: team overview")
               + _icard("PN", "Priya Nair", "Angel investor, operations-led businesses", 76, True, "Asks for: purpose of funds") + '</div>', 3)


def s_dealflow():
    chips = "".join(f'<span class="tag acc">{c}</span> ' for c in ["Sector: climate", "Stage: revenue", "Raise: £250k to £1m", "UK"])
    return win("investor", "Deal flow", "Against your criteria", f'<div style="margin-bottom:10px">{chips}</div><div class="stack act-list" style="gap:10px">'
               + _icard("TW", "Tidewell Ltd", "Water analytics for commercial buildings", 86, True, "Raising £450,000", "o")
               + _icard("LS", "Loomstead Ltd", "Repair logistics for outdoor clothing", 74, True, "Raising £300,000", "o")
               + _icard("PW", "Parcelwise", "Shared lockers for rural deliveries", 61, False, "Raising £250,000", "o") + '</div>', 1)


def s_compare():
    return win("investor", "Compare", "Up to three founders", '''<div class="card"><table class="t"><thead><tr><th><span class="sr">Fact</span></th><th>Tidewell</th><th>Loomstead</th><th>Parcelwise</th></tr></thead><tbody>
<tr><td class="muted">Stage</td><td>Revenue</td><td>Revenue</td><td>Pre-revenue</td></tr>
<tr><td class="muted">Raising</td><td>£450,000</td><td>£300,000</td><td>£250,000</td></tr>
<tr><td class="muted">Team</td><td>6 people</td><td>4 people</td><td>Just the founder</td></tr>
<tr><td class="muted">Revenue, 12 months</td><td>£184,200</td><td>£96,500</td><td class="muted">Not entered</td></tr>
<tr><td class="muted">Company record</td><td><span class="tag src">Companies House</span></td><td><span class="tag src">Companies House</span></td><td><span class="tag">No company yet</span></td></tr>
<tr><td class="muted">Identity</td><td><span class="tag ok">Verified</span></td><td><span class="tag ok">Verified</span></td><td><span class="tag">Not yet verified</span></td></tr>
</tbody></table></div>''', 1)


def s_intro():
    return win("founder", "Introductions", "Request from an investor", f'''<div class="card">{who("DR", "Daniel Reyes", "Angel investor · 86% match · Verified", "p")}
<p class="h5" style="margin-top:14px">He asks to see, before deciding</p><div class="rows">
<div class="rowx"><span>Problem and solution</span><span class="tag ok">Ready to send</span></div>
<div class="rowx"><span>Traction summary</span><span class="tag ok">Ready to send</span></div>
<div class="rowx"><span>Pitch deck</span><span class="tag">Your choice to attach</span></div></div>
<div class="rowx" style="margin-top:14px"><span class="muted" style="font-size:.76rem">Answer by 18 December</span><span><span class="tag">Decline</span> <span class="tag acc">Accept</span></span></div></div>''', 3)


def s_pipeline():
    cols = [("Requested", ['<div class="tile moving">Fennick Ventures<small>Sent 2 days ago</small></div>']),
            ("Connected", ['<div class="tile">Priya Nair<small>Meeting 16 Dec</small></div>']),
            ("Data room shared", ['<div class="tile">Daniel Reyes<small>Opened 3 files</small></div>', '<div class="tile">Calder Row Angels<small>NDA signed</small></div>']),
            ("Closing", []), ("Invested", [])]
    return win("founder", "Introductions", "Your pipeline", '<div class="board">' + "".join(
        f'<div class="col"><p class="h5">{n}</p>{"".join(t)}</div>' for n, t in cols) + '</div><p class="note">Cards move when something happens: a request is accepted, a file is shared, a round opens.</p>', 3)


def s_relationship(side="founder"):
    name, sub, cls = ("Daniel Reyes", "Angel investor · Connected since 2 Dec", "p") if side == "founder" else ("Tidewell Ltd", "Maya Okafor · Connected since 2 Dec", "o")
    tabs = "".join(f'<span{" class=on" if t == "Timeline" else ""}>{t}</span>' for t in ["Overview", "Messages", "Data room", "Deal", "Notes", "Timeline"])
    tl = "".join(f'<li><time>{t}</time>{e}</li>' for t, e in [
        ("2 Dec", "Introduction accepted"), ("3 Dec", "NDA marked signed by both sides"),
        ("5 Dec", "Financial forecast shared, view only"), ("9 Dec", "Meeting held. Three times offered, one chosen"),
        ("10 Dec", "Customer contracts folder shared after a question about churn")])
    note = "Private note, seen only by you: wants monthly cash figures after investing." if side == "founder" else "Private note, seen only by you: strong retention, ask about the two largest contracts."
    return win(side, name, sub, f'<div class="tabs">{tabs}</div><div class="g2"><div class="card"><ul class="tl act-list">{tl}</ul></div><div class="stack" style="gap:10px"><div class="card"><p class="h5">Next</p><strong>Call, 16 Dec at 10:30</strong><p style="font-size:.78rem" class="muted">Video link added by you</p></div><div class="card" style="background:#fffaf0"><p class="h5">My notes</p><p style="font-size:.8rem">{note}</p></div></div></div>', 3)


def s_meeting():
    return win("investor", "Meetings", "Tidewell Ltd", '''<div class="card"><p class="h5">Maya offered three times. Pick one.</p><div class="rows">
<div class="rowx"><span>Tuesday 15 December, 14:00</span><span class="tag">Choose</span></div>
<div class="rowx"><span><strong>Wednesday 16 December, 10:30</strong></span><span class="tag ok">Chosen</span></div>
<div class="rowx"><span>Thursday 17 December, 16:00</span><span class="tag">Choose</span></div></div>
<div class="rowx" style="margin-top:12px;padding-top:12px;border-top:1px solid var(--line)"><span class="muted">Video link</span><span class="tag src">Added by Maya</span></div></div>''', 4)


def s_permissions():
    return f'''<div class="win" data-side="founder" id="pd"><div class="win-body"><div class="rail" aria-hidden="true"><b></b><i></i><i></i><i></i><i class="on"></i><i></i><i></i></div>
<div class="pane"><div class="pane-top"><p class="h4">Financial forecast 2027.xlsx</p><span class="crumb">Data room · Financials</span></div>
<div class="demo"><div class="card demo-set"><div><p class="h5">Sharing with</p><span class="seg" role="group" aria-label="Investor"><button type="button" data-rcp="daniel" aria-pressed="true">Daniel Reyes</button><button type="button" data-rcp="priya" aria-pressed="false">Priya Nair</button></span></div>
<div><p class="h5">What they can do</p><span class="seg" role="group" aria-label="Access"><button type="button" data-access="none" aria-pressed="true">No access</button><button type="button" data-access="view" aria-pressed="false">View only</button><button type="button" data-access="comment" aria-pressed="false">Comment</button><button type="button" data-access="download" aria-pressed="false">Download</button></span></div>
<div><div class="demo-row"><div><strong>Needs an NDA</strong><span>Opens only once an NDA is signed by both sides</span></div><button type="button" class="sw" role="switch" aria-checked="false" aria-label="Needs an NDA" data-opt="nda"></button></div>
<div class="demo-row"><div><strong>Protect with a code</strong><span>Each person gets their own 6-digit code</span></div><button type="button" class="sw" role="switch" aria-checked="false" aria-label="Protect with a code" data-opt="code"></button></div>
<div class="demo-row"><div><strong>Watermark</strong><span>Viewer's name and the date, on screen and on downloads</span></div><button type="button" class="sw" role="switch" aria-checked="false" aria-label="Watermark" data-opt="wm"></button></div></div></div>
<div class="card" data-side="investor"><p class="h5">What <span data-who>Daniel Reyes</span> sees</p><div class="viewer"><div class="rowx"><div class="file"><i></i><strong>Financial forecast 2027.xlsx</strong></div></div>
<div class="sheet"><b style="width:70%"></b><b style="width:92%"></b><b style="width:55%"></b><b style="width:84%"></b><b style="width:40%"></b><div class="wm"></div></div>
<div class="acts"><span data-act="view">View</span><span data-act="comment">Comment</span><span data-act="download">Download</span></div><div class="gate"></div><div class="nofile"><strong>Nothing here for <span data-first>Daniel</span> yet.</strong><span>The forecast does not appear in his view of the data room, and he is not told it exists.</span></div></div>
<p class="note" aria-live="polite" data-summary></p></div></div></div></div></div>'''


def s_records():
    return win("founder", "Data room", "Who opened what", '''<div class="card"><table class="t"><thead><tr><th>Who</th><th>File</th><th>Opened</th><th class="n">Pages</th></tr></thead><tbody>
<tr><td>Daniel Reyes</td><td>Financial forecast 2027</td><td>10 Dec, 14:10</td><td class="n">All 4 tabs</td></tr>
<tr><td>Daniel Reyes</td><td>Customer contracts</td><td>10 Dec, 14:31</td><td class="n">6 of 9</td></tr>
<tr><td>Calder Row Angels</td><td>Pitch deck</td><td>7 Dec, 17:15</td><td class="n">12 of 14</td></tr>
<tr><td>Priya Nair</td><td>Cap table</td><td class="muted">Not opened yet</td><td class="n muted">None</td></tr></tbody></table></div>''', 4)


def s_invroom():
    f = "".join(f'<div class="rowx"><div class="file{d}"><i></i><span>{n}</span></div><span>{t}</span></div>' for n, d, t in [
        ("Financials", " dir", '<span class="tag acc">View only</span>'), ("Financial forecast 2027.xlsx", "", '<span class="tag acc">View only</span>'),
        ("Customer contracts", " dir", '<span class="tag warn">Needs NDA</span> <span class="tag ok">Signed</span>'), ("Pitch deck.pdf", "", '<span class="tag acc">Download</span> <span class="tag">Save a copy</span>')])
    return win("investor", "Tidewell Ltd", "Shared with you", f'<div class="g2"><div class="card"><p class="h5">Made available by the founder</p><div class="rows">{f}</div></div><div class="card"><p class="h5">Companies House record</p><div class="rows"><div class="rowx"><span>Incorporated</span><span>12 March 2023</span></div><div class="rowx"><span>Status</span><span class="tag ok">Active</span></div><div class="rowx"><span>Accounts</span><span>Filed to 31 Dec 2025</span></div></div><p class="note"><span class="tag src">Companies House</span> Public record, read only.</p></div></div>', 4)


def s_round():
    rows = "".join(f'<tr><td>{n}</td><td class="n">{a}</td><td class="n"><span class="tag {c}">{s}</span></td></tr>' for n, a, s, c in [
        ("Calder Row Angels", "£200,000", "Accepted", "ok"), ("Priya Nair", "£60,000", "Accepted", "ok"),
        ("Daniel Reyes", "£50,000", "Accepted", "ok"), ("Fennick Ventures", "£150,000", "Your decision", "acc")])
    return win("founder", "Closing room", "Seed round · Ordinary shares", f'''<div class="g2"><div class="card"><p class="h5">Accepted so far</p><div class="num">£310,000 <span class="muted" style="font-size:.9rem;font-weight:500">of £450,000</span></div>
<div class="meter act-meter" style="margin:10px 0"><i style="width:69%"></i></div><p class="muted" style="font-size:.78rem">You accept each commitment. Accepted commitments can never total more than the raise.</p></div>
<div class="card"><p class="h5">Each investor's private deal</p><table class="t"><tbody>{rows}</tbody></table></div></div>''', 5)


def s_deal():
    return win("investor", "Your deal with Tidewell Ltd", "Seen only by you and the founder", '''<div class="g2"><div class="card"><p class="h5">Your commitment</p><div class="num">£50,000</div><div style="margin-top:8px"><span class="tag ok">Accepted by the founder</span></div>
<div class="rows" style="margin-top:12px"><div class="rowx"><span class="muted">Instrument</span><span>Ordinary shares</span></div></div></div>
<div class="card"><p class="h5">Documents</p><div class="rows"><div class="rowx"><div class="file"><i></i><span>Term sheet</span></div><span class="tag ok">Signed by both</span></div>
<div class="rowx"><div class="file"><i></i><span>Subscription agreement</span></div><span class="tag warn">With the founder</span></div>
</div></div></div>
<p class="note">Signing happens outside Finpulse. This page keeps the record.</p>''', 5)


def s_ir():
    return win("founder", "Investor relations", "Shareholders and updates", '''<div class="g2"><div class="card"><p class="h5">Shareholders</p><table class="t"><thead><tr><th>Holder</th><th class="n">Shares</th><th class="n">Certificate</th></tr></thead><tbody>
<tr><td>Calder Row Angels</td><td class="n">6,667</td><td class="n"><span class="tag ok">Issued</span></td></tr>
<tr><td>Priya Nair</td><td class="n">2,000</td><td class="n"><span class="tag ok">Issued</span></td></tr>
<tr><td>Daniel Reyes</td><td class="n">1,667</td><td class="n"><span class="tag acc">Issue</span></td></tr></tbody></table></div>
<div class="card"><p class="h5">Requested by your investors</p><div class="rows"><div class="rowx"><span><strong>Monthly update</strong><br><span class="muted" style="font-size:.76rem">Revenue, cash, runway · due 5 January</span></span><span class="tag acc">Fill in</span></div>
<div class="rowx"><span><strong>November update</strong><br><span class="muted" style="font-size:.76rem">Sent to all shareholders</span></span><span class="tag ok">Accepted by 2 of 3</span></div></div></div></div>''', 5)


def s_review():
    return win("investor", "Tidewell Ltd", "November update", '''<div class="card"><div class="rowx" style="margin-bottom:10px"><p class="h5" style="margin:0">Figures the founder submitted</p><span class="tag warn">Not yet reviewed</span></div>
<div class="g3 locked"><div><p class="h5">Revenue</p><div class="num">£21,400</div></div><div><p class="h5">Cash</p><div class="num">£212,000</div></div><div><p class="h5">Runway</p><div class="num">9 months</div></div></div>
<div class="rowx" style="margin-top:14px;padding-top:12px;border-top:1px solid var(--line)"><span class="muted" style="font-size:.78rem">Figures reach your charts only after you accept them.</span><span><span class="tag">Ask a question</span> <span class="tag acc">Accept</span></span></div></div>''', 5)


def s_portfolio():
    bars = "".join(f'<i style="height:{h}%"></i>' for h in [30, 30, 52, 52, 70, 70, 88])
    return win("investor", "Portfolio", "3 companies", f'''<div class="g2"><div class="card"><p class="h5">Amount invested over time</p><div class="bars act-bars" role="img" aria-label="Bar chart: amount invested rising in three steps to £135,000">{bars}</div><div class="axis"><span>2025</span><span>2026</span></div></div>
<div class="card"><p class="h5">Companies</p><div class="rows"><div class="rowx"><span>Tidewell Ltd</span><span class="tag ok">Update accepted</span></div><div class="rowx"><span>Harbour Loop</span><span class="tag warn">Update due</span></div><div class="rowx"><span>Meadowgrid</span><span class="tag">No figure yet</span></div></div></div></div>''', 5)


def s_team():
    rows = "".join(f'<tr><td>{who(i, n, r, "o")}</td><td>{a}</td></tr>' for i, n, r, a in [
        ("MO", "Maya Okafor", "Owner", '<span class="tag acc">Everything</span>'),
        ("TB", "Tom Brandt", "Contributor", '<span class="tag">Financial hub</span> <span class="tag">Data room</span>'),
        ("AR", "Aisha Rahman", "Viewer", '<span class="tag">Pitch</span>')])
    return win("founder", "Settings", "Team and seats", f'<div class="card"><table class="t"><thead><tr><th>Person</th><th>Can open</th></tr></thead><tbody>{rows}</tbody></table></div>', 6)
