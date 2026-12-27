"""The relationship story and the screens added for it (December 2026): one company page that grows with the relationship,
invitations, what investors see before an introduction, due diligence requests, the guided first round, the complete
portfolio, communities and the company journey. Every figure is sample data; each interactive one runs locally (live.js)."""
from lib import win, who, face

# The five moments of a founder and investor relationship, in the order the site tells them.
MOMENTS = [("Meet", "meet"), ("Get to know each other", "know"), ("Agree the deal", "agree"), ("Stay close", "close"), ("Raise again", "again")]


def _tale():
    def li(n, h, stage, lines):
        ps = "".join(f'<p class="rel-line" data-side="{sd}"><span class="portrait xs">{face(k)}</span><span>{t}</span></p>' for k, sd, t in lines)
        return f'<li data-m="{n}"><p class="rel-n">Moment {n} of 5</p><h3>{h}</h3>{ps}<p class="rel-in">{stage}</p></li>'
    return "".join([
        li(1, "An introduction both of them chose.", "In the product: Prepare and Connect for founders, Discover and Evaluate for investors.", [
            ("MO", "founder", "Maya prepares Tidewell in private. She decides what any investor can read before an introduction: her overview, deck and raise are public, her data room is not."),
            ("DR", "investor", "Tidewell is an 86% match with the criteria Daniel set. He reads the public profile and accepts Maya's request.")]),
        li(2, "Questions, documents and meetings, kept together.", "In the product: Engage.", [
            ("DR", "investor", "Daniel keeps one list of the documents he needs for due diligence. Maya sees it once they are connected."),
            ("MO", "founder", "She answers each item by sharing a file on the terms she chooses. They meet on the 16th. Each keeps notes the other never sees.")]),
        li(3, "A private deal inside Maya's round.", "In the product: Close.", [
            ("DR", "investor", "Daniel records a commitment of £50,000. Only he and Maya can open his deal."),
            ("MO", "founder", "Maya accepts it, then records that the money has arrived. Signing and payment happen outside Finpulse.")]),
        li(4, "Shareholder and founder, month after month.", "In the product: Manage.", [
            ("MO", "founder", "Maya records the round as closed and Daniel becomes a shareholder. She sends an update each month from figures she enters once."),
            ("DR", "investor", "Daniel reviews each update. Its figures reach his portfolio charts only after he accepts them.")]),
        li(5, "The next round starts with the people already there.", "In the product: Manage, then Close again.", [
            ("MO", "founder", "Maya opens her next round. Her profile, data room, figures, connections and cap table carry over, and her shareholders are told first."),
            ("DR", "investor", "Daniel sees his share of the new round and records his interest in one step. It is not binding on either of them.")]),
    ])


