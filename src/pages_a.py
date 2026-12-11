from lib import *

MATCH_CAVEAT = '<p class="caveat">Match percentages reflect alignment with stated criteria, not investment quality, suitability or likelihood of funding.</p>'
VERIFY_CAVEAT = '<p class="caveat">Verification relates to the specified identity and company checks, not business quality or investment merit.</p>'


def split(h, paras, screen, side="founder", flip=False, link=None, beat=None, tag="h2", extra=""):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    lk = f'<p><a class="textlink" href="{link[1]}">{link[0]}</a></p>' if link else ""
    b = f' data-beat="{beat}"' if beat else ""
    return (f'<div class="split{" flip" if flip else ""}" data-side="{side}"><div class="stack"{b}><{tag}>{h}</{tag}>{ps}{extra}{lk}</div><div>{screen}</div></div>')


def s_glance():
    rows = "".join(f'<div><h5>{q}</h5><p style="font-size:.84rem">{a}</p></div>' for q, a in [
        ("What problem are you solving, and for whom?", "Facilities managers of large commercial buildings cannot see where water is being wasted until the bill arrives."),
        ("What is your solution?", "Clip-on sensors and a dashboard that show water use by floor each hour, with alerts for leaks."),
        ("What exists today?", "Live and growing: 14 paying buildings across Leeds and Manchester.")])
    return win("founder", "At a glance", "What an investor reads first", f'<div class="card"><div class="rows">{rows}</div></div>', 1)


def s_messages():
    return win("founder", "Messages", "Daniel Reyes", f'''<div class="g2"><div class="card"><div class="stack" style="gap:10px">
<div style="background:var(--bg2);padding:9px 12px;border-radius:12px 12px 12px 4px;max-width:88%;font-size:.82rem">Could I see the two largest customer contracts before Wednesday?</div>
<div style="background:color-mix(in srgb,var(--orange) 16%,#fff);padding:9px 12px;border-radius:12px 12px 4px 12px;max-width:88%;align-self:flex-end;font-size:.82rem">Yes. I've shared the folder, view only.<div class="file dir" style="margin-top:7px"><i></i><span>Customer contracts</span></div></div></div></div>
<div class="card" style="background:#fffaf0"><h5>My notes on Daniel</h5><p style="font-size:.82rem">Cares most about retention. Mentioned co-investing with his network if the contracts hold up.</p><p class="note">Only you can see this.</p></div></div>''', 3)


def s_folders():
    f = "".join(f'<div class="rowx"><div class="file dir"><i></i><span>{n}</span></div><span class="tag {c}">{t}</span></div>' for n, t, c in [
        ("Incorporation", "Not shared", ""), ("Financials", "Shared with 2", "acc"), ("Legal and contracts", "Shared with 1", "acc"),
        ("Cap table", "Not shared", ""), ("Product and IP", "Not shared", ""), ("Investor updates", "Not shared", "")])
    return win("founder", "Data room", "Tidewell Ltd", f'<div class="g2"><div class="card"><h5>Your folders</h5><div class="rows">{f}</div></div><div class="card"><h5>Companies House record</h5><div class="rows"><div class="rowx"><div class="file"><i></i><span>Certificate of incorporation</span></div><span class="tag src">View</span></div><div class="rowx"><div class="file"><i></i><span>Confirmation statement 2026</span></div><span class="tag src">View</span></div><div class="rowx"><div class="file"><i></i><span>Accounts to 31 Dec 2025</span></div><span class="tag src">View</span></div></div><p class="note">Public record. Refreshed from the register.</p></div></div>', 4)


def stage(n, name, h, p, chips, screen, link):
    cs = "".join(f"<li>{c}</li>" for c in chips)
    return (f'<article class="stage" data-name="{name}"><div><p class="stage-name"><i>{n}</i>{name}</p><h3>{h}</h3><p>{p}</p><ul>{cs}</ul>'
            f'<p style="margin-top:16px"><a class="textlink" href="{link[1]}">{link[0]}</a></p></div><div>{screen}</div></article>')


