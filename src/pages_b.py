import re

from lib import *
from pages_a import MATCH_CAVEAT, VERIFY_CAVEAT, s_glance, s_messages, s_folders
from screens_live import s_dilution, s_discover_live, s_board_live, s_round_live, s_review_live
from screens_rel import (MOMENTS, s_company, s_invite_live, s_visibility_live, s_diligence_live, s_guided_live, s_portfolio_live,
                         s_community_live, s_journey)


DIRECTORY = {}   # page -> (name, [(section id, label, side)]), filled by product() and read by features()


def product(fname, crumb, title, desc, h1, lede, side, caps, faqs, related, cta, caveats=""):
    nav = "".join(f'<a href="#{c["id"]}">{c["nav"]}</a>' for c in caps)
    words = lambda c: re.sub(r"<[^>]+>|[^a-z0-9 ]", " ", " ".join([c["h"], *c["p"], *c.get("pts", [])]).lower())   # what the search box looks through
    DIRECTORY[fname] = (crumb, [(c["id"], c["nav"], c.get("side", side), words(c)) for c in caps])
    out = ""
    for k, c in enumerate(caps):
        s = c.get("side", side)
        ps = "".join(f"<p>{p}</p>" for p in c["p"])
        pts = ('<ul class="points">' + "".join(f"<li>{x}</li>" for x in c["pts"]) + "</ul>") if c.get("pts") else ""
        plan = f'<p class="plan-note">{c["plan"]}</p>' if c.get("plan") else ""
        body = f'<div class="stack" data-beat="{s}"><p class="situation">{c["sit"]}</p><h2>{c["h"]}</h2>{ps}{pts}{plan}</div>'
        scr = c.get("screen")
        inner = (f'<div class="stack-lg"><div class="split split-top">{body}<div></div></div>{scr}</div>' if c.get("wide")
                 else f'<div class="split{" flip" if k % 2 else ""}">{body}<div>{scr}</div></div>' if scr else body)
        out += f'<section class="cap{" field" if k % 2 == 0 else ""}" id="{c["id"]}" data-side="{s}"><div class="wrap">{inner}</div></section>'
    rel = "".join(f'<a class="tile-link glass" href="{h}"><strong>{t}</strong><p>{d}</p></a>' for t, d, h in related)
    hero = f'''<section class="page-hero" data-side="{side}"><div class="wrap"><p class="crumbs"><a href="features.html">Features</a> / {crumb}</p><h1>{h1}</h1><p class="lede">{lede}</p>
<div class="cta-row" style="margin-top:26px">{cta}</div><nav class="subnav" aria-label="On this page"><div class="subnav-in glass">{nav}</div></nav></div></section>'''
    tail = f'''<section class="sec-tight"><div class="wrap stack-lg">{caveats}<h2>Questions about this part of Finpulse</h2>{faq(faqs)}</div></section>
<section class="sec-tight"><div class="wrap stack-lg"><h2>Keep exploring</h2><div class="tiles">{rel}</div></div></section>'''
    return page(fname, title, desc, hero + out + tail + closing_band() + sample(),
                f"Finpulse product page: {crumb}. {desc} Shows recreated product screens with sample data, section navigation and frequently asked questions.")


F_CTA = f'<a class="btn btn-primary" data-side="founder" href="{SIGNUP_F}">Create a free founder account</a><a class="btn btn-ghost" href="pricing.html">See what each plan includes</a>'
BOTH_CTA = f'<a class="btn btn-primary" data-side="founder" href="{SIGNUP_F}">Join as a founder</a><a class="btn btn-primary" data-side="investor" href="{SIGNUP_I}">Join as an investor</a>'
I_CTA = f'<a class="btn btn-primary" data-side="investor" href="{SIGNUP_I}">Join as an investor</a><a class="btn btn-ghost" href="investors.html">How Finpulse works for investors</a>'
R = {
    "ready": ("Investment readiness", "Profile, figures, pitch and funding, prepared in private.", "readiness.html"),
    "disc": ("Discovery and matching", "Criteria, comparison and introductions both sides choose.", "discovery.html"),
    "eng": ("Engagement and pipeline", "One page per relationship, with messages, meetings and a board.", "engagement.html"),
    "room": ("Data rooms and document control", "Access set per investor, down to a single file.", "data-room.html"),
    "close": ("Fundraising and closing", "Rounds, commitments and private deal records.", "closing.html"),
    "ir": ("Investor relations and portfolio", "Updates, reporting, certificates and portfolio charts.", "investor-relations.html"),
}


def readiness():
    caps = [
        dict(id="profile", nav="Profile strength", sit="You revise the deck again, still unsure what an investor will find missing.", h="Know what's missing before an investor asks.",
             p=["Bring your founder, company and team information together. Profile strength, scored out of 100, shows how much preparation you have completed and what is left.",
                "At 70 you are intro-ready and can choose to switch on Visible to investors. Until you do, you are not in any investor's deal flow."],
             pts=["Sign up with Google, LinkedIn or email, then answer a short set of questions that builds your profile card.", "Link your UK company and Finpulse reads its public Companies House record.", "A to-do list ordered by what matters most at your stage."],
             plan="A score reflects completed profile information. It is not a rating of your business or its chances of funding.", screen=s_readiness()),
        dict(id="blueprint", nav="At a glance and Blueprint", sit="An investor receives a long presentation and still cannot say, in a sentence, what the business does.", h="Explain the business before explaining the round.",
             p=["At a glance is three short answers: who has the problem, what you are doing about it, and what exists today. It is the first thing an investor reads.",
                "The optional Business blueprint gives you room for the reasoning behind it, topic by topic: evidence, market, competition, business model, go-to-market, the round and risks. Build the depth at your own pace."],
             screen=s_glance()),
        dict(id="financial-hub", nav="Financial hub", sit="Past figures live in your accounts, forecasts in Excel and this month's performance in a report you wrote last night.", h="Know your numbers before someone else asks.",
             p=["Enter your figures directly or use the Excel and CSV templates. Choose how many past years to add, whether to enter this year month by month, and how far ahead to project.",
                "Finpulse builds the charts and ratios from what you enter and labels each figure by how it was entered. It never estimates, splits or pre-fills a number."],
             pts=["Works for a company with no revenue yet: enter projections only, or mark the hub not applicable.", "Follows your company's own financial year.", "The same figures feed your investor updates after the round."],
             plan="Figures, charts and measures are in every founder plan. Forecast scenarios and downloadable reports are part of Founder Raise.", screen=s_finhub()),
        dict(id="funding", nav="Funding and ownership", sit="The amount you are raising is on slide twelve. What it is for, and what it costs you in ownership, is somewhere else.", h="Make the amount you're raising mean something.",
             p=["Set out how much you are raising and what each part of it will do. Keep a light cap table of who owns what today.",
                "The dilution calculator shows how a round at a valuation you enter would change each holder's share, so you understand the trade before you discuss terms. Drag the sliders to try it."],
             plan="The calculator models a scenario you enter. It is not a valuation, a statutory register or legal advice. Review the result with your advisers.", screen=s_dilution(), wide=True),
        dict(id="pitch", nav="Pitch deck", sit="You have sent the deck to eleven people and have no idea who opened it.", h="Your pitch should reflect the business you've built.",
             p=["Upload the deck you already have, or build a branded deck and a one-pager from your profile, with your logo and colours. Present it in the browser or download it as a PDF or PowerPoint file.",
                "The share link is private by default. You hold the switches for public viewing and for downloads, and you can see who has opened it and when."],
             plan="An open is a record that someone looked. It is not a sign of intent to invest.", screen=s_deck()),
        dict(id="public-profile", nav="What investors see", wide=True, sit="You want investors to understand the business before they ask for a call, without handing over everything you have.", h="Decide what an investor can read before you have even spoken.",
             p=["Each part of your profile has one setting: Public, After introduction or Private. Public items can be read by investors with a valid investor statement before any introduction. After introduction opens by itself the moment you accept one.",
                "Your data room is always private and is shared folder by folder. Change the settings below and watch an investor's view of Tidewell change."],
             pts=["You can also tick headline figures from your Financial hub to show, each labelled with its month and as founder-entered.", "A public deck reads in the page. It cannot be downloaded before an introduction."],
             plan="Raise details are shown only to investors with a valid investor statement who have accepted the risk warning.", screen=s_visibility_live()),
        dict(id="company", nav="Company dates", sit="You are preparing a round while a confirmation statement quietly comes due.", h="Fundraising doesn't put company obligations on hold.",
             p=["The compliance calendar shows your company's real accounts and confirmation statement dates from Companies House, with reminders as they approach."],
             plan="The calendar is a reminder. Finpulse does not file anything for you.", screen=s_calendar()),
    ]
    faqs = [("Do I have to become visible to investors?", "No. Visibility is a switch you control, and it only becomes available at 70 out of 100. Many founders prepare privately for months."),
            ("Does a higher profile strength mean a better business?", "No. It means more of the profile is complete. Investors make their own judgement from what you have entered and shared."),
            ("Does the Financial hub connect to my accounting software?", "Not today. You enter figures by hand or with the Excel and CSV templates."),
            ("I have no registered company yet. Can I still use Finpulse?", "Yes. You can prepare a profile for an idea or a pre-revenue business. Your card shows that no company is registered yet.")]
    return product("readiness.html", "Investment readiness", "Investment readiness", "Prepare your team, business narrative, figures, pitch and funding plans in private, and choose when to become discoverable.",
                   "A pitch introduces the idea. The detail explains the business.", "Investor readiness is not a pitch deck. It is being able to explain the business, the people, the numbers and the purpose of the round. Finpulse gives founders a private place to do that work before deciding whether to be seen.",
                   "founder", caps, faqs, [R["disc"], R["room"], R["ir"]], F_CTA)