def _company_window(static=False):
    """Daniel's one page for Tidewell. Tabs appear as the relationship moves on."""
    tabs = "".join(f'<button type="button" data-tab="{k}" data-from="{f}"{" aria-pressed=true" if static and k == "holding" else ""}>{n}</button>'
                   for k, n, f in [("overview", "Overview", 1), ("relationship", "Relationship", 2), ("deal", "Deal", 3), ("holding", "Holding", 4)])
    pub = "".join(f'<div class="rowx"><span>{a}</span><span class="tag {c}">{b}</span></div>' for a, b, c in [
        ("Overview and At a glance", "Public", "ok"), ("Pitch deck and one-pager", "Public", "ok"), ("The raise", "Public", "ok"),
        ("Team", "After introduction", "acc"), ("Data room", "Private", "")])
    overview = f'''<div class="rel-panel g2" data-panel="overview"><div class="card"><div class="rowx"><p class="h5" style="margin:0">Tidewell against your criteria</p><span class="num" style="font-size:1.25rem">86%</span></div>
<p style="font-size:.84rem;margin-top:8px">Clip-on sensors and a dashboard that show a building's water use by floor each hour. 14 paying buildings across Leeds and Manchester.</p>
<div style="margin-top:10px"><span class="tag ok">Verified</span> <span class="tag src">Companies House</span> <span class="tag">Founder-entered</span></div></div>
<div class="card"><p class="h5">What the founder has opened</p><div class="rows">{pub}</div></div></div>'''
    dd = "".join(f'<div class="rowx"><span>{a}</span><span class="tag {c}">{b}</span></div>' for a, b, c in [
        ("Articles of association", "Shared", "ok"), ("Cap table", "Shared", "ok"), ("Management accounts", "Shared", "ok"), ("Customer contracts", "Requested", ""), ("IP assignments", "Shared", "ok")])
    relationship = f'''<div class="rel-panel g2" data-panel="relationship"><div class="card"><div class="rowx"><p class="h5" style="margin:0">Your due diligence list</p><span class="tag acc">4 of 5 shared</span></div><div class="rows" style="margin-top:8px">{dd}</div></div>
<div class="card"><p class="h5">Conversation</p><div class="stack" style="gap:8px"><div class="bub">Could I see the two largest customer contracts before Wednesday?</div>
<div class="bub me">Meeting, 16 December at 10:00. Video link added.</div></div><p class="note" style="margin-top:10px">Your notes on Tidewell are private to you.</p></div></div>'''
    deal = '''<div class="rel-panel g2" data-panel="deal"><div class="card"><p class="h5">Your commitment</p><div class="num">£50,000</div>
<div style="margin-top:8px"><span class="tag ok">Accepted by the founder</span> <span class="tag ok">Funds confirmed by the founder</span></div>
<div class="rows" style="margin-top:12px"><div class="rowx"><span class="muted">Instrument</span><span>Ordinary shares</span></div><div class="rowx"><span class="muted">Round</span><span>Seed</span></div></div></div>
<div class="card"><p class="h5">Closing documents</p><div class="rows"><div class="rowx"><div class="file"><i></i><span>Term sheet</span></div><span class="tag ok">Complete</span></div>
<div class="rowx"><div class="file"><i></i><span>Investment agreement</span></div><span class="tag ok">Complete</span></div></div>
<p class="note" style="margin-top:10px">Seen only by you and the founder. Signing happens outside Finpulse.</p></div></div>'''
    bars = "".join(f'<i style="height:{h}%"></i>' for h in [52, 58, 61, 66, 70, 74])
    follow = '''<div class="card follow" data-follow><div class="rowx"><p class="h5" style="margin:0">Tidewell has opened a new round</p><span class="tag acc">Series A · £1,200,000</span></div>
<div class="rowx" style="margin-top:10px;align-items:flex-end"><div><div class="num">£20,971</div><p class="muted" style="font-size:.76rem;margin-top:4px">You hold 1.75% today. Information only: your share of this round if you kept the same percentage of the company.</p></div>
<button type="button" class="btn btn-primary btn-sm" data-interest>Record your interest</button></div>
<p class="note" aria-live="polite" data-follow-msg style="margin-top:10px">You are never asked or obliged to invest.</p></div>'''
    holding = f'''<div class="rel-panel" data-panel="holding">{"" if static else follow}<div class="g2"><div class="card"><p class="h5">Your holding</p><div class="num">1,666 <span class="muted" style="font-size:.9rem;font-weight:500">shares</span></div>
<div class="rows" style="margin-top:10px"><div class="rowx"><span class="muted">Invested</span><span>£50,000</span></div><div class="rowx"><span class="muted">Share certificate</span><span class="tag ok">Issued</span></div><div class="rowx"><span class="muted">Latest update</span><span class="tag ok">Accepted by you</span></div></div></div>
<div class="card"><p class="h5">Monthly revenue, from updates you accepted</p><div class="bars" role="img" aria-label="Bar chart of six months of accepted revenue figures, rising each month">{bars}</div><div class="axis"><span>Jun</span><span>Nov</span></div></div></div></div>'''
    events = "".join(f'<li data-from="{f}"><b>{d}</b>{t}</li>' for f, d, t in [
        (1, "28 Nov", "Maya asked for an introduction"), (2, "2 Dec", "Introduction accepted"), (2, "3 Dec", "NDA marked signed by both"), (2, "16 Dec", "Meeting held"),
        (3, "14 Jan", "Commitment accepted"), (3, "28 Jan", "Funds confirmed by the founder"), (4, "2 Feb", "Round recorded as closed"), (4, "Monthly", "Updates reviewed and accepted"),
        (5, "Next round", "Shareholders told first")])
    return f'''<div class="win rel-win" data-side="investor"{" data-tilt" if static else ""}><div class="win-body"><div class="rail" aria-hidden="true"><b></b><i></i><i></i><i class="on"></i><i></i><i></i><i></i></div>
<div class="pane"><div class="pane-top"><div class="who"><span class="av o">TW</span><div><strong>Tidewell Ltd</strong><span data-status>{"Shareholder since the seed round" if static else "Introduction requested"}</span></div></div><span class="crumb">Daniel's page for this company</span></div>
<div class="ctabs" role="group" aria-label="Parts of the company page">{tabs}</div>
{overview}{relationship}{deal}{holding}
<ol class="rel-time" aria-label="Timeline with this company">{events}</ol></div></div></div>'''