def home():
    hero = f'''<section class="hero"><div class="wrap hero-grid">
<div class="stack-lg"><h1 class="sig"><span>Two sides.</span><span>One pulse.</span>
<svg class="beat" viewBox="0 0 300 40" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="sigGrad" x1="0" x2="1"><stop offset="0" stop-color="#881bf5"/><stop offset="1" stop-color="#fe822d"/></linearGradient></defs><path pathLength="1" d="M3 22H118L132 6L154 36L168 22H297"/></svg></h1>
<p class="desc" style="max-width:30ch">The fundraising and investor relations workspace for UK businesses and investors worldwide.</p>
<p class="lede">Founders prepare for investment, meet investors whose criteria fit, run their round and keep shareholders informed. Investors discover companies against their own thesis, decide which conversations to have and stay close to the ones they back.</p>
{cta_pair()}<p class="micro">Free to start for founders. The investor workspace is currently free.</p></div>
<div class="scene" aria-hidden="true"><div class="scene-in"><div class="orb-glow"></div><div class="scene-shadow"></div><div class="orb orb-p"></div><div class="orb orb-o"></div><span class="ripple"></span><span class="ripple r2"></span>
<svg class="scene-pulse" viewBox="0 0 660 470"><path pathLength="1" d="M308 235H385L405 183L440 285L463 235H503"/><path class="spark" pathLength="1" d="M308 235H385L405 183L440 285L463 235H503"/></svg>
<div class="float float-b glass" data-side="founder"><h4>Maya's profile strength</h4><div class="rowx"><span class="big">82<span class="muted" style="font-size:.9rem"> / 100</span></span><span class="tag ok">Intro-ready</span></div><div class="rowx" style="margin-top:10px"><span>Visible to investors</span><span class="sw on"></span></div></div>
<div class="float float-a glass" data-side="investor"><h4>Daniel's deal flow</h4><div class="rowx"><strong>Tidewell Ltd</strong><span class="big" style="font-size:1.2rem">86%</span></div><div style="margin-top:8px"><span class="tag ok">Verified</span> <span class="tag acc">Fits your criteria</span></div></div>
</div></div></div></section>'''

    strip_items = [
        ("eye", "Private until you're ready.", "Signing up does not put you in front of investors. You switch visibility on yourself, once your profile is ready."),
        ("lock", "Disclose by choice.", "Nothing in your data room is shared by default. You decide which investor sees which file, and what they can do with it."),
        ("check", "Know what has been checked.", "Verification status and Companies House records sit beside what a founder has entered, so you can tell them apart."),
        ("path", "Work at your own pace.", "Prepare for a future round, bring contacts you already have, or manage existing shareholders. No fixed order.")]
    strip = ('<section class="sec-tight" data-side="investor"><div class="wrap"><div data-beat="both" style="margin-bottom:28px"><h2>Built around your decisions.</h2></div><div class="strip">'
             + "".join(f"<div>{ico(i)}<h3>{h}</h3><p>{p}</p></div>" for i, h, p in strip_items) + "</div></div></section>")

    chips = [("Pitch deck v7 FINAL.pdf", 0, 0, -40, 30, -9, "founder"), ("Forecast (3).xlsx", 0, 62, 60, -20, 7, "founder"),
             ("Investor tracker.xlsx", 0, 124, -10, 60, 12, "founder"), ("Cap table OLD.xlsx", 0, 186, 90, 20, -6, "founder"),
             ("Re: Re: Fwd: latest figures?", 52, 0, -60, 80, 8, "investor"), ("Tidewell deck (1).pdf", 52, 62, 30, 120, -11, "investor"),
             ("Notes from call.docx", 52, 124, -80, -30, 5, "investor"), ("Portfolio sheet.xlsx", 52, 186, 20, -70, -8, "investor")]
    ch = "".join(f'<div class="chip-doc glass" data-side="{s}" style="left:{l}%;top:{t + 54}px;transform:translate({dx}px,{dy}px) rotate({r}deg)"><i></i>{n}</div>' for n, l, t, dx, dy, r, s in chips)
    recog = f'''<section class="sec"><div class="wrap stack-lg"><div class="split">
<div class="stack" data-beat="both"><h2>Fundraising is already complicated. The way you work shouldn't be.</h2>
<p>For a founder, the work can mean a deck in one place, forecasts in another, investor requests in an inbox and a spreadsheet to keep track of who said what.</p>
<p>For an investor, it can mean comparing businesses that each present themselves differently, collecting documents from email, and asking again for the latest figures.</p>
<p>Both sides are trying to understand the same business through different tools. Finpulse gives each side its own workspace and gives every connection between them one place to live. The decisions stay with the people.</p></div>
<div class="scatter" aria-hidden="true"><div style="position:absolute;left:0;top:10px;font-size:.84rem;font-weight:600;color:var(--orange-ink)">The founder's files</div><div style="position:absolute;left:52%;top:10px;font-size:.84rem;font-weight:600;color:var(--purple-ink)">The investor's files</div>{ch}</div></div>
<div class="split split-top" style="margin-top:clamp(24px,5vw,64px)"><div class="stack-lg"><p class="quote">Behind every investment is a relationship.</p>
<div class="pair" aria-hidden="true"><figure><span class="portrait">{face("MO")}</span><figcaption><strong>Maya</strong>Founder, Tidewell</figcaption></figure>
<svg class="pair-beat" viewBox="0 0 200 40" preserveAspectRatio="none"><path pathLength="1" d="M2 20H78L90 6L110 34L122 20H198"/></svg>
<figure><span class="portrait">{face("DR")}</span><figcaption><strong>Daniel</strong>Angel investor</figcaption></figure></div>
<p class="micro">Maya and Daniel are the sample founder and investor you will meet in the screens across this site.</p></div>
<div class="stack"><p>A pitch introduces a business. The questions that follow help people understand it. Over time, evidence, conversations and consistent communication can build trust.</p>
<p>Finpulse is designed around that process. Software handles the organising. People do the deciding.</p></div></div></div></section>'''

    f_st = [
        stage(1, "Prepare", "Know what's missing before an investor asks.", "Bring your team, your business story, your figures, your pitch and your funding plans into one structured profile. Your profile strength shows what is done and what is left. At 70 out of 100 you can choose to become visible.", ["Profile strength", "At a glance", "Business blueprint", "Financial hub", "Pitch deck"], s_readiness(), ("Explore investment readiness", "readiness.html")),
        stage(2, "Connect", "Not every investor is relevant to your round.", "See investors set against your raise, with what each one asks to see before an introduction. Request one, accept one, or invite an investor you already know by link.", ["Match to your raise", "Introduction requests", "Invite links"], s_discover(), ("Explore discovery and matching", "discovery.html#founders")),
        stage(3, "Engage", "Pick up where you left off.", "Each investor has one page holding the messages, meetings, shared documents, your private notes and a timeline of everything that has happened between you.", ["Relationship page", "Messages", "Meetings", "Pipeline board"], s_relationship("founder"), ("Explore engagement and pipeline", "engagement.html")),
        stage(4, "Close", "One round. Individual arrangements.", "Open a round, set its terms and instrument, and accept each investor's commitment yourself. Every investor has a private deal with you that no other investor can see.", ["Rounds", "Commitments", "Term sheets", "Signed documents"], s_round(), ("Explore fundraising and closing", "closing.html#founders")),
        stage(5, "Manage", "The round closes. The responsibility continues.", "Keep shareholder records and certificates, send updates, and answer the reporting requests your investors set, without rebuilding a report for each one.", ["Shareholders", "Investor updates", "Certificates", "Reporting requests"], s_ir(), ("Explore investor relations", "investor-relations.html#founders")),
    ]
    i_st = [
        stage(1, "Discover", "Your investment thesis shouldn't get lost in your inbox.", "Set the stages, sectors, cheque sizes and rounds you invest in. Deal flow shows visible founders against those criteria, with every filter you need to narrow it.", ["Investment criteria", "Deal flow", "Filters", "Saved founders"], s_dealflow(), ("Explore discovery and matching", "discovery.html#investors")),
        stage(2, "Evaluate", "Compare businesses, not presentation styles.", "Every founder profile follows the same structure: the problem and solution, team, funding, figures, one-pager and deck. Put up to three side by side and see what is still missing.", ["Standard profiles", "Compare", "Checked and entered facts"], s_compare(), ("Explore evaluation", "discovery.html#evaluate")),
        stage(3, "Engage", "Have the context before the conversation.", "Say what you need to see before accepting an introduction. Once connected, open exactly what the founder has made available, exchange documents and keep your own notes.", ["Introduction requirements", "Shared documents", "Meetings", "Private notes"], s_invroom(), ("Explore data rooms", "data-room.html#investors")),
        stage(4, "Close", "Your terms. Your documents. Your record.", "Your commitment, your terms and your signed documents sit in a deal that only you and the founder can open. Other investors' arrangements are never part of your view.", ["Your commitment", "Term sheet", "Signed documents"], s_deal(), ("Explore private deal records", "closing.html#investors")),
        stage(5, "Manage", "Stay informed about the businesses you support.", "Set what you want reported and how often. A founder's figures reach your portfolio charts only after you have reviewed and accepted them.", ["Reporting requirements", "Update review", "Portfolio", "Documents"], s_review(), ("Explore portfolio", "investor-relations.html#portfolio")),
    ]
    journey = f'''<section class="sec field-j" data-journey data-side="founder"><div class="wrap">
<div class="journey-head"><div class="stack" data-beat="founder" style="max-width:640px"><h2>Five stages. Use the ones you need.</h2><p class="lede">The stages show where you are and what could come next. They never force an order: a founder with shareholders can start at Manage, and an investor can begin with companies they already hold.</p></div>
<div class="side-switch" role="group" aria-label="Choose a journey"><button type="button" data-set-side="founder" aria-pressed="true">Founder journey</button><button type="button" data-set-side="investor" aria-pressed="false">Investor journey</button></div></div>
<div class="journey-track"><div class="journey-pin"><div class="steps" role="tablist" aria-label="Stages"></div><div class="progress" aria-hidden="true"><i></i></div>
<div data-stages="founder">{"".join(f_st)}</div><div data-stages="investor" hidden>{"".join(i_st)}</div></div></div>
<div style="margin-top:20px">{MATCH_CAVEAT}</div></div></section>'''

    rel = '<section class="sec"><div class="wrap">' + split(
        "Every conversation has a history worth keeping.",
        ["An introduction is accepted. An investor asks for figures. A founder makes a document available. A meeting is arranged. The discussion develops over weeks.",
         "Finpulse keeps that history with the person it belongs to. Your board moves by itself as things happen, so you can see where every conversation stands without updating a tracker.",
         "Each side keeps private notes the other never sees."],
        s_pipeline(), "founder", flip=True, link=("Explore engagement and pipeline", "engagement.html"), beat="both") + '</div></section>'

    control = f'''<section class="sec field" data-side="founder"><div class="wrap stack-lg"><div class="split split-top"><div class="stack" data-beat="founder"><h2>Not every investor needs to see everything.</h2></div>
<div class="stack"><p>A business overview introduces your company. A forecast explains its direction. A customer contract may deserve a different level of access altogether.</p>
<p>Set access investor by investor, folder by folder and file by file. Try it: change what Daniel and Priya can do with the forecast and watch what each of them would see.</p></div></div>
{s_permissions()}
<div class="rowx" style="flex-wrap:wrap"><p class="caveat">A permitted download stays with the person who downloaded it. Removing access later cannot retrieve copies already taken. Watermarks are part of Founder Raise.</p><a class="textlink" href="data-room.html">Explore data rooms and document control</a></div></div></section>'''

    three = "".join(f'<div><h3>{h}</h3><p class="muted" style="margin-top:8px">{p}</p></div>' for h, p in [
        ("Start with the people you already know.", "Invite an investor or founder by link. They join already connected to you, with no introduction request to wait for."),
        ("Bring the right people in.", "Give a co-founder, finance lead or adviser a seat, and choose the areas each of them can open."),
        ("Build on existing networks.", "Founder and investor communities, including spaces run by accelerators and angel networks.")])
    cont = '<section class="sec"><div class="wrap stack-lg">' + split(
        "The investment is a milestone. The relationship continues.",
        ["The figures you prepared for an investor conversation still matter when you report on performance. The contacts you made during a round may become shareholders, and their questions change from what you intend to do to what you have done.",
         "Finpulse stays useful between rounds. Founders keep shareholder records, send updates and answer reporting requests. Investors review those updates before they feed their portfolio charts.",
         "Your company already has a public record, so Finpulse puts it to work: Companies House accounts and confirmation statement dates stay in view, with reminders as they approach."],
        s_calendar(), "founder", link=("Explore investor relations and portfolio", "investor-relations.html"), beat="investor") + \
        f'<div class="tiles" style="margin-top:8px">{three}</div>{VERIFY_CAVEAT}</div></section>'

    plans = "".join(f'<div class="plan glass" data-side="{s}"><span class="for">{f}</span><h3>{n}</h3><div class="price">{p}</div><p class="muted" style="font-size:.92rem">{d}</p></div>' for n, f, p, d, s in [
        ("Founder Free", "Getting ready", "£0", "Build your profile, figures, pitch and data room. Five introduction requests a month.", "founder"),
        ("Founder Manage", "After the round", "£89.99 <small>a month + VAT</small>", "Cap table kept current, investor updates, certificates and shareholder records. 20 introduction requests a month. 14-day free trial.", "founder"),
        ("Founder Raise", "Actively raising", "£129.99 <small>a month + VAT</small>", "Everything in Manage, plus unlimited requests, forecasts, data room controls and the closing overview. 14-day free trial.", "founder"),
        ("Investors", "Every investor", "Free <small>currently</small>", "Deal flow against your criteria, compare, pipeline, documents, reporting and portfolio.", "investor")])
    faqs = faq([
        ("Will investors see me as soon as I sign up?", "No. A founder becomes visible only by switching on Visible to investors, which opens once the profile reaches 70 out of 100. You can prepare in private for as long as you like. Information already on the public Companies House register is public in its own right."),
        ("Do I need to be raising right now?", "No. You can prepare well before a round, or use Finpulse only to look after the shareholders you already have."),
        ("What does a match percentage mean?", "It compares the criteria an investor has entered with what a founder has entered. It is not a recommendation, a suitability assessment or a prediction that funding will happen."),
        ("What does Verified mean?", "The person has passed an identity check and, where a UK company is linked, the company checks. It says nothing about the quality of a business or an investment."),
        ("Can I bring investors or founders I already know?", "Yes. Send them an invite link and they join already connected to you."),
        ("Is the investor workspace really free?", "Yes, currently. Founders can start on Founder Free and move to a paid plan when their work calls for it.")])
    price = f'''<section class="sec band-white"><div class="wrap stack-lg"><div class="rowx" style="flex-wrap:wrap;align-items:end"><div class="stack" data-beat="founder"><h2>Choose a workspace that fits where you are today.</h2><p class="lede">No fee depends on an introduction, an investment or the amount raised. Annual plans give twelve months for the price of ten.</p></div><a class="btn btn-ghost" href="pricing.html">Compare plans in full</a></div>
<div class="plans">{plans}</div>
<div class="split split-top" style="margin-top:clamp(24px,4vw,56px)"><div class="stack"><h2>Questions people ask first.</h2><p><a class="textlink" href="faq.html">Read every question</a></p></div>{faqs}</div></div></section>'''

    body = hero + strip + recog + journey + rel + control + cont + price + closing_band() + sample()
    return page("index.html", "Finpulse", "Finpulse is the fundraising and investor relations workspace for UK businesses and investors worldwide. Prepare, connect, close and keep investors informed.", body,
                "Finpulse marketing website home page. Explains the fundraising and investor relations workspace for UK founders and investors, with an animated glass logo, a five-stage journey for each side, an interactive data room permissions demo and plan prices. Light, glass-style product site.",
                scripts='<script src="three.min.js" defer></script><script src="hero3d.js" defer></script>')