def discovery():
    caps = [
        dict(id="founders", nav="For founders", sit="A list of investors tells you who exists. It does not tell you who would be interested in this business, at this stage, for this amount.", h="Not every investor is relevant to your round.",
             p=["Discover investors shows each investor set against your raise: their stated sectors, stages, cheque sizes and rounds, with a match percentage and their verification status.",
                "Each card also shows what that investor asks to see before accepting an introduction, so you know what to have ready."],
             pts=["Filter to matches of 50%, 75% or 100%, or show everyone.", "Verified and not yet verified investors are listed separately.", "Founder Free includes 5 introduction requests a month and Founder Manage 20. Founder Raise removes the limit, within fair use."], screen=s_discover_live()),
        dict(id="investors", nav="For investors", side="investor", sit="Proposals arrive by email, by referral and by message, most of them outside what you invest in.", h="Your investment thesis shouldn't get lost in your inbox.",
             p=["Set your criteria once: stage, sector, cheque size, the rounds you invest in, and geography. Deal flow then shows visible founders against those criteria, with filters for everything that matters to you.",
                "Deal flow opens once you have signed the investor statement for your category. Save founders you want to come back to."], screen=s_dealflow()),
        dict(id="evaluate", nav="Evaluate", side="investor", sit="Five decks, five structures, five ways of presenting revenue. Comparing them means rebuilding each one in your head.", h="Compare the businesses, not the presentation styles.",
             p=["Every founder profile follows the same layout: the problem and solution, team, funding, figures, one-pager and pitch deck. Put up to three founders side by side.",
                "Each fact carries its source. You can see what comes from Companies House, what an identity check has confirmed and what the founder has entered. A field left empty is shown as not entered, not as a zero."], screen=s_compare()),
        dict(id="introductions", nav="Introductions", sit="A cold message lands without context, and the person receiving it has no easy way to say what they would need to see first.", h="An introduction should be a decision for both sides.",
             p=["Either side can request an introduction, and either side can accept or decline. Investors set in advance the information they want up front, so a request arrives with it attached.",
                "A decline comes with a reason. Both people must be verified before they can connect. If you already know each other, an invitation connects you directly, with no request to wait for."], screen=s_intro()),
    ]
    faqs = [("Is a higher match a recommendation?", "No. The percentage compares criteria that users have entered. It does not assess the quality of a business or the suitability of an investment."),
            ("Can a founder stay out of deal flow?", "Yes. A founder appears only after switching on Visible to investors, and can switch it off again."),
            ("Can investors outside the UK join?", "Yes. Finpulse is built for UK businesses and is open to investors worldwide, subject to the investor statement and identity check. Investors are responsible for complying with the laws of their own country."),
            ("What does an investor see before an introduction?", "Whatever the founder has set to Public: by default the overview, the pitch deck, the one-pager, the raise and the team. Raise details are shown only to investors with a valid investor statement. The data room is always private until the founder shares a folder or a file.")]
    return product("discovery.html", "Discovery and matching", "Discovery and matching", "Explore alignment with stated investment criteria, compare profiles and choose whether to request or accept introductions.",
                   "The first conversation should start with an understanding of fit.", "A founder's round has its own context. An investor's criteria reflect a particular way of investing. Finpulse makes both part of discovery, so each side can decide which conversations are worth having.",
                   "investor", caps, faqs, [R["ready"], R["eng"], R["room"]], BOTH_CTA, caveats=MATCH_CAVEAT + VERIFY_CAVEAT)


def engagement():
    caps = [
        dict(id="relationship", nav="One page per relationship", side="investor", sit="Before every call you rebuild the story so far from old emails, a notes app and three attachments.", h="Pick up where you left off.",
             p=["Each relationship has one page, and it grows as the relationship does. For an investor it starts as the company's profile. Messages, meetings, files and notes appear once you connect, the deal while a round is open, and the holding once you have invested.",
                "Founders have one for each investor. Investors have one for each company. Each side sees its own version, and the page opens on what matters now."], screen=s_company()),
        dict(id="pipeline", nav="Pipeline", sit="Your tracker spreadsheet was accurate on the day you made it.", h="Know where every conversation stands.",
             p=["The board shows every conversation by stage. Cards move by themselves when something happens: an introduction is accepted, a data room is shared, a round opens, an investment is recorded.",
                "Investors get their own columns for reviewing and conversation, and can move cards between them."], screen=s_board_live(), wide=True),
        dict(id="messages", nav="Messages and notes", sit="The question was asked in one thread, answered in another, and the file was sent in a third.", h="Keep the conversation and your own thinking organised.",
             p=["A central inbox holds every message, and each relationship page shows its own thread. Attach a data room folder or file to a message and it opens according to the access you have set.",
                "Private notes sit beside each relationship and are never visible to the other side."], screen=s_messages()),
        dict(id="meetings", nav="Meetings", side="investor", sit="Four emails to find a time, and the meeting still is not in the calendar.", h="Spend the conversation on the business, not on finding a time.",
             p=["Offer several dates and times. The other person picks one, and you add your own video link."],
             plan="Finpulse arranges the meeting. The call itself happens on the video service you already use.", screen=s_meeting()),
        dict(id="network", nav="Invitations", wide=True, sit="You already have two investors and a handful of shareholders. None of them should have to be introduced to you.", h="Start with the people you already know.",
             p=["Enter a name and an email and Finpulse sends a personal invitation with your note. The person lands on a page that says who invited them, joins, and is connected to you straight away. Someone already on Finpulse accepts in one tap.",
                "A founder can paste or upload a list of existing shareholders and invite them all at once. Each one confirms the holding you listed. Try it below: send the invitations, then join as Sam."],
             pts=["Invitations are offered on the dashboard, in Portfolio, in Investor relations and in the main menu.", "One reminder goes on day 7, and you can send an invitation again in one tap."],
             plan="An invited pair can message, share files and meet with each other straight away. The identity check is still needed before any money step, before reaching anyone else and for the Verified badge.", screen=s_invite_live()),
        dict(id="team", nav="Team and communities", sit="Your finance lead needs the Financial hub. Your adviser needs the data room. Neither needs your password.", h="Bring your team in, and build on the networks you belong to.",
             p=["Give co-founders, colleagues and advisers a seat, and choose the areas each one can open.",
                "Communities are spaces run by accelerators, angel networks, sector groups and university programmes, with events, office hours and resources. Founders and investors keep separate spaces."], screen=s_team()),
    ]
    faqs = [("Does Finpulse host video calls?", "No. You propose times in Finpulse and add a link from the video service you already use."),
            ("Can the other side see my notes?", "No. Notes are private to you and the people on your own team who have access to that area."),
            ("What moves a card on the board?", "Real events: a request sent or accepted, a data room shared, a round opened, an investment recorded. Investors can also move cards between their own review columns."),
            ("Do invited contacts skip the checks?", "No. An invited pair can message, share files and meet with each other straight away. The identity check is still needed before any money step, before reaching anyone else and for the Verified badge, and investor statements still apply.")]
    return product("engagement.html", "Engagement and pipeline", "Engagement and pipeline", "Keep conversations, meeting proposals, relevant documents and progress with the people they belong to.",
                   "Every conversation has a history worth keeping.", "An introduction is where a conversation starts. What follows is weeks of questions, documents and meetings. Finpulse keeps all of it with the person it belongs to.",
                   "founder", caps, faqs, [R["disc"], R["room"], R["close"]], BOTH_CTA)