def s_relationship_story():
    """Home page centrepiece: five moments in Maya and Daniel's relationship, and the one page that grows with it."""
    track = "".join(f'<button type="button" data-go="{n}" aria-pressed="{"true" if n == 1 else "false"}"><i>{n}</i><span>{name}</span></button>' for n, (name, _k) in enumerate(MOMENTS, 1))
    return f'''<div class="rel" id="rel" data-step="1">
<div class="rel-track glass" role="group" aria-label="Five moments in the relationship"><span class="rel-fill" aria-hidden="true"></span>{track}</div>
<div class="rel-body"><div class="rel-left"><ol class="rel-tale">{_tale()}</ol>
<div class="rel-acts"><button type="button" class="btn btn-primary btn-sm" data-next>Next: get to know each other</button><span class="sr" data-rel-count aria-live="polite">Moment 1 of 5</span></div></div>
<div class="rel-stage">{_company_window()}</div></div></div>'''


def s_company():
    """The investor's one page for a company, shown at rest (For investors and Engagement pages)."""
    return f'<div class="rel rel-static">{_company_window(static=True)}</div>'


def s_invite_live():
    rows = "".join(f'<tr data-inv="{k}"><td>{who(i, n, e, "p")}</td><td class="n">{s:,}</td><td class="n"><span class="tag" data-st>Not invited</span></td></tr>' for k, i, n, e, s in [
        ("sam", "SW", "Sam Whitlow", "sam@whitlow.example", 7500), ("oh", "OH", "Orchard Hill Family Office", "office@orchardhill.example", 4250), ("ls", "LS", "Leena Shah", "leena@shah.example", 1000)])
    return f'''<div class="win" data-side="founder" id="inv"><div class="win-body"><div class="rail" aria-hidden="true"><b></b><i></i><i></i><i></i><i></i><i class="on"></i><i></i></div>
<div class="pane"><div class="pane-top"><p class="h4">Invite your shareholders</p><span class="crumb">Investor relations · Shareholders</span></div>
<div class="demo"><div class="card"><p class="h5">Pasted from your own list</p><table class="t"><thead><tr><th>Person</th><th class="n">Shares</th><th class="n">Invitation</th></tr></thead><tbody>{rows}</tbody></table>
<p class="quote-note">"We now keep shareholder updates and documents on Finpulse. Join me there." <span>Maya's note, sent with each invitation</span></p>
<div class="rowx" style="margin-top:12px"><button type="button" class="btn btn-primary btn-sm" data-send>Send 3 invitations</button><span class="muted" style="font-size:.76rem" aria-live="polite" data-inv-msg>Finpulse sends each person a personal link.</span></div></div>
<div class="card" data-side="investor"><p class="h5">What Sam receives</p>
<div class="inv-empty" data-inv-view="none"><strong>Nothing sent yet.</strong><span>Send the invitations to see Sam's side.</span></div>
<div class="inv-land" data-inv-view="land" hidden><span class="portrait sm">{face("MO")}</span><p><strong>Maya Okafor, Founder of Tidewell Ltd, invited you to connect on Finpulse.</strong></p>
<p class="muted" style="font-size:.82rem">"We now keep shareholder updates and documents on Finpulse. Join me there."</p><button type="button" class="btn btn-primary btn-sm" data-join>Join as Sam</button></div>
<div data-inv-view="joined" hidden><div class="rows"><div class="rowx"><span><strong>Connected to Maya</strong><br><span class="muted" style="font-size:.76rem">Messages, files and meetings with each other, straight away</span></span><span class="tag ok">Connected</span></div>
<div class="rowx"><span><strong>Your holding, as Maya listed it</strong><br><span class="muted" style="font-size:.76rem">7,500 shares in Tidewell Ltd</span></span><span data-hold><button type="button" class="tag acc" data-right>Looks right</button> <button type="button" class="tag" data-query>Query this</button></span></div></div>
<p class="note" aria-live="polite" data-hold-msg>The identity check is still needed before any money step and for the Verified badge.</p></div></div></div></div></div></div>'''