def founders():
    hero = f'''<section class="page-hero" data-side="founder"><div class="wrap"><p class="crumbs">For founders</p><h1>Build your business. Organise the fundraising around it.</h1>
<p class="lede">You shouldn't have to assemble a different version of your business for every investor. Finpulse gives UK founders a place to prepare their profile, numbers and documents, manage conversations and keep looking after investors when the round is over. Begin privately, at the stage that suits you.</p>
<div class="cta-row" style="margin-top:26px"><a class="btn btn-primary" href="{SIGNUP_F}">Create a free founder account</a><a class="btn btn-ghost" href="pricing.html#founder-plans">Compare founder plans</a></div></div></section>'''
    secs = [
        split("Prepare before you're ready to be seen.", ["Start with three short answers: the problem and who has it, your solution, and what exists today. Add your company, your team and your funding plans.", "Profile strength shows what you have completed. At 70 out of 100 you can choose to make your profile visible to investors. It measures preparation, not the merit of your business.", "The optional Business blueprint gives you room for the deeper story: evidence, market, competition, business model, go-to-market, the round and risks."], s_glance(), "founder", link=("Explore investment readiness", "readiness.html"), beat="founder"),
        split("Make the numbers part of the story.", ["Enter past, current and projected figures yourself, or use the Excel and CSV templates. Finpulse turns them into charts and ratios and never estimates a number for you.", "Set out how much you are raising and what it is for, then use the light cap table and dilution calculator to see what a round could mean for ownership before you discuss terms."], s_funding(), "founder", flip=True, link=("See the Financial hub and funding tools", "readiness.html#financial-hub")),
        split("Make the introduction a choice, not a broadcast.", ["Once you are visible, explore investors against your raise and see what each one asks for before an introduction. Request one, or accept or decline the requests that come to you.", "Already know an investor? Send an invite link and skip the introduction altogether."], s_intro(), "founder", link=("Explore discovery and introductions", "discovery.html#founders")),
        split("Keep each conversation in context.", ["Messages, meeting times, shared documents and your private notes stay with the investor they belong to. A central inbox gathers every message, and your board moves as conversations progress.", "Choose access file by file, ask for an NDA where it is warranted, and see what has been opened."], s_messages(), "founder", flip=True, link=("Explore engagement and pipeline", "engagement.html")),
        split("When terms develop, keep them separate.", ["Open a round with its terms and instrument. Each investor has a private deal with you holding their commitment, term sheet and signed documents. You accept each commitment, and you record the round as closed.", "Finpulse keeps the record. Signing, payment and share issue happen outside the platform, with your advisers."], s_round(), "founder", link=("Explore fundraising and closing", "closing.html#founders")),
        split("You still have investors after the raise.", ["Keep shareholder records and certificates in one place, send updates as the business develops and answer the reporting requests your investors set.", "Companies House dates stay in view, and co-founders or advisers can be given a seat with access to only the areas they need."], s_ir(), "founder", flip=True, link=("Explore investor relations", "investor-relations.html#founders")),
    ]
    body = hero + "".join(f'<section class="sec-tight{" field" if k % 2 == 0 else ""}" data-side="founder"><div class="wrap">{s}</div></section>' for k, s in enumerate(secs)) + \
        f'<section class="sec-tight"><div class="wrap stack">{MATCH_CAVEAT}</div></section>' + \
        closing_band("Start at the stage you're at.", "First raise, follow-on round or established shareholders: choose the tools that fit your circumstances. Nothing forces you through every stage.") + sample()
    return page("founders.html", "Finpulse for founders", "Prepare your company in private, organise financial information and documents, manage your round and maintain investor relations.", body,
                "Finpulse page for founders. Walks through preparing a profile, financial figures, introductions, conversations, closing a round and investor relations, each with a recreated product screen. Light glass-style marketing page.")