def dataroom():
    caps = [
        dict(id="prepare", nav="Prepare privately", sit="Your documents are spread across a laptop, a shared drive and an accountant's inbox, and you are not sure what an investor will ask for.", h="Prepare the documents before you need to disclose them.",
             p=["Start with a folder structure suited to your company type and stage, then add folders of your own. Your public Companies House record sits alongside, read from the register.",
                "Nothing is shared by default. Any file is saved under its own name with no questions asked, and suggested documents sit beside your files as a guide, never as a list of what is missing."], screen=s_folders()),
        dict(id="access", nav="Granular access", wide=True, sit="A single link to a whole folder gives every investor the same view, whether they are at first conversation or final terms.", h="Not every investor needs to see everything.",
             p=["Decide access investor by investor, down to a single folder or file. For each item choose view only, comment or download. Ask for an NDA first, protect it with a personal 6-digit code, or add a watermark with the viewer's name.",
                "Change the settings below and see what each investor would get."],
             plan="Sharing, NDAs, code protection and comments are in every plan. Watermarks, end dates and several data rooms are part of Founder Raise.", screen=s_permissions()),
        dict(id="records", nav="Viewing records", sit="You shared the forecast last week. Has anyone read it, or should you stop waiting?", h="Know what has been opened, not only what has been sent.",
             p=["Viewing records show who opened which file and when, page by page where the file allows it. Follow up with context."],
             plan="Viewing records are part of Founder Raise. A view is not a sign of intent to invest.", screen=s_records()),
        dict(id="diligence", nav="Due diligence requests", wide=True, sit="Every investor asks for the same documents in a slightly different way, and the founder answers each of them from scratch.", h="Ask once. Answer once.",
             p=["An investor keeps one private list of the documents they usually need for due diligence, each with what they need and why, and a template where it helps. A founder sees it only after connecting, as a checklist at the top of that investor's data room.",
                "The founder answers each item by sharing a file, uploading one or marking it not applicable. Both sides read the same count. Try it as Maya below."],
             plan="The count shows only once you are connected. Before an introduction an investor sees nothing of the data room, not even how many files it holds.", screen=s_diligence_live()),
        dict(id="investors", nav="For investors", side="investor", sit="Documents for one company arrive across four emails and a download link that has since expired.", h="One place for everything a founder has made available.",
             p=["Open exactly what has been shared with you, exchange documents in both directions and keep an NDA record for the pair. Where a file is downloadable you can save a copy into your own documents, filed under that company, so your record survives if the original changes."], screen=s_invroom()),
    ]
    faqs = [("Are NDAs mandatory?", "No. An NDA is a setting you can apply to a file or folder. Signing happens outside Finpulse, and each side marks it signed. An NDA is signed once per pair, not once per file."),
            ("Does view only prevent every kind of copying?", "No. It removes the download. It cannot stop someone photographing a screen."),
            ("What happens when I remove access?", "The person can no longer open the item in Finpulse. Copies they already downloaded or saved stay with them."),
            ("Can Finpulse staff open my documents?", "Finpulse administrators can open documents where needed for legal and support reasons, and every such action is recorded. The terms of use and privacy notice set this out.")]
    return product("data-room.html", "Data rooms and document control", "Data rooms and document control", "Prepare documents privately and decide what each investor can view, comment on or download, with optional access controls.",
                   "Not every investor needs to see everything.", "Your pitch introduces the business. Your forecast explains its direction. Your customer contracts deserve a different level of access altogether. Finpulse lets you set that level for each investor and each file.",
                   "founder", caps, faqs, [R["eng"], R["close"], R["ready"]], BOTH_CTA)


def closing():
    caps = [
        dict(id="founders", nav="For founders", sit="Six investors, three instruments, and a spreadsheet tab called 'commitments v4' that only you can read.", h="One round. Individual arrangements.",
             p=["Open a round with its target, terms and instrument: ordinary or preference shares, an advance subscription agreement, a convertible loan note, a SAFE or another instrument you describe.",
                "Each investor has a private deal with you, holding their commitment and documents. You accept each commitment yourself. Accepted commitments can never total more than the raise, so a round is never oversubscribed by accident. Try it below: accept the waiting commitments, confirm the funds, then record the round as closed."],
             pts=["Suggested closing documents are a guide, never a requirement. Add your own, and see where each one stands with each investor.", "Money and signing can happen in either order. Only unconfirmed money holds back the record.", "Existing shareholders hear first about a new round and can record their interest in one step."],
             plan="Commitments, closing documents and recording the round are in every plan. The closing overview, with its checklist and one document sent to everyone, is part of Founder Raise.", screen=s_round_live(), wide=True),
        dict(id="first-round", nav="Your first round", wide=True, sit="You have never raised before, and the form in front of you assumes you already know what a pre-money valuation is.", h="A first round, one question at a time.",
             p=["A founder who has never had a round is asked five things, one at a time, each with a line of plain English: what investors will receive, how much, the valuation, SEIS or EIS advance assurance and the closing date.",
                "Answer in any order, skip what you do not know yet and change anything later. Your draft round holds only what you typed. Try it as Maya."],
             plan="The explanations are general information, not advice. Finpulse never suggests an amount, a valuation or an instrument.", screen=s_guided_live()),
        dict(id="investors", nav="For investors", side="investor", sit="You agreed terms by email in March. In November you need the signed version and cannot find which thread it is in.", h="Your terms. Your documents. Your record.",
             p=["Your deal shows your commitment, the instrument, your documents and what is still waiting on whom. Only you and the founder can open it. You never see another investor's terms and they never see yours."], screen=s_deal()),
        dict(id="limits", nav="What Finpulse does not do", sit="A closing involves solicitors, bank transfers and filings. It helps to be clear about which part a tool is doing.", h="Finpulse keeps the record. The deal happens between you.",
             p=["Finpulse does not draft your documents, sign them, hold or move investment money, issue shares or file anything at Companies House. It does not advise on terms or negotiate for either side.",
                "What it gives you is one accurate record of what was committed, accepted and confirmed, kept separately for each investor, which carries straight into investor relations when the round closes."]),
    ]
    faqs = [("Can other investors see my terms?", "No. Each deal is open only to the founder and that investor, and to the people on their own teams with access to it."),
            ("Does Finpulse provide e-signature?", "No. Documents are signed outside Finpulse and the signed copy is uploaded and stored."),
            ("Are closing documents required before a round can be recorded?", "No. The suggested documents are a guide. Recording the round as closed waits only for the money to be confirmed in every accepted deal."),
            ("Can a founder without a registered company close a round?", "A founder can prepare and hold conversations before incorporating. Shares can only be issued by a company, so speak to your adviser about incorporating before you close."),
            ("Does Finpulse take a percentage of the round?", "No. Finpulse charges software subscriptions. No fee depends on an introduction, an investment or the amount raised.")]
    return product("closing.html", "Fundraising and closing", "Fundraising and closing", "Organise round information, individual commitments and closing documents, with a separate record for each investor.",
                   "One round. Individual arrangements.", "As discussions turn into commitments, different investors end up with different arrangements. Finpulse keeps the round and each individual record in order, with every party's information kept apart.",
                   "founder", caps, faqs, [R["room"], R["ir"], R["eng"]], BOTH_CTA)