def s_visibility_live():
    items = [("overview", "Overview and At a glance", "public"), ("deck", "Pitch deck", "public"), ("onepager", "One-pager", "public"), ("raise", "The raise", "public"), ("team", "Team", "intro")]
    opts = [("public", "Public"), ("intro", "After introduction"), ("private", "Private")]
    rows = "".join(f'<div class="vis-row" data-item="{k}" data-name="{n}"><strong>{n}</strong><span class="seg" role="group" aria-label="Who sees {n}">'
                   + "".join(f'<button type="button" data-set="{o}" aria-pressed="{"true" if o == d else "false"}">{l}</button>' for o, l in opts) + "</span></div>" for k, n, d in items)
    col = lambda k, h, s: f'<div class="vis-col" data-col="{k}"><p class="h5">{h}</p><ul></ul><p class="vis-none muted" hidden>{s}</p></div>'
    return f'''<div class="win" data-side="founder" id="vis"><div class="win-body"><div class="rail" aria-hidden="true"><b></b><i class="on"></i><i></i><i></i><i></i><i></i><i></i></div>
<div class="pane"><div class="pane-top"><p class="h4">What investors see</p><span class="crumb">Profile · Tidewell Ltd</span></div>
<div class="demo"><div class="card">{rows}<div class="vis-row fixed"><strong>Data room</strong><span class="tag">Private · shared folder by folder</span></div></div>
<div class="card" data-side="investor"><p class="h5">An investor's view of Tidewell</p><div class="vis-cols">{col("public", "Before an introduction", "Nothing yet.")}{col("intro", "Opens when you connect", "Nothing extra.")}{col("private", "Only what you share", "")}</div>
<p class="note" aria-live="polite" data-vis-msg></p></div></div></div></div></div>'''


def s_diligence_live():
    items = [("aoa", "Articles of association", "The current version, with any amendments.", "shared", ""), ("cap", "Cap table", "Fully diluted, including the option pool.", "shared", ""),
             ("ma", "Management accounts", "The last six months, month by month.", "asked", '<span class="tag src">Template</span>'),
             ("cc", "Customer contracts", "The two largest by revenue.", "asked", ""), ("ip", "IP assignments", "From founders and contractors to the company.", "asked", "")]
    want = "".join(f'<div class="rowx"><span><strong>{n}</strong><br><span class="muted" style="font-size:.76rem">{w}</span></span>{t}</div>' for _k, n, w, _s, t in items)
    rows = "".join(f'<div class="rowx" data-dd="{k}" data-state="{s}"><span>{n}</span><span data-dd-cell></span></div>' for k, n, _w, s, _t in items)
    return f'''<div class="win" data-side="founder" id="dd"><div class="win-body"><div class="rail" aria-hidden="true"><b></b><i></i><i></i><i></i><i class="on"></i><i></i><i></i></div>
<div class="pane"><div class="pane-top"><p class="h4">Daniel Reyes</p><span class="crumb">Data room · Due diligence</span></div>
<div class="demo"><div class="card" data-side="investor"><p class="h5">Daniel's list, set once in his profile</p><div class="rows">{want}</div></div>
<div class="card"><div class="rowx"><p class="h5" style="margin:0">Maya's checklist for Daniel</p><span class="tag acc" data-dd-count>2 of 5 shared</span></div><div class="rows" style="margin-top:8px">{rows}</div>
<p class="note" aria-live="polite" data-dd-msg>Both of them read the same count. Daniel can open only what Maya has shared.</p></div></div></div></div></div>'''