def investors():
    hero = f'''<section class="page-hero" data-side="investor"><div class="wrap"><p class="crumbs">For investors</p><h1>Understand the business before deciding on the conversation.</h1>
<p class="lede">Your criteria are specific and your time is limited. Finpulse brings founder information into one consistent format, lets you choose which connections to pursue and keeps context across the companies you support. Open to investors worldwide, subject to the investor statement and identity check.</p>
<div class="cta-row" style="margin-top:26px"><a class="btn btn-primary" href="{SIGNUP_I}">Join as an investor</a><span class="micro">Currently free.</span></div></div></section>'''
    secs = [
        split("Start with the way you invest.", ["Describe the stages, sectors, cheque sizes, rounds and geography that interest you, alongside your thesis, your track record and how you work with founders.", "Set what you need to see before accepting an introduction, so founders arrive with the right information. Deal flow opens once you have signed the investor statement for your category."], s_dealflow(), "investor", link=("Explore discovery and matching", "discovery.html#investors"), beat="investor"),
        split("Look beyond presentation style.", ["Every founder profile has the same structure, so you compare the businesses and not the slide design. See identity and Companies House checks beside what the founder has entered, with red flags in context.", "The investment judgement remains yours."], s_compare(), "investor", flip=True, link=("Explore evaluation", "discovery.html#evaluate")),
        split("Keep the discussion and the documents together.", ["Each company has one page for messages, meetings, the files made available to you, your private notes and the timeline. You open only what the founder has shared, and keep your own copy where downloads are allowed."], s_relationship("investor"), "investor", link=("Explore engagement", "engagement.html")),
        split("Your private arrangements stay separate.", ["Your terms, your commitment and your signed documents sit in a deal that only you and the founder can open. You never see another investor's arrangements, and they never see yours."], s_deal(), "investor", flip=True, link=("Explore private deal records", "closing.html#investors")),
        split("Stay informed after you've invested.", ["Set what you want reported and how often, per company or once for all of them. Review each update before its figures reach your portfolio charts.", "You do not need a new investment to make Finpulse useful: invite the founders you already back and keep their reporting in one place."], s_portfolio(), "investor", link=("Explore portfolio and reporting", "investor-relations.html#portfolio")),
    ]
    body = hero + "".join(f'<section class="sec-tight{" field" if k % 2 == 0 else ""}" data-side="investor"><div class="wrap">{s}</div></section>' for k, s in enumerate(secs)) + \
        f'<section class="sec-tight"><div class="wrap stack">{MATCH_CAVEAT}{VERIFY_CAVEAT}</div></section>' + \
        closing_band("A workspace for the way you invest.", "Join without a subscription fee at present. Use the tools relevant to you, whether you are exploring new companies or organising the ones you hold.") + sample()
    return page("investors.html", "Finpulse for investors", "Define your investment criteria, compare business profiles, organise conversations and review company reporting in Finpulse.", body,
                "Finpulse page for investors. Covers investment criteria and deal flow, comparable founder profiles, relationship pages, private deal records and portfolio reporting, each with a recreated product screen. Light glass-style marketing page.")