def ir():
    caps = [
        dict(id="founders", nav="For founders", sit="The round closed in spring. By autumn, three investors have each asked for different numbers in different formats.", h="The round closes. The responsibility continues.",
             p=["Investor relations holds your shareholders, their certificates and the documents that belong to each of them. The cap table is kept up to date after each round you record.",
                "Send a regular update from your figures, or upload the report you already write. Different investors can receive different updates."],
             pts=["Review your updated cap table once after each round, then issue every share certificate in one step.", "Share documents privately with all shareholders or chosen ones, and see who has opened them.", "A reminder to file an SH01 at Companies House after an allotment, with a link to the form.", "Track convertible instruments through to conversion."],
             plan="Investor relations tools are part of Founder Manage and Founder Raise. Finpulse's record is not your statutory register of members.", screen=s_ir()),
        dict(id="reporting", nav="Reporting", side="investor", sit="You asked for monthly cash figures. Some months they arrive, some months they do not, and never in the same layout.", h="Agree what progress looks like, then keep it in view.",
             p=["An investor sets what they want reported and how often, for one company or as a default for all. The founder sees it as a short form to fill in, with reminders, and can propose a different frequency.",
                "Submitted figures reach the investor's charts only after the investor has reviewed and accepted them. Until then they are shown faded and marked not yet reviewed, and either side can ask a question. Try it: accept the November update and watch it reach the chart."], screen=s_review_live(), wide=True),
        dict(id="portfolio", nav="Complete portfolio", side="investor", wide=True, sit="Your portfolio lives in a spreadsheet that is accurate as of the last time you had a free evening.", h="Everything you hold, in one portfolio.",
             p=["Companies you backed through Finpulse are kept current by the founder's records. Add the holdings you made elsewhere beside them: they stay private to you, and count at what you say you invested.",
                "Early warnings come from real signals only, each with its source and date: no update for a while, a short runway the company itself reported, or overdue filings at Companies House. The SEIS and EIS estimate asks no questions and shows its working. Try the filter, add a holding and dismiss a warning."],
             pts=["Invite the founder of a holding you added. When they record it, their record replaces yours, so nothing counts twice.", "Download your holdings as CSV or PDF, and each tax year as a pack for your accountant.", "One short email each Monday: what needs you, then what changed."],
             plan="A warning is a fact, never a rating of a company. Values are based on the latest round price, not a current valuation. The estimate is information only, not tax advice.", screen=s_portfolio_live()),
        dict(id="raise-again", nav="Raise again", side="founder", sit="The last round took four months. Most of that was rebuilding things you had already built once.", h="When the next round comes, nobody starts again.",
             p=["Your journey lists how the company has grown inside Finpulse: when you joined, each change of stage and each round, in one dated list. Raise again opens a new draft round with your profile, data room, team, figures, connections and cap table already in place.",
                "Your shareholders are told first. Each sees their share of the new round, for information only, and can record their interest in one step. You confirm or decline it, and nothing is binding on either side."],
             plan="The words are Record your interest, never Invest. Nothing is binding until the closing documents are signed outside Finpulse.", screen=s_journey()),
    ]
    faqs = [("Can I use Finpulse if I am not raising?", "Yes. A founder with existing shareholders can use Finpulse only for investor relations, on Founder Manage."),
            ("Can I bring shareholders who are not on Finpulse yet?", "Yes. Paste or upload your list and Finpulse sends each of them a personal invitation. They join already connected to you and confirm the holding you listed."),
            ("Can other people see the holdings I add myself?", "No. A holding you add is private to you. Founders and other investors never see it."),
            ("Is the SEIS and EIS figure tax advice?", "No. It is an estimate based on the investments recorded in Finpulse, shown with its working. Check it with your accountant."),
            ("Are portfolio figures live?", "No. They are the figures a founder submitted for a period and the investor accepted."),
            ("Can I send my own report?", "Yes. Upload your own document as an update. It is stored once and filed for each investor who received it.")]
    return product("investor-relations.html", "Investor relations and portfolio", "Investor relations and portfolio", "Keep shareholder records, send business updates, review company performance, hold a complete portfolio and raise again without starting over.",
                   "The investment is a milestone. The relationship continues.", "When investors become shareholders, their questions change. They want to know what the business has achieved and what happens next. Finpulse gives founders a practical way to keep them informed and gives investors one view across the companies they hold.",
                   "investor", caps, faqs, [R["close"], R["ready"], R["room"]], BOTH_CTA)


