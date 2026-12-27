"""Interactive versions of platform screens for the product pages. Each one runs locally in the page: nothing is sent anywhere."""
from lib import win, who, face


def s_dilution():
    return win("founder", "Funding", "Dilution calculator", '''<div class="g2" id="dil"><div class="card stack" style="gap:16px">
<div><div class="rowx"><label for="dil-raise"><strong>Amount raised</strong></label><output for="dil-raise" class="num" style="font-size:1.1rem" data-o="raise">£450,000</output></div>
<input type="range" id="dil-raise" min="100000" max="1000000" step="25000" value="450000"></div>
<div><div class="rowx"><label for="dil-pre"><strong>Pre-money valuation</strong></label><output for="dil-pre" class="num" style="font-size:1.1rem" data-o="pre">£2,550,000</output></div>
<input type="range" id="dil-pre" min="500000" max="6000000" step="50000" value="2550000"></div>
<p class="note" style="margin:0">Drag either slider. These are your own what-if figures, not a valuation.</p></div>
<div class="card"><p class="h5">Ownership after the round</p><div class="stackbar" role="img" aria-label="Ownership split"><i data-b="f"></i><i data-b="e"></i><i data-b="n"></i></div>
<table class="t" aria-live="polite"><thead><tr><th>Holder</th><th class="n">Before</th><th class="n">After</th></tr></thead><tbody>
<tr><td><span class="dot f"></span>Maya Okafor</td><td class="n">85.00%</td><td class="n" data-d="f">72.25%</td></tr>
<tr><td><span class="dot e"></span>Existing holders</td><td class="n">15.00%</td><td class="n" data-d="e">12.75%</td></tr>
<tr><td><span class="dot n"></span>New investors</td><td class="n">0.00%</td><td class="n" data-d="n">15.00%</td></tr></tbody></table>
<div class="rowx" style="margin-top:10px"><span class="muted">Post-money valuation</span><strong data-d="post">£3,000,000</strong></div></div></div>''', 2, tilt=False)


def _c(key, ini, name, sub, m, ver, ask, cls="p"):
    v = '<span class="tag ok">Verified</span>' if ver else '<span class="tag">Not yet verified</span>'
    return (f'<div class="card" data-match="{m}" data-ver="{1 if ver else 0}"><div class="rowx">{who(ini, name, sub, cls)}<span class="num" style="font-size:1.2rem">{m}%</span></div>'
            f'<div class="rowx" style="margin-top:10px">{v}<span class="muted" style="font-size:.74rem">{ask}</span></div></div>')


def s_discover_live():
    cards = (_c("dr", "DR", "Daniel Reyes", "Angel investor, climate and B2B software", 86, True, "Asks for: problem and solution, traction")
             + _c("cr", "CR", "Calder Row Angels", "Angel network, pre-seed and seed", 78, True, "Asks for: team overview")
             + _c("pn", "PN", "Priya Nair", "Angel investor, operations-led businesses", 76, True, "Asks for: purpose of funds")
             + _c("fv", "FV", "Fennick Ventures", "Seed fund, software and data", 64, False, "Asks for: traction, pitch deck")
             + _c("ok", "OH", "Orchard Hill Family Office", "Long-term holdings, growth stage", 52, True, "Asks for: team overview"))
    return win("founder", "Discover investors", "Matched to your raise", f'''<div id="disc"><div class="rowx" style="margin-bottom:10px;flex-wrap:wrap">
<span class="seg" role="group" aria-label="Match"><button type="button" data-min="0" aria-pressed="false">Show all</button><button type="button" data-min="50" aria-pressed="false">50% or better</button><button type="button" data-min="75" aria-pressed="true">75% or better</button></span>
<span class="rowx" style="gap:8px"><span style="font-size:.8rem">Verified only</span><button type="button" class="sw" role="switch" aria-checked="true" aria-label="Verified only" data-ver></button></span></div>
<div class="stack" style="gap:10px" data-list>{cards}</div><p class="note" aria-live="polite" data-count></p></div>''', 3, tilt=False)


def s_board_live():
    cols = [("Requested", ['Fennick Ventures|Sent 2 days ago']), ("Connected", ['Priya Nair|Meeting 16 Dec']),
            ("Data room shared", ['Daniel Reyes|Opened 3 files', 'Calder Row Angels|NDA signed']), ("Closing", []), ("Invested", [])]
    h = "".join(f'<div class="col"><p class="h5">{n}</p>{"".join(f"<button type=button class=tile>{t.split(chr(124))[0]}<small>{t.split(chr(124))[1]}</small></button>" for t in ts)}</div>' for n, ts in cols)
    return win("founder", "Introductions", "Your pipeline", f'<div class="board" id="brd">{h}</div><p class="note" aria-live="polite" data-brd-note>In Finpulse a card moves when something happens. Here, select a card to move it on a stage.</p>', 3, tilt=False)