def s_guided_live():
    qs = [("gets", "What will investors receive?", "Shares give investors part of the company today. Other instruments turn into shares later.", "Ordinary shares"),
          ("amount", "How much are you raising?", "The total you want from this round. You can increase it later.", "£450,000"),
          ("value", "Pre-money valuation", "What you and your investors agree the company is worth before the new money comes in.", "£2,550,000"),
          ("scheme", "SEIS or EIS advance assurance", "HMRC's early view on whether your investors may be able to claim tax relief.", "EIS advance assurance received"),
          ("date", "Closing date", "The day you aim to finish by. You can extend it.", "31 March")]
    lst = "".join(f'<button type="button" class="gr-q" data-q="{k}" data-a="{a}" data-help="{h}" aria-pressed="{"true" if n == 0 else "false"}"><span>{q}</span><span class="tag" data-q-st>To do</span></button>' for n, (k, q, h, a) in enumerate(qs))
    draft = "".join(f'<div class="rowx"><span class="muted">{q}</span><span data-draft-v="{k}">Not set yet</span></div>' for k, q, _h, _a in qs)
    return f'''<div class="win" data-side="founder" id="gr"><div class="win-body"><div class="rail" aria-hidden="true"><b></b><i></i><i></i><i></i><i></i><i class="on"></i><i></i></div>
<div class="pane"><div class="pane-top"><p class="h4">Your first round</p><span class="crumb">Your raise · One question at a time</span></div>
<div class="demo"><div class="card"><div class="gr-list">{lst}</div>
<div class="gr-now"><p class="h5" data-q-title>What will investors receive?</p><p style="font-size:.86rem" data-q-help>Shares give investors part of the company today. Other instruments turn into shares later.</p>
<div class="rowx" style="margin-top:10px;justify-content:flex-start;flex-wrap:wrap"><button type="button" class="btn btn-primary btn-sm" data-q-answer>Answer as Maya</button><button type="button" class="btn btn-ghost btn-sm" data-q-skip>Skip for now</button></div></div></div>
<div class="card"><p class="h5">Your draft round</p><div class="rows">{draft}</div>
<div class="rowx" style="margin-top:12px"><button type="button" class="btn btn-ghost btn-sm" data-q-open>Open my draft round</button><span class="tag" data-q-count>0 of 5 answered</span></div>
<p class="note" aria-live="polite" data-q-msg>Answer in any order. Finpulse never suggests or fills in an answer.</p></div></div></div></div></div>'''


def s_portfolio_live():
    rows = "".join(f'<tr data-src="{s}" data-amt="{a}"><td><strong>{n}</strong>{x}</td><td><span class="tag {"ok" if s == "fp" else ""}">{"Through Finpulse" if s == "fp" else "Added by you"}</span></td><td>{sch}</td><td class="n">£{a:,}</td></tr>' for n, s, a, sch, x in [
        ("Tidewell Ltd", "fp", 50000, "EIS", ""), ("Harbour Loop", "fp", 60000, "None", ""), ("Meadowgrid", "fp", 25000, "SEIS", ""),
        ("Northlight Foods", "own", 20000, "EIS", '<br><span class="muted" style="font-size:.74rem">Last updated 14 months ago. Still right?</span>')])
    return f'''<div class="win" data-side="investor" id="pf"><div class="win-body"><div class="rail" aria-hidden="true"><b></b><i></i><i></i><i></i><i></i><i class="on"></i><i></i></div>
<div class="pane"><div class="pane-top"><p class="h4">Portfolio</p><span class="crumb">Everything you hold</span></div>
<div class="rowx" style="margin-bottom:10px;flex-wrap:wrap"><span class="seg" role="group" aria-label="Show holdings"><button type="button" data-pf="all" aria-pressed="true">All</button><button type="button" data-pf="fp" aria-pressed="false">Through Finpulse</button><button type="button" data-pf="own" aria-pressed="false">Added by you</button></span>
<button type="button" class="btn btn-ghost btn-sm" data-pf-add>Add a holding</button></div>
<div class="pf-grid"><div class="card"><div class="g2" style="margin-bottom:10px"><div><p class="h5">Companies</p><div class="num" data-pf-n>4</div></div><div><p class="h5">Amount invested</p><div class="num" data-pf-sum>£155,000</div></div></div>
<div class="t-scroll"><table class="t"><thead><tr><th>Company</th><th>Record</th><th>Scheme</th><th class="n">Invested</th></tr></thead><tbody data-pf-rows>{rows}</tbody></table></div>
<p class="note" aria-live="polite" data-pf-msg>Holdings you add are private to you. They count at what you say you invested and are never revalued.</p></div>
<div class="stack" style="gap:10px"><div class="card"><p class="h5">What changed and what needs you</p><div class="rows" data-pf-warn>
<div class="rowx"><span><strong>Harbour Loop: no update for 64 days</strong><br><span class="muted" style="font-size:.74rem">Source: last update received, 23 October</span></span><button type="button" class="tag" data-dismiss>Dismiss</button></div>
<div class="rowx"><span><strong>Meadowgrid: accounts shown overdue</strong><br><span class="muted" style="font-size:.74rem">Source: Companies House, 1 December</span></span><button type="button" class="tag" data-dismiss>Dismiss</button></div></div>
<p class="vis-none muted" data-pf-clear hidden>Nothing needs you right now.</p></div>
<div class="card"><div class="rowx"><p class="h5" style="margin:0">SEIS and EIS estimate, tax year 2026 to 2027</p></div><div class="num" style="margin-top:6px">Up to £27,500</div>
<details class="how"><summary>How this is worked out</summary><div class="rows"><div class="rowx"><span>EIS, 30% of £50,000</span><span>£15,000</span></div><div class="rowx"><span>SEIS, 50% of £25,000</span><span>£12,500</span></div></div></details>
<p class="note" style="margin-top:8px">Based on investments recorded in Finpulse. Information only, not tax advice. Check with your accountant.</p></div></div></div></div></div></div>'''