def pricing():
    def price(m, y):
        return f'<div class="price" data-m="{m}" data-y="{y}">{m}</div>'
    plans = f'''<div class="plans" id="founder-plans">
<div class="plan glass" data-side="founder"><span class="for">Getting ready</span><h3>Founder Free</h3><div class="price">£0</div><p class="muted small">No card needed to start.</p>
<ul><li>Profile, At a glance and Business blueprint</li><li>Built or uploaded pitch deck, one-pager and share link</li><li>Financial hub figures, charts and measures</li><li>Purpose of funds and a light cap table</li><li>Data room with 1 GB, sharing, NDAs and codes</li><li>5 introduction requests a month</li><li>Messages, meetings and your pipeline</li><li>Commitments and closing records</li></ul><p class="moment">For the moments <b>Meet</b> and <b>Get to know each other</b></p><a class="btn btn-ghost" href="{SIGNUP_F}">Start free</a></div>
<div class="plan glass" data-side="founder"><span class="for">After the round</span><h3>Founder Manage</h3>{price("£89.99 <small>a month + VAT</small>", "£899.90 <small>a year + VAT</small>")}<p class="muted small">14-day free trial. For looking after shareholders.</p>
<ul><li>Everything in Founder Free</li><li>Cap table kept up to date after each round</li><li>Investor updates, by form or uploaded report</li><li>Share certificates and shareholder documents</li><li>Exports of the cap table and shareholder records</li><li>20 introduction requests a month</li><li>10 GB of data room storage</li></ul><p class="moment">For the moments <b>Stay close</b> and <b>Raise again</b></p><a class="btn btn-primary" data-plan-link href="{SIGNUP_F}?next=%2Fsettings%2Fplan%3Fchoose%3Dfounder-manage%26interval%3Dmonth">Try Manage free for 14 days</a></div>
<div class="plan glass feat" data-side="founder"><span class="for">Actively raising</span><h3>Founder Raise</h3>{price("£129.99 <small>a month + VAT</small>", "£1,299.90 <small>a year + VAT</small>")}<p class="muted small">14-day free trial. Includes everything in Manage.</p>
<ul><li>Unlimited introduction requests, within fair use</li><li>20 GB of data room storage</li><li>Forecasts and scenarios: bear, base and bull</li><li>Downloadable Financial hub reports</li><li>Several data rooms, end dates and watermarks</li><li>Who opened what, page by page</li><li>Decline-reason insights and who viewed your profile</li><li>Closing overview with a checklist</li></ul><p class="moment">For the moment <b>Agree the deal</b></p><a class="btn btn-primary" data-plan-link href="{SIGNUP_F}?next=%2Fsettings%2Fplan%3Fchoose%3Dfounder-raise%26interval%3Dmonth">Try Raise free for 14 days</a></div>
<div class="plan glass" data-side="investor" id="investors"><span class="for">Every investor</span><h3>Investor workspace</h3><div class="price">Free <small>currently</small></div><p class="muted small">Open to investors worldwide.</p>
<ul><li>Deal flow against your criteria, with every filter</li><li>Compare up to three founders</li><li>Pipeline, messages and meetings</li><li>Documents shared with you, filed by company</li><li>Your private deal records</li><li>Reporting requirements and portfolio charts</li><li>A complete portfolio, with holdings made elsewhere</li><li>Early warnings and the SEIS and EIS estimate</li></ul><p class="moment">For <b>every moment</b></p><a class="btn btn-primary" href="{SIGNUP_I}">Join as an investor</a></div></div>'''
    Y, N = '<span class="yes" role="img" aria-label="Included"></span>', '<span class="no" role="img" aria-label="Not included">–</span>'
    rows = [("Prepare", None), ("Profile, At a glance, Business blueprint and one-pager", (Y, Y, Y)), ("Pitch deck, built or uploaded, with a share link", (Y, Y, Y)),
            ("Purpose of funds and a light cap table", (Y, Y, Y)), ("Financial hub figures, charts and measures", (Y, Y, Y)),
            ("Forecasts and scenarios (bear, base, bull)", (N, N, Y)), ("Downloadable Financial hub reports", (N, N, Y)),
            ("Connect", None), ("Matched investors and accepting requests", (Y, Y, Y)), ("Introduction requests you can send each month", ("5", "20", "Unlimited, fair use")),
            ("Who viewed your profile: the count", (Y, Y, Y)), ("Who viewed your profile: names and dates", (N, N, Y)), ("Decline-reason insights", (N, N, Y)),
            ("Engage", None), ("Messages, meetings and your pipeline", (Y, Y, Y)), ("Sharing, view, comment and download levels, NDAs, code protection", (Y, Y, Y)),
            ("Data room storage", ("1 GB", "10 GB", "20 GB")), ("Several data rooms, end dates and watermarks", (N, N, Y)), ("Who opened what, with page-by-page records", (N, N, Y)),
            ("Close", None), ("Commitments, closing documents and recording the round", (Y, Y, Y)), ("Closing overview: checklist and one document to everyone", (N, N, Y)),
            ("Manage", None), ("Cap table kept up to date after each round", (N, Y, Y)), ("Investor updates, by form or uploaded report", (N, Y, Y)),
            ("Share certificates and shareholder documents", (N, Y, Y)), ("Exports of the cap table and shareholder records (CSV)", (N, Y, Y)),
            ("Company and network", None), ("Compliance calendar with Companies House dates and reminders", (Y, Y, Y)), ("Join and post in communities", (Y, Y, Y)), ("Start a community", (N, Y, Y)),
            ("In every plan", None), ("Identity checks, reporting a person or content, blocking", (Y, Y, Y)), ("14-day free trial", ("–", Y, Y))]
    tr = "".join(f'<tr class="grp"><td colspan="4">{a}</td></tr>' if b is None else f'<tr><td>{a}</td><td>{b[0]}</td><td>{b[1]}</td><td>{b[2]}</td></tr>' for a, b in rows)
    billing = faq([
        ("Is the investor workspace free?", "Yes, currently. If that changes, existing investors will be told in advance."),
        ("Is there a free trial?", "Yes. Founder Manage and Founder Raise each come with a 14-day free trial. Founder Free is free for as long as you use it."),
        ("How does annual billing work?", "An annual subscription costs ten times the monthly price, so you get twelve months for the price of ten. Founder Manage is £899.90 a year and Founder Raise is £1,299.90 a year, each plus VAT."),
        ("Are prices shown with VAT?", "Prices are shown excluding VAT. VAT is added at checkout where it applies."),
        ("Can I change or cancel my plan?", "Yes, from Settings. To stop a renewal, downgrade or cancel at least 7 days before the renewal date. The terms of use set out the full billing and cancellation terms."),
        ("What happens to my files if I downgrade?", "If you are over the lower plan's storage limit you cannot upload more, and you have 30 days to bring your storage under the limit. Files stay viewable and downloadable during that time."),
        ("Does Finpulse charge a success fee?", "No. Finpulse charges software subscriptions only. No fee depends on an introduction, an investment or the amount raised, and ranking or placement is never sold.")])
    body = f'''<section class="page-hero" data-side="founder"><div class="wrap"><p class="crumbs">Pricing</p><h1>Choose a workspace that fits where you are today.</h1>
<p class="lede">Some founders are preparing to meet investors. Some are agreeing a round. Others are looking after the shareholders they already have. Each plan fits a moment in the relationship, so start free and move when the work calls for it.</p>
<div class="rowx" style="margin-top:26px;justify-content:flex-start;flex-wrap:wrap;gap:16px"><div class="bill" role="group" aria-label="Billing period"><button type="button" data-bill="m" aria-pressed="true">Monthly</button><button type="button" data-bill="y" aria-pressed="false">Annual</button></div><span class="micro">Annual: twelve months for the price of ten.</span></div></div></section>
<section class="sec-tight"><div class="wrap stack-lg" data-beat="founder"><h2 class="sr">Founder plans and the investor workspace</h2>{plans}
<p class="caveat">Some Founder Raise tools are open to every founder for now: the dilution calculator, extra deck templates and fonts, the PowerPoint download, and the names of people who open your share link.</p></div></section>
<section class="sec-tight band-white" id="compare"><div class="wrap stack-lg"><h2 data-beat="founder">Compare founder plans</h2>
<div class="cmp-pick seg" role="group" aria-label="Plan to compare"><button type="button" data-cmp="1" aria-pressed="true">Free</button><button type="button" data-cmp="2" aria-pressed="false">Manage</button><button type="button" data-cmp="3" aria-pressed="false">Raise</button></div>
<div class="cmp-wrap glass"><table class="cmp" data-show="1"><thead><tr><th scope="col">What you can do</th><th scope="col">Founder Free</th><th scope="col">Founder Manage</th><th scope="col">Founder Raise</th></tr></thead><tbody>{tr}</tbody></table></div></div></section>
<section class="sec-tight" id="billing"><div class="wrap stack-lg"><h2 data-beat="both">Billing questions</h2>{billing}
<p class="also">Want to look before choosing? <a href="features.html">Explore the product</a><a href="organisations.html">Talk about a partnership</a><a href="contact.html">Ask a question</a></p></div></section>'''
    return page("pricing.html", "Finpulse pricing", "Compare founder plans and the current free investor workspace. Founder Free, Founder Manage and Founder Raise, monthly or annual.", body + closing_band(),
                "Finpulse pricing page. Shows Founder Free, Founder Manage and Founder Raise with a monthly and annual toggle, the free investor workspace, a full plan comparison table and billing questions.")


def trust():
    secs = [
        ("Private by default.", ["A founder is not discoverable just because they registered. Visibility is a switch, available once the profile reaches 70 out of 100, and it can be switched off again.",
                                "Private documents are never part of deal flow. Information on the public Companies House register is public in its own right, and Finpulse shows it as exactly that."], s_readiness(), "founder"),
        ("Know what has been checked.", ["Finpulse checks identity through an ID verification provider. Where a founder links a UK company, the company must be in good standing and the founder must be an officer or person with significant control on its record.",
                                        "Profiles show Verified or Not yet verified, and each fact carries its source: Companies House, a check, or entered by the founder. Two people must both be verified before they can connect.",
                                        "Verified is not an endorsement, a judgement on an investment or a guarantee against fraud. It is also separate from Companies House's own statutory identity verification."], s_compare(), "investor"),
        ("Decide the level of access.", ["Choose which investor sees which folder or file, and whether they can view, comment or download. Add an NDA requirement, a personal code or a watermark where a document deserves it.",
                                        "Private notes are yours alone. Each deal is open only to the founder and that investor. A copy that has been downloaded stays with the person who downloaded it."], s_invroom(), "investor"),
    ]
    out = "".join(f'<section class="sec-tight"><div class="wrap"><div class="split{" flip" if k % 2 else ""}" data-side="{sd}"><div class="stack" data-beat="{sd}"><h2>{h}</h2>{"".join(f"<p>{p}</p>" for p in ps)}</div><div>{sc}</div></div></div></section>' for k, (h, ps, sc, sd) in enumerate(secs))
    limits = "".join(f"<div><h3>{h}</h3><p class='muted'>{p}</p></div>" for h, p in [
        ("What Finpulse is", "Software. Founders prepare materials, compare investor criteria, request introductions and record round progress. Investors compare profiles, review what is shared with them and keep records. Both sides choose whom to contact."),
        ("What Finpulse is not", "Finpulse is not FCA-authorised. It does not advise on investments, tax or law, negotiate for you, execute investment orders, sign transaction documents, handle investment money or issue shares."),
        ("How Finpulse is paid", "Software subscriptions only. No fee depends on an introduction, an investment or the amount raised. Ranking and placement are never sold."),
        ("Protecting your account", "Sign in with a password, Google or LinkedIn, and add two-step sign-in with an authenticator app from Settings. You can report a person or a piece of content, and block someone, on every plan."),
        ("Your data is yours to take or remove", "Download a copy of your data or delete your account yourself, from Settings, without asking us first."),
        ("Your data", "Finpulse Solutions Limited is registered with the Information Commissioner's Office, registration ZC260216. The privacy notice sets out what is collected, why, who processes it and how long it is kept."),
    ])
    body = f'''<section class="page-hero" data-side="investor"><div class="wrap"><p class="crumbs">Trust and verification</p><h1>Confidence begins with knowing what you control.</h1>
<p class="lede">Business information is sensitive. Finpulse is built so that founders and investors decide how they take part and what they make available. This page says what is checked, what you control, and what we do not claim.</p></div></section>
{out}<section class="sec-tight"><div class="wrap stack-lg"><h2 data-beat="both">Plainly stated</h2><div class="values">{limits}</div>{VERIFY_CAVEAT}
<div class="cta-row"><a class="btn btn-ghost" href="{APP}/privacy">Read the privacy notice</a><a class="btn btn-ghost" href="{APP}/terms">Read the terms of use</a><a class="btn btn-ghost" href="contact.html">Raise a privacy or security concern</a></div></div></section>'''
    return page("trust.html", "Trust and verification", "Understand visibility, document permissions, verification scope and data practices before choosing how to take part.", body + closing_band() + sample(),
                "Finpulse trust and verification page. Explains private-by-default visibility, what identity and company checks cover, document access controls, what Finpulse is and is not, and links to the privacy notice and terms.")