def s_round_live():
    rows = "".join(f'<tr data-amt="{a}" data-state="{s}"><td>{n}</td><td class="n">£{a:,}</td><td class="n" data-cell></td></tr>' for n, a, s in [
        ("Calder Row Angels", 200000, "paid"), ("Priya Nair", 60000, "ok"), ("Daniel Reyes", 50000, "ask"), ("Fennick Ventures", 150000, "ask")])
    return win("founder", "Closing room", "Seed round · Ordinary shares", f'''<div class="g2" id="rd" data-raise="450000"><div class="card"><p class="h5">Accepted so far</p>
<div class="num"><span data-acc>£260,000</span> <span class="muted" style="font-size:.9rem;font-weight:500">of <span data-target>£450,000</span></span></div>
<div class="meter" style="margin:10px 0"><i style="width:58%" data-meter></i></div><p class="muted" style="font-size:.78rem" aria-live="polite" data-msg>Two commitments are waiting for your decision.</p>
<div class="close-step"><label for="rd-day">Date the shares were allotted</label><input type="date" id="rd-day" data-day disabled>
<button type="button" class="btn btn-primary btn-sm" data-close disabled>Record round as closed</button></div>
<p class="muted" style="font-size:.74rem;margin-top:8px">This example is an ordinary share round. With an ASA, a convertible loan note or a SAFE no shares are issued at this point: the instrument is recorded for each investor and converts later.</p></div>
<div class="card"><p class="h5">Each investor's private deal</p><table class="t"><tbody>{rows}</tbody></table></div>
<div class="card docs-card"><div class="rowx"><p class="h5" style="margin:0">Suggested documents</p><span class="tag" data-doc-count>0 documents added</span></div><div class="doc-chips"><button type="button" class="doc-chip" data-doc="Term sheet" aria-pressed="false">Term sheet</button><button type="button" class="doc-chip" data-doc="Investment agreement" aria-pressed="false">Investment agreement</button><button type="button" class="doc-chip" data-doc="Shareholders' agreement" aria-pressed="false">Shareholders' agreement</button><button type="button" class="doc-chip" data-doc="Updated articles" aria-pressed="false">Updated articles</button><button type="button" class="doc-chip" data-doc="Board resolutions" aria-pressed="false">Board resolutions</button><button type="button" class="doc-chip" data-doc="Share certificate" aria-pressed="false">Share certificate</button></div><p class="muted" style="font-size:.74rem;margin-top:8px">A guide, never a requirement. Select one to add it. Signing happens outside Finpulse.</p></div>
<ol class="states"><li><strong>Committed</strong>An investor states what they intend to invest. No money has moved.</li><li><strong>Accepted</strong>The founder accepts it. Accepted commitments never total more than the raise.</li><li><strong>Funds confirmed by the founder</strong>The founder records that the money has arrived. Finpulse does not hold, move or check it.</li><li><strong>Recorded as closed</strong>The founder records the round as closed, once funds are confirmed in every accepted deal, with the date the shares were allotted. No document holds it back.</li></ol></div>''', 5, tilt=False)


def s_review_live():
    bars = "".join(f'<i style="height:{h}%"></i>' for h in [52, 58, 61, 66, 70]) + '<i class="f" style="height:74%" data-newbar></i>'
    return win("investor", "Tidewell Ltd", "November update", f'''<div class="g2" id="rv"><div class="card"><div class="rowx" style="margin-bottom:10px"><p class="h5" style="margin:0">Figures the founder submitted</p><span class="tag warn" data-state>Not yet reviewed</span></div>
<div class="g3 locked" data-figs><div><p class="h5">Revenue</p><div class="num" style="font-size:1.2rem">£21,400</div></div><div><p class="h5">Cash</p><div class="num" style="font-size:1.2rem">£212,000</div></div><div><p class="h5">Runway</p><div class="num" style="font-size:1.2rem">9 months</div></div></div>
<div class="rowx" style="margin-top:14px;padding-top:12px;border-top:1px solid var(--line)"><button type="button" class="btn btn-ghost btn-sm" data-ask>Ask a question</button><button type="button" class="btn btn-primary btn-sm" data-accept>Accept update</button></div>
<p class="note" aria-live="polite" data-rvmsg>Figures reach your charts only after you accept them.</p></div>
<div class="card"><p class="h5">Monthly revenue in your portfolio view</p><div class="bars" role="img" aria-label="Bar chart of accepted monthly revenue, with November waiting for review">{bars}</div><div class="axis"><span>Jun</span><span>Nov</span></div></div></div>''', 5, tilt=False)


def s_report_flow():
    """Home page: a founder's update, the investor's review, and the portfolio chart it feeds once accepted."""
    bars = "".join(f'<i style="height:{h}%"></i>' for h in [52, 58, 61, 66, 70]) + '<i class="f" style="height:74%" data-newbar></i>'
    fig = lambda cls="": f'<div class="g3{cls}"><div><p class="h5">Revenue</p><div class="num">£21,400</div></div><div><p class="h5">Cash</p><div class="num">£212,000</div></div><div><p class="h5">Runway</p><div class="num">9 months</div></div></div>'
    return f'''<div class="flow" id="rv">
<div class="flow-step glass" data-side="founder"><p class="flow-who"><span class="portrait sm">{face("MO")}</span><span><strong>Maya sends the November update</strong>Founder, Tidewell</span></p>
{fig()}<p class="note">Entered once. Each investor receives the figures they asked to see.</p><span class="tag ok">Sent to 3 shareholders</span></div>
<div class="flow-step glass" data-side="investor"><p class="flow-who"><span class="portrait sm">{face("DR")}</span><span><strong>Daniel reviews it</strong>Angel investor</span></p>
<div data-figs class="locked">{fig()}</div><div class="rowx"><span class="tag warn" data-state>Not yet reviewed</span></div>
<div class="flow-acts"><button type="button" class="btn btn-ghost btn-sm" data-ask>Ask a question</button><button type="button" class="btn btn-primary btn-sm" data-accept>Accept update</button></div>
<p class="note" aria-live="polite" data-rvmsg>Figures reach your charts only after you accept them.</p></div>
<div class="flow-step glass" data-side="investor"><p class="flow-who"><span class="portrait sm">{face("DR")}</span><span><strong>Daniel's portfolio</strong>Tidewell, monthly revenue</span></p>
<div class="bars" role="img" aria-label="Bar chart of accepted monthly revenue, with November waiting for review">{bars}</div><div class="axis"><span>Jun</span><span>Nov</span></div>
<p class="note">Charts show figures the founder submitted and the investor accepted. They are not independent valuations.</p></div></div>'''