def features():
    groups = [("Prepare the business", "founder", [("Investment readiness", "Profile strength, At a glance, the Business blueprint, the Financial hub, funding and dilution, the pitch deck and one-pager, and your Companies House dates.", "readiness.html")]),
              ("Understand the fit", "investor", [("Discovery and matching", "Investors set against a raise, founders set against a thesis, comparable profiles, side-by-side comparison and introductions both sides choose.", "discovery.html")]),
              ("Work through the details", "founder", [("Engagement and pipeline", "One page per relationship, a central inbox, private notes, meetings, a board that moves by itself, invite links and team seats.", "engagement.html"),
                                                       ("Data rooms and document control", "Folders for your company type, access set per investor down to a single file, NDAs, codes, watermarks and viewing records.", "data-room.html"),
                                                       ("Fundraising and closing", "Rounds, instruments and terms, a private deal per investor, commitments the founder accepts, and the signed record.", "closing.html")]),
              ("Continue beyond the round", "investor", [("Investor relations and portfolio", "Shareholder records and certificates, updates, reporting requirements, reviewed figures and portfolio charts.", "investor-relations.html")])]
    out = ""
    for g, side, links in groups:
        tiles = "".join(f'<a class="tile-link glass" href="{h}"><strong>{t}</strong><p>{d}</p><span class="textlink" style="width:fit-content">Open {t.lower()}</span></a>' for t, d, h in links)
        out += f'<section class="sec-tight" data-side="{side}"><div class="wrap stack-lg"><h2 data-beat="{side}">{g}</h2><div class="tiles">{tiles}</div></div></section>'
    hero = '''<section class="page-hero"><div class="wrap"><p class="crumbs">Features</p><h1>The tools behind a better-organised investment journey.</h1>
<p class="lede">Finpulse supports both sides of the work, from the first business profile to the latest investor update. Explore by the task you are trying to complete. You do not have to learn the whole platform first.</p></div></section>'''
    return page("features.html", "Finpulse features", "From business preparation and financial information to document permissions, fundraising records and portfolio reporting.", hero + out + closing_band(),
                "Finpulse features index. Groups the six product areas by job: investment readiness, discovery and matching, engagement and pipeline, data rooms, fundraising and closing, investor relations and portfolio.")