def about():
    vals = "".join(f"<div><h3>{h}</h3><p class='muted'>{p}</p></div>" for h, p in [
        ("Trust is earned, not assumed.", "We show what has been checked and what has not, and we keep privacy as the default."),
        ("Credibility comes from substance.", "A polished deck, a badge or a complete profile is not the same as a good business. We keep those things apart."),
        ("People matter more than transactions.", "Introductions are mutual, conversations keep their context, and nobody is a lead to be chased."),
        ("Innovation should solve a real problem.", "We remove repeated work. We do not add technology for the sake of it."),
        ("Integrity means saying it straight.", "Honest prices, accurate claims and clear limits. No invented proof and no manufactured urgency."),
        ("Autonomy means the choice is yours.", "Visibility, introductions, NDAs and access are decisions you make, one at a time."),
        ("Long-term thinking outlasts a round.", "Closing is a milestone. We build for the years of ownership that follow it.")])
    body = f'''<section class="page-hero"><div class="wrap"><p class="crumbs">About</p><h1>Fundraising is about people, not just capital.</h1>
<p class="lede">A founder explaining a business they believe in. An investor trying to understand the people, the information and the ambition behind it. The work between those two points of view tends to scatter across presentations, spreadsheets, inboxes and document links.</p></div></section>
<section class="sec-tight"><div class="wrap split split-top"><p class="quote" data-beat="both">Finpulse exists to bring greater clarity and human connection to fundraising.</p>
<div class="stack"><p>A pitch deck can start a conversation. It cannot hold the history of that conversation, the documents behind it, the decisions made along the way or the updates that follow.</p>
<p>Finpulse gives that process a coherent home. Founders prepare before they are ready to be seen and decide what they disclose and when. Investors understand businesses in context and engage on their own terms. When a round closes, the information and the connections that brought people together stay useful.</p>
<p>We do not make investment decisions for people. We give them the tools to make their own.</p></div></div></section>
<section class="sec-tight"><div class="wrap"><h2 class="sr">Purpose, vision and mission</h2><div class="tiles">
<div class="glass" style="padding:26px"><h3>Our purpose</h3><p class="muted" style="margin-top:8px">Bring greater clarity and human connection to fundraising.</p></div>
<div class="glass" style="padding:26px"><h3>Our vision</h3><p class="muted" style="margin-top:8px">A more connected, transparent and accessible private investment ecosystem.</p></div>
<div class="glass" style="padding:26px"><h3>Our mission</h3><p class="muted" style="margin-top:8px">Give founders and investors the tools to work with clarity, confidence and control throughout the investment lifecycle.</p></div></div></div></section>
<section class="sec-tight"><div class="wrap stack-lg"><h2 data-beat="both">What we believe</h2><div class="values">{vals}</div></div></section>
<section class="sec-tight"><div class="wrap split split-top"><h2 data-beat="investor">Innovation, used on purpose.</h2><div class="stack"><p>We add technology where it removes repeated work, and nowhere else. A pipeline board that moves by itself when something happens. Figures entered once and sent to each investor in the form they asked for. Company dates read from the public register so nobody retypes them.</p>
<p>We leave judgement to people. Finpulse compares stated criteria. It does not score a business, recommend an investment or predict an outcome.</p></div></div></section>
<section class="sec-tight band-white"><div class="wrap founder-note"><div class="stack" data-beat="founder"><h2>A note from the founder.</h2></div>
<div class="stack"><p>Finpulse was started by Avvan Nanabhai, who has spent his career on the finance side of growing businesses. He began in credit assessment, then joined a company finance team as a finance assistant and rose to finance controller, and he holds an MBA in Project Management and Strategy.</p>
<p>That work covered business funding, financial planning and reporting, international treasury and preparing a company for M&amp;A: the same figures, documents and questions that pass between a founder and an investor. Finpulse is built from that side of the table.</p>
<p class="draft" data-draft>Avvan's own note goes here once he has approved the final wording. Nothing will be written on his behalf.</p>
<p class="sign">Avvan Nanabhai<span>Founder, Finpulse Solutions Limited</span></p></div></div></section>
<section class="sec-tight"><div class="wrap split split-top"><h2 data-beat="founder">Built in the UK, for UK businesses.</h2><div class="stack"><p>Finpulse is made by Finpulse Solutions Limited, a company registered in England and Wales and working from Edinburgh. It is built around UK company records, sterling and the way UK rounds are put together, and it is open to investors anywhere in the world.</p>
<p>Technology is our tool. People are our purpose.</p><p><a class="textlink" href="contact.html">Get in touch</a></p></div></div></section>'''
    return page("about.html", "About Finpulse", "Why Finpulse is built around people, information, trust and continuity throughout the investment lifecycle.", body + closing_band(),
                "About Finpulse. Sets out the company's purpose, vision, mission and seven beliefs about fundraising, and where it is based.")


FAQS = [
    ("The basics", [
        ("What is Finpulse?", "Finpulse simplifies the whole relationship between founders and investors, from first introduction to every round after. It is a fundraising and investor relations workspace for UK businesses and investors worldwide."),
        ("Is it a crowdfunding site or a marketplace?", "No. Finpulse is software. It does not offer investments to the public, take a share of a round or recommend investments. Founders and investors each work in their own account and connect by choice."),
        ("Who can join?", "Founders of UK businesses at any stage, including people who have not registered a company yet, and investors anywhere in the world. Everyone must be 18 or over."),
        ("Do I have to follow the stages in order?", "No. The stages are a guide. Use the parts you need, in the order that suits you."),
        ("Can I bring people I already know?", "Yes. Enter a name and an email and Finpulse sends a personal invitation. You are connected as soon as they join. A founder can invite all existing shareholders at once.")]),
    ("Visibility and matching", [
        ("Will investors see me as soon as I sign up?", "No. You become visible only by switching on Visible to investors, once your profile reaches 70 out of 100."),
        ("What does 70 out of 100 mean?", "It is the level of profile completion at which you can choose to be visible and request introductions. It is not a rating of your business."),
        ("What does a match percentage mean?", "It compares criteria entered by an investor with information entered by a founder. It is not a recommendation, a suitability assessment or a probability of funding."),
        ("What does Verified mean?", "The identity check and, where a UK company is linked, the company checks have been passed. It does not certify a business or an investment.")]),
    ("Documents and conversations", [
        ("Is my pitch deck public?", "No. The share link is private by default. You control the switches for public viewing and for downloads."),
        ("Can I share a single file with a single investor?", "Yes. Access is set per investor, per folder and per file."),
        ("Is an NDA required?", "Only where you choose to require one. Signing happens outside Finpulse and each side marks it signed."),
        ("Can someone keep a file they downloaded?", "Yes. Removing access cannot retrieve a copy that has already been downloaded."),
        ("Can I use my own deck and my own figures?", "Yes. Upload your deck, and enter figures by hand or with the Excel and CSV templates. There is no live link to accounting software."),
        ("Can I arrange meetings in Finpulse?", "Yes. Offer several times, the other person picks one, and you add your own video link.")]),
    ("Rounds and after", [
        ("Can other investors see my terms?", "No. Each deal is private to the founder and that investor."),
        ("Does Finpulse replace my solicitor or accountant?", "No. Use Finpulse alongside your advisers. It organises information and keeps records. It does not give legal, tax or investment advice."),
        ("Does Finpulse file accounts or issue shares?", "No. It shows your Companies House dates and keeps your records. Filings and share issues are done by you and your advisers."),
        ("Are closing documents required?", "No. Suggested documents are a guide. Recording a round as closed waits only for the money to be confirmed in every accepted deal."),
        ("What happens when I raise again?", "Your profile, data room, team, figures, connections and cap table carry over. Your shareholders are told first and can record their interest in the new round."),
        ("Can I use Finpulse when I am not raising?", "Yes. Many of its tools are for looking after existing shareholders, and investors can keep a complete portfolio here.")]),
    ("Plans", [
        ("Is it free for investors?", "Yes, currently."),
        ("What do founders pay?", "Founder Free costs nothing. Founder Manage is £89.99 a month or £899.90 a year. Founder Raise is £129.99 a month or £1,299.90 a year. Prices exclude VAT, and both paid plans start with a 14-day free trial."),
        ("Can I invite my team?", "Yes. Give colleagues and advisers a seat and choose the areas each can open.")]),
]