def s_community_live():
    ev = "".join(f'<div class="rowx"><span><strong>{a}</strong><br><span class="muted" style="font-size:.76rem">{b}</span></span><button type="button" class="tag acc" data-book>Book</button></div>' for a, b in [
        ("Office hours with Priya Nair", "Thursday, 14:00 · 20 minutes"), ("Pitch practice", "Tuesday, 10:00 · 6 places left")])
    res = "".join(f'<div class="rowx"><div class="file"><i></i><span>{a}</span></div><span class="tag">New</span></div>' for a in ["Cohort handbook", "Reading a term sheet (video)"])
    deals = "".join(f'<div class="rowx"><span>{who(i, n, s, "o")}</span><span class="deal-acts"><span class="tag" data-interest-n="{c}">{c} interested</span> <button type="button" class="tag acc" data-keen aria-pressed="false">I\'m interested</button></span></div>' for i, n, s, c in [
        ("TW", "Tidewell Ltd", "Seed · water monitoring · shared with the founder's agreement", 4), ("HL", "Harbour Loop", "Pre-seed · logistics software · shared with the founder's agreement", 2)])
    return f'''<div class="win" data-side="investor" id="com"><div class="win-body"><div class="rail" aria-hidden="true"><b></b><i></i><i></i><i></i><i></i><i></i><i class="on"></i></div>
<div class="pane"><div class="pane-top"><p class="h4">Northbank Accelerator</p><span class="crumb">One programme, two linked spaces</span></div>
<div class="rowx" style="margin-bottom:10px;justify-content:flex-start"><span class="seg" role="group" aria-label="Space"><button type="button" data-space="founder" aria-pressed="true">Founder space</button><button type="button" data-space="investor" aria-pressed="false">Investor space</button></span></div>
<div class="g2" data-space-panel="founder" data-side="founder"><div class="card"><p class="h5">Events and office hours</p><div class="rows">{ev}</div></div><div class="card"><p class="h5">From the organiser</p><div class="rows">{res}</div><p class="note" style="margin-top:10px">Discussion is one small part of a space. What the group is for comes first.</p></div></div>
<div data-space-panel="investor" data-side="investor" hidden><div class="card"><p class="h5">Deals shared with the group</p><div class="rows">{deals}</div>
<p class="note" style="margin-top:10px">A member without a valid investor statement sees only how many founders are shared. To invest, each member asks for their own introduction.</p></div></div>
<p class="note" aria-live="polite" data-com-msg>Nothing in one space shows in the other. A founder appears in the investor space only when they agree.</p></div></div></div>'''


def s_journey():
    j = "".join(f'<div class="rowx"><span><strong>{a}</strong><br><span class="muted" style="font-size:.76rem">{b}</span></span><span class="muted" style="font-size:.76rem;white-space:nowrap">{d}</span></div>' for a, b, d in [
        ("Round recorded as closed", "Seed · £310,000 raised · 3 investors, all new", "2 Feb"), ("Moved from Pre-revenue to Revenue", "Stage changed in your profile", "9 Nov"),
        ("Joined Finpulse", "At Pre-revenue stage", "14 Jun")])
    chip = lambda xs, c="": "".join(f'<span class="tag {c}">{x}</span> ' for x in xs)
    return win("founder", "Your raise", "Round history · Your journey", f'''<div class="g2"><div class="card"><p class="h5">Your journey</p><div class="rows">{j}</div></div>
<div class="card"><p class="h5">Raise again</p><p style="font-size:.8rem;font-weight:600;margin-bottom:6px">Carries over</p><p class="chips">{chip(["Profile", "Data room", "Team", "Financial hub", "Connections", "Cap table", "Round history"], "ok")}</p>
<p style="font-size:.8rem;font-weight:600;margin:10px 0 6px">Starts again</p><p class="chips">{chip(["Commitments", "Deadline", "Round terms"])}</p>
<p class="note" style="margin-top:10px">Your 3 shareholders are told first, then your other connected investors.</p></div></div>''', 5)