def faqpage():
    out = "".join(f'<section class="sec-tight"><div class="wrap split split-top"><h2 data-beat="both">{g}</h2>{faq(items)}</div></section>' for g, items in FAQS)
    body = f'''<section class="page-hero"><div class="wrap"><p class="crumbs">Resources / FAQ</p><h1>Frequently asked questions.</h1><p class="lede">Straight answers about visibility, matching, documents, rounds and plans. If yours is not here, <a href="contact.html">ask us</a>.</p></div></section>{out}
<section class="sec-tight"><div class="wrap stack">{MATCH_CAVEAT}{VERIFY_CAVEAT}</div></section>'''
    return page("faq.html", "Finpulse questions and answers", "Find answers about founder visibility, investor accounts, pricing, matching, document access and more.", body + closing_band(),
                "Finpulse frequently asked questions, grouped into the basics, visibility and matching, documents and conversations, rounds, and plans.")


def contact():
    topics = "".join(f"<div><h3>{h}</h3><p class='muted'>{p}</p></div>" for h, p in [
        ("Founder or investor accounts", "Questions about signing up, verification, your profile or your plan."),
        ("Billing", "Invoices, VAT, changing plan or cancelling."),
        ("Organisations", "Accelerators, angel networks and advisers who want to talk about using Finpulse with their founders or members."),
        ("Privacy or security", "Requests about your data, or a concern you want us to look at.")])
    body = f'''<section class="page-hero"><div class="wrap"><p class="crumbs">Company / Contact</p><h1>How can we help?</h1>
<p class="lede">Email us and say which of the topics below your question is about. If you already have an account, the help desk inside Finpulse is the quickest route.</p>
<div class="band stack" style="margin-top:28px;max-width:760px"><h2 style="font-size:clamp(1.5rem,3vw,2.2rem)">info@finpulse.co.uk</h2>
<div class="cta-row"><a class="btn btn-primary" href="mailto:info@finpulse.co.uk">Write an email</a><a class="btn btn-ghost" href="{SIGNIN}">Sign in to use the help desk</a></div>
<p class="micro">Please do not send identity documents, financial records or confidential deal information by email.</p></div></div></section>
<section class="sec-tight"><div class="wrap stack-lg"><h2 data-beat="both">What to write to us about</h2><div class="values">{topics}</div></div></section>
<section class="sec-tight"><div class="wrap split split-top"><h2>Company details</h2><div class="stack"><p>Finpulse Solutions Limited, registered in England and Wales under company number 15698118.</p>
<p>Trading address: 19/1 Saughton Mains Park, Edinburgh, EH11 3NQ, Scotland.</p><p>Registered office: 5th Floor, 167–169 Great Portland Street, London W1W 5PF, United Kingdom.</p>
<p>VAT number GB 485119278. ICO registration ZC260216.</p><p><a class="textlink" href="https://www.linkedin.com/company/finpulse-solutions">Finpulse on LinkedIn</a></p></div></div></section>'''
    return page("contact.html", "Contact Finpulse", "Get in touch about founder or investor accounts, billing, organisations or privacy.", body,
                "Contact page for Finpulse with the support email address, the topics to write about and the company's registered details.")


# Who each capability is for. Written out by hand: it is never taken from a section's colour. Every section of the six
# product pages must be listed here, or the build stops.
AUDIENCE = {
    ("readiness.html", "profile"): "founder", ("readiness.html", "blueprint"): "founder", ("readiness.html", "financial-hub"): "founder",
    ("readiness.html", "funding"): "founder", ("readiness.html", "pitch"): "founder", ("readiness.html", "company"): "founder", ("readiness.html", "public-profile"): "founder",
    ("discovery.html", "founders"): "founder", ("discovery.html", "investors"): "investor", ("discovery.html", "evaluate"): "investor",
    ("discovery.html", "introductions"): "both",
    ("engagement.html", "relationship"): "both", ("engagement.html", "pipeline"): "both", ("engagement.html", "messages"): "both",
    ("engagement.html", "meetings"): "both", ("engagement.html", "network"): "both", ("engagement.html", "team"): "both",
    ("data-room.html", "prepare"): "founder", ("data-room.html", "access"): "founder", ("data-room.html", "records"): "founder",
    ("data-room.html", "investors"): "investor", ("data-room.html", "diligence"): "both",
    ("closing.html", "founders"): "founder", ("closing.html", "investors"): "investor", ("closing.html", "limits"): "both", ("closing.html", "first-round"): "founder",
    ("investor-relations.html", "founders"): "founder", ("investor-relations.html", "reporting"): "both", ("investor-relations.html", "portfolio"): "investor", ("investor-relations.html", "raise-again"): "both",
}
# Capabilities that run across the workspace and have no section of their own on a product page: (label, link, audience, search words)
ACROSS = [
    ("Founder dashboard", "founders.html", "founder", "dashboard home next step what to do profile strength raise"),
    ("Investor dashboard", "investors.html", "investor", "dashboard home deal flow portfolio requests"),
    ("Team seats", "engagement.html#team", "both", "team seats members co-founder adviser accountant access roles"),
    ("Communities", "organisations.html#communities", "both", "communities community spaces events office hours resources cohort accelerator angel network programme shared deals"),
    ("Identity and company verification", "trust.html", "both", "verification verified identity check companies house security"),
    ("Two-step sign-in and account security", "trust.html", "both", "security two-step authentication authenticator password google linkedin sign in report block"),
    ("Download your data or delete your account", "trust.html", "both", "account management export download data delete account privacy"),
    ("Plans and billing", "pricing.html", "founder", "plan billing price subscription trial monthly annual manage raise free"),
]
WHO = {"founder": "Founders", "investor": "Investors", "both": "Both sides"}


def features():
    """A directory: every capability, findable by name or by side. A capability for both sides shows under either filter."""
    for build in (readiness, discovery, engagement, dataroom, closing, ir):
        build()                                   # fills DIRECTORY
    # the directory follows the five moments of the relationship; a page can be split between two of them
    groups = [("Meet", "Prepare in private, decide what investors can read, and choose your introductions.", "founder", [("readiness.html", None), ("discovery.html", None)], []),
              ("Get to know each other", "Conversations, meetings and documents, with access decided person by person.", "investor", [("engagement.html", None), ("data-room.html", None)], []),
              ("Agree the deal", "The round, each investor's private deal and the record of what was committed and confirmed.", "founder", [("closing.html", None)], []),
              ("Stay close", "Shareholder records, updates, reporting and a portfolio that holds everything.", "investor", [("investor-relations.html", ["founders", "reporting", "portfolio"])],
               [("SEIS and EIS estimate", "investor-relations.html#portfolio", "investor", "seis eis tax relief estimate accountant"),
                ("Early warnings", "investor-relations.html#portfolio", "investor", "early warnings runway overdue no update signals")]),
              ("Raise again", "The next round, with everything carried over and shareholders told first.", "founder", [("investor-relations.html", ["raise-again"])],
               [("Follow-on interest", "investor-relations.html#raise-again", "both", "follow-on follow on interest new round shareholders pro rata share"),
                ("Your company journey", "investor-relations.html#raise-again", "both", "journey stages rounds history growth"),
                ("Invite all your shareholders", "engagement.html#network", "founder", "invite invitation shareholders bulk list csv")])]
    li = lambda href, lab, who, kw: f'<li data-who="{who}" data-k="{lab.lower()} {kw}"><a href="{href}">{lab}<span>{WHO[who]}</span></a></li>'
    out = ""
    for n, (g, d, side, pages, extra) in enumerate(groups, 1):
        items, opens = "", ""
        for pg, only in pages:
            name, caps = DIRECTORY[pg]
            opens += f'<p><a class="textlink" href="{pg}">{name}</a></p>'
            for cid, lab, _colour, kw in caps:
                if only is not None and cid not in only:
                    continue
                if only is None and pg == "investor-relations.html":
                    continue
                lab = f"{name}, {lab[0].lower() + lab[1:]}" if lab.lower().startswith(("for ", "what finpulse")) else lab   # a label must make sense on its own
                items += li(f"{pg}#{cid}", lab, AUDIENCE[(pg, cid)], f"{name.lower()} {kw}")
        items += "".join(li(href, lab, who, kw) for lab, href, who, kw in extra)
        out += f'<div class="dir-group" data-side="{side}"><div><p class="dir-n">Moment {n} of 5</p><h2>{g}</h2><p>{d}</p>{opens}</div><ul class="dir-list">{items}</ul></div>'
    out += ('<div class="dir-group" data-side="founder"><div><h2>Across your workspace</h2><p>Your dashboard, your people, your security and your account.</p></div><ul class="dir-list">'
            + "".join(li(href, lab, who, kw) for lab, href, who, kw in ACROSS) + "</ul></div>")
    hero = '''<section class="page-hero"><div class="wrap"><p class="crumbs">Features</p><h1>Find the part of Finpulse you need.</h1>
<p class="lede">Everything the platform does today, grouped by the five moments of a founder and investor relationship. Each link opens the screen and the limits for that capability.</p>
<div class="dir-find" data-dir><label class="sr" for="dirq">Search features</label><input id="dirq" type="search" placeholder="Search, for example NDA or cap table" autocomplete="off">
<span class="seg" role="group" aria-label="Show features for"><button type="button" data-dir-who="all" aria-pressed="true">Everyone</button><button type="button" data-dir-who="founder" aria-pressed="false">Founders</button><button type="button" data-dir-who="investor" aria-pressed="false">Investors</button></span></div></div></section>'''
    body = hero + f'<section class="sec-tight"><div class="wrap" data-beat="both">{out}<p class="dir-none" hidden aria-live="polite">Nothing matches that. Try a shorter word, or <a href="contact.html">ask us</a>.</p></div></section>'
    return page("features.html", "Finpulse features", "A directory of everything Finpulse does today, from business preparation and document permissions to fundraising records and portfolio reporting.", body + closing_band(),
                "Finpulse features directory. Lists every capability across investment readiness, discovery and matching, engagement and pipeline, data rooms, fundraising and closing, investor relations and portfolio, plus dashboards, communities, team seats, security and account management, with search and a founder or investor filter.")


def organisations():
    who = "".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in [
        ("Accelerators", "Your cohort leaves with an investor-ready profile and a place to stay in touch, with you and with each other."),
        ("Incubators", "Early founders prepare the same way, so your team coaches the business instead of fixing the paperwork."),
        ("Angel networks", "Every company reaches your members in one structure, and each member keeps their own notes and deal terms."),
        ("University programmes", "Student and spin-out founders arrive connected to the people supporting them, and stay connected after they graduate."),
        ("Professional advisers", "Work inside your client's own workspace, on the areas they open to you, without another set of emailed files.")])
    caps = [
        ("Run a founder space and an investor space, side by side.", ["A community is a space you run for a group: a cohort, an angel network, a sector group or a university programme. What the group is for comes first: its events and office hours, your resources and, in an investor space, the deals shared with it.",
            "A programme is two linked spaces under one organiser. Nothing in one shows in the other. A founder reaches your investors only when they agree to be shared, and each member who wants to invest asks for their own introduction. Switch between the two spaces below."], s_community_live(), "investor"),
        ("Introduce people who are already connected.", ["When you bring a founder and an investor together, an invitation connects them the moment they join. Nobody waits on an introduction request.",
            "Each founder still decides their own visibility and what they share, file by file. Your introduction opens the door. It does not open their data room."], None, "founder"),
        ("Advise from inside the client's workspace.", ["A founder gives an accountant, lawyer or mentor a seat on their team and chooses the areas that person can open, such as the Financial hub or the data room.",
            "You work on the live figures and documents. The founder stays the owner and can change or remove a seat at any time."], s_team(), "founder"),
        ("Compare businesses, not presentation styles.", ["Every founder profile follows one structure: problem and solution, team, funding, figures, one-pager and deck. Your members read the tenth company as easily as the first.",
            "Each fact carries its source, so what has been checked stays apart from what a founder has entered."], s_compare(), "investor")]
    out = ""
    for k, (h, ps, sc, sd) in enumerate(caps):
        text = f'<div class="stack" data-beat="{sd}"><h2>{h}</h2>{"".join(f"<p>{x}</p>" for x in ps)}</div>'
        out += (f'<section class="cap field" id="communities" data-side="{sd}"><div class="wrap stack-lg"><div class="split split-top">{text.replace("</h2>", "</h2></div><div class=\"stack\">", 1)}</div>{sc}</div></section>' if k == 0
                else f'<section class="cap{" field" if k % 2 == 0 else ""}" data-side="{sd}"><div class="wrap"><div class="split{" flip" if k % 2 else ""}">{text}<div>{sc}</div></div></div></section>' if sc
                else f'<section class="cap{" field" if k % 2 == 0 else ""}" data-side="{sd}"><div class="wrap"><div class="split split-top">{text.replace("</h2>", "</h2></div><div class=\"stack\">", 1)}</div></div></section>')
    mail = "mailto:info@finpulse.co.uk?subject=Finpulse%20for%20organisations"
    questions = faq([
        ("What tools does an organiser get?", "Members and applications, events and office hours, resources and announcements for each space you run. Sharing founders with an investor space is agreed with Finpulse for each organisation."),
        ("Can we onboard a whole cohort at once?", "Invite members to your space by link or by email, and each person sets up their own account. A space can be open, by application or by invitation."),
        ("Does Finpulse pool money or run a syndicate?", "No. Finpulse never pools money, sets up a vehicle or takes commitments in a community. A member who wants to invest asks for their own introduction and has their own private deal."),
        ("Can Finpulse carry our own branding?", "No. Finpulse is not offered as a white-label product."),
        ("Do we see our founders' data rooms or figures?", "Only what each founder chooses to open to you. Supporting a founder does not give you access to anything by default."),
        ("What does it cost?", "The investor workspace is currently free, and founders can start on Founder Free. Talk to us about a community for your programme.")])
    body = f'''<section class="page-hero" data-side="investor"><div class="wrap"><p class="crumbs">For organisations</p><h1>Your network is your value. Give it somewhere to keep working.</h1>
<p class="lede">You bring founders and investors together. Finpulse helps those relationships carry on between your events, after your programme and through every round that follows.</p>
<div class="cta-row" style="margin-top:26px"><a class="btn btn-primary" href="{mail}">Talk to us about your programme</a><a class="btn btn-ghost" href="features.html">Explore the product</a></div></div></section>
<section class="sec-tight"><div class="wrap"><h2 class="sr">Who it is for</h2><div class="who-grid">{who}</div></div></section>{out}
<section class="sec-tight"><div class="wrap stack-lg"><h2 data-beat="both">Questions organisations ask</h2>{questions}
<p><a class="textlink" href="{mail}">Email info@finpulse.co.uk</a></p></div></section>'''
    return page("organisations.html", "Finpulse for organisations", "How accelerators, incubators, angel networks, university programmes and advisers keep their founder and investor networks working with Finpulse.", body + closing_band(),
                "Finpulse for organisations. Explains how accelerators, incubators, angel networks, university entrepreneurship programmes and professional advisers can use Finpulse: linked founder and investor spaces, invitations, team seats and standard founder profiles.")


def notfound():
    body = '''<section class="nf"><div class="wrap"><svg viewBox="0 0 320 60" aria-hidden="true"><path d="M4 30H110L124 8L146 52L160 30H196" fill="none" stroke="#881bf5" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M214 30H316" fill="none" stroke="#fe822d" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 12"/></svg>
<h1>We can't find that page.</h1><p class="lede" style="margin:16px auto 0;max-width:46ch">The address may have changed, or the page may never have existed. Nothing is wrong with your account.</p>
<ul><li><a class="btn btn-primary" href="index.html">Go to the home page</a></li><li><a class="btn btn-ghost" href="features.html">Features</a></li><li><a class="btn btn-ghost" href="pricing.html">Pricing</a></li><li><a class="btn btn-ghost" href="faq.html">FAQ</a></li><li><a class="btn btn-ghost" href="contact.html">Contact</a></li></ul></div></section>'''
    return page("404.html", "Page not found | Finpulse", "This page could not be found on the Finpulse website.", body)
