"""Builds the Wrong Bag website pages. Run: python build.py"""
from pathlib import Path

OUT = Path(__file__).parent

LOGO_SVG = '''<svg viewBox="0 0 80 60" aria-hidden="true"><path d="M18 18v-6a10 10 0 0 1 20 0v6" fill="none" stroke="#EDE6D8" stroke-width="5"/><rect x="4" y="18" width="48" height="36" rx="6" fill="#EDE6D8"/><rect x="4" y="30" width="48" height="3" fill="#0E1117"/><rect x="24" y="27" width="8" height="8" rx="1.5" fill="#0E1117"/><path d="M40 16 Q56 14 62 30" fill="none" stroke="#EDE6D8" stroke-width="2.5"/><g transform="rotate(18 66 44)"><path d="M58 32 h16 v22 h-16 z" fill="#F2A900"/><circle cx="66" cy="36" r="2" fill="#0E1117"/><text x="66" y="51" font-family="Anton" font-size="13" text-anchor="middle" fill="#0E1117">?</text></g></svg>'''

PLAY_SVG = '<svg viewBox="0 0 24 24"><path d="M6 3l15 9-15 9z" fill="#0E1117"/></svg>'

PAGES = [("index.html", "Home"), ("story.html", "Story"), ("cast.html", "Cast &amp; Crew"),
         ("trailer.html", "Trailer &amp; Gallery"), ("screenings.html", "Screenings &amp; Contact")]


def logo(sub=False):
    s = '<span class="sub">IT WAS NEVER HERS.</span>' if sub else ''
    return f'<a href="index.html" class="logo">{LOGO_SVG}<span><span class="word">WRONG <b>BAG</b></span>{s}</span></a>'


def nav(active):
    links = ''.join(
        f'<a href="{href}" class="nav-link{" active" if name == active else ""}">{name}</a>' for href, name in PAGES)
    return f'''<header class="nav"><div class="wrap">
  {logo()}
  <div class="nav-right"><nav class="nav-links">{links}</nav>
  <a href="screenings.html#where" class="btn btn-primary btn-sm">Get tickets</a>
  <a href="menu.html" class="menu-btn" aria-label="Open menu"><span></span></a></div>
</div></header>'''


FOOTER = f'''<div class="hazard"><span>IT WAS NEVER HERS</span></div>
<footer class="footer"><div class="wrap">
  <div class="footer-grid">
    <div>{logo(True)}<p>A short drama / crime film by Group 7 Innovators — Multimedia University, Nairobi.</p></div>
    <div><h4>Explore</h4><ul><li><a href="story.html">Story</a></li><li><a href="cast.html">Cast &amp; Crew</a></li><li><a href="trailer.html">Trailer &amp; Gallery</a></li><li><a href="screenings.html">Screenings</a></li></ul></div>
    <div><h4>Follow</h4><ul><li><a href="https://instagram.com/wrongbagfilm">Instagram</a></li><li><a href="https://tiktok.com/@wrongbagfilm">TikTok</a></li><li><a href="https://youtube.com/@wrongbagfilm">YouTube</a></li><li><a href="https://x.com/wrongbagfilm">X / Twitter</a></li></ul></div>
    <div><h4>Contact</h4><ul><li>groupiii.innovators@mail.com</li><li>Multimedia University of Kenya</li><li>Magadi Rd, Nairobi</li></ul></div>
  </div>
  <div class="footer-bottom"><span>© 2026 Group 7 Innovators. All rights reserved.</span><span>Press kit · Privacy</span></div>
</div></footer>'''


BODIES = {}


def page(file, title, body, active=None, chrome=True):
    head = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Wrong Bag</title><link rel="stylesheet" href="style.css">
<link rel="icon" href="data:image/svg+xml,{LOGO_SVG.replace('"', "'").replace('#', '%23')}"></head><body>
'''
    inner = (nav(active) if chrome else '') + body + (FOOTER if chrome else '')
    BODIES[file] = inner
    html = head + inner + '\n</body></html>\n'
    (OUT / file).write_text(html, encoding='utf-8')
    print('wrote', file)


def still(img, cap='', extra=''):
    c = f'<span class="cap">{cap}</span>' if cap else ''
    return f'<div class="still"{extra}><img src="img/{img}.jpg" alt="{cap or img}">{c}</div>'


CHARS = [
    ("restaurant", "amber", "Protagonist", "Wambui", "University student. Heartbroken, then accused.",
     "A university student whose night goes from heartbreak to handcuffs."),
    ("restaurant", "red", "Suspect", "Hassan", "The stranger at the restaurant. The real owner.",
     "The stranger at the restaurant — and the real owner of the bag."),
    ("the-search", "bone", "Security", "Officer Kiptoo", "University security officer who finds the bag.",
     "University security officer who searches the bag."),
    ("hassan-detained", "bone", "Security", "Officer Njeri", "Security officer leading the investigation.",
     "Security officer who follows the evidence."),
]
# object-position so the same still frames each character
POS = {"Wambui": "20% 30%", "Hassan": "85% 30%", "Officer Kiptoo": "15% 30%", "Officer Njeri": "48% 20%"}


def char_card(c, long=False, link=True):
    img, col, role, name, short, longd = c
    tag = 'a href="cast.html"' if link else 'div'
    end = 'a' if link else 'div'
    return f'''<{tag} class="card"><div class="still"><img src="img/{img}.jpg" alt="{name}" style="object-position:{POS[name]}"></div>
  <div class="card-body"><span class="tag tag-{col}">{role}</span><h3 class="h3">{name}</h3><p>{longd if long else short}</p></div></{end}>'''


# ---------------- HOME ----------------
home = f'''
<section class="hero">
  <img class="hero-img" src="img/the-search-hero.jpg" alt="" style="object-position:70% 40%">
  <div class="wrap">
    <span class="tag tag-amber">A short film · Drama / Crime</span>
    <h1 class="h1 big">Wrong<br><span class="amber">Bag</span></h1>
    <p class="lead">One night in Rongai. One bag that wasn’t hers. Now Wambui has to prove her innocence before it’s too late.</p>
    <div class="btns"><a href="trailer-playing.html" class="btn btn-primary">Watch trailer ▶</a><a href="story.html" class="btn btn-secondary">Read the story</a></div>
  </div>
</section>

<section class="section"><div class="wrap split">
  <div>
    <p class="label">The story</p>
    <h2 class="h2">Heartbroken.<br>Accused.<br><span class="amber">Innocent?</span></h2>
    <p class="body" style="margin:24px 0 32px;max-width:520px">Wambui, a university student, storms out of her hostel after a friend’s message reveals her boyfriend is cheating. At a restaurant an uncomfortable encounter with a stranger, Hassan, ends with her walking out carrying his bag. At the university gate, security officers search it — and find cocaine.</p>
    <a href="synopsis-1.html" class="btn btn-secondary">Full synopsis →</a>
  </div>
  {still("restaurant", "Scene 02 · The restaurant")}
</div></section>

<section class="section bg-slate"><div class="wrap">
  <div class="sec-head"><div><p class="label">The characters</p><h2 class="h2">Who’s who</h2></div><a href="cast.html" class="btn btn-secondary btn-sm">Full cast &amp; crew →</a></div>
  <div class="cards cards-4 cards-flat">{''.join(char_card(c) for c in CHARS)}</div>
</div></section>

<section class="trailer-banner">
  <img class="hero-img" src="img/trailer-frame-hero.jpg" alt="">
  <a href="trailer-playing.html" class="play" aria-label="Play trailer">{PLAY_SVG}</a>
  <h2 class="h2" style="font-size:72px;line-height:76px;margin-top:32px">Watch the official trailer</h2>
  <p class="body" style="margin-top:8px">0:15 · Official teaser · “One mistake. One swap.”</p>
</section>

<section class="section"><div class="wrap split">
  {still("hassan-detained", "Scene 05 · Hassan detained")}
  <div>
    <p class="label">The themes</p>
    <h2 class="h2" style="font-size:52px;line-height:56px">“The bag is <span class="amber">not mine.</span> Nothing in it is mine.”</h2>
    <p class="body" style="margin:24px 0">Mistaken identity, suspicion, betrayal and the weight of being believed. <em>Wrong Bag</em> follows a young woman in Nairobi as one small mistake turns her into a suspect.</p>
    <div class="tags"><span class="tag tag-amber">Mistaken identity</span><span class="tag tag-red">Betrayal</span><span class="tag tag-bone">Innocence</span></div>
  </div>
</div></section>

<section class="section bg-slate premiere" style="padding:80px 0"><div class="wrap">
  <div><p class="label">Premiere screening</p><h2 class="h2">Multimedia University · Dec 2026</h2>
  <p class="body" style="margin-top:8px">Free entry for students. Q&amp;A with the cast and crew after the film.</p></div>
  <a href="reserve.html" class="btn btn-primary">Reserve a seat</a>
</div></section>
'''
page("index.html", "Home", home, "Home")

# ---------------- STORY ----------------
SCENES = [
    ("rongai-streets", "amber", "", "01 · The hostel", "The message",
     "A friend sends Wambui a photo of her boyfriend with someone else. Betrayed, she leaves the hostel and heads out into Rongai."),
    ("restaurant", "amber", "", "02 · The restaurant", "The wrong bag",
     "An awkward encounter with Hassan. Two similar bags, one rushed exit — Wambui leaves with the one that isn’t hers."),
    ("back-to-campus", "amber", "", "03 · Back to campus", "The journey",
     "Unaware of what she is carrying, she travels from Rongai back to Multimedia University."),
    ("the-search", "red", "red", "04 · The university gate", "The search",
     "Officers Kiptoo and Njeri search the bag and find cocaine. Wambui is shocked: “It’s not mine.”"),
    ("hassan-detained", "bone", "fill", "05 · The investigation", "The truth",
     "The investigation confirms her innocence. Hassan, the real owner, is identified and detained."),
]
scenes = ''.join(f'''<div class="scene"><span class="dot {d}"></span>{still(i)}
  <div><span class="tag tag-{t}">{lab}</span><h3 class="h3">{h}</h3><p class="body">{p}</p></div></div>'''
                 for i, t, d, lab, h, p in SCENES)
story = f'''
<section class="hero page-hero">
  <img class="hero-img" src="img/back-to-campus-hero.jpg" alt="" style="object-position:50% 30%">
  <div class="wrap"><p class="crumb">Home / Story</p><h1 class="h1">The story</h1>
  <p class="lead">A short drama / crime film about mistaken identity, betrayal and proving your innocence.</p></div>
</section>
<section class="section"><div class="wrap split" style="align-items:start">
  <div><p class="label">Logline</p>
  <p class="logline">After unknowingly leaving a restaurant with the wrong bag, a university student is arrested when cocaine is found inside it — <span class="amber">forcing her to prove her innocence.</span></p>
  <a href="synopsis-1.html" class="btn btn-primary" style="margin-top:32px">Read the full synopsis →</a></div>
  <div><p class="label">Synopsis</p>
  <p class="body">Wambui, a university student, leaves her hostel after discovering that her boyfriend is cheating. Later, after an uncomfortable encounter with Hassan at a restaurant, she unknowingly ends up carrying his bag.</p>
  <p class="body" style="margin-top:16px">When she arrives at the university, security officers search the bag and discover cocaine inside. Wambui is shocked and insists that the bag and its contents are not hers. After an investigation, her innocence is confirmed, and Hassan is identified and detained.</p>
  <div class="facts"><div class="fact"><p class="label">Genre</p><div class="h3">Drama / Crime</div></div><div class="fact"><p class="label">Format</p><div class="h3">Short film</div></div><div class="fact"><p class="label">Setting</p><div class="h3">Rongai · MMU</div></div></div></div>
</div></section>
<section class="section bg-slate"><div class="wrap">
  <p class="label">How it unfolds</p><h2 class="h2" style="margin-bottom:48px">The night, scene by scene</h2>
  <div class="timeline">{scenes}</div>
</div></section>
'''
page("story.html", "Story", story, "Story")

# ---------------- SYNOPSIS 1-4 ----------------
SYN = [
    ("Act 1 · The betrayal", [("rongai-streets", "Leaving the hostel", "Betrayed by a friend’s message about her boyfriend, Wambui leaves the hostel and heads into Rongai."),
                             ("restaurant", "The restaurant", "An uncomfortable encounter with Hassan. His bag sits on the floor, right beside hers.")]),
    ("Act 2 · The swap", [("one-mistake", "The wrong bag", "In a rush to leave, Wambui picks up the bag beside her chair. It looks just like hers. It isn’t."),
                          ("back-to-campus", "Back to campus", "She rides from Rongai back to Multimedia University, unaware of what she is carrying.")]),
    ("Act 2 · The search", [("the-search", "The gate", "Officers Kiptoo and Njeri stop her at the gate and open the bag. Inside: cocaine."),
                            ("who-can-you-trust", "“It’s not mine”", "Wambui insists the bag isn’t hers. No one believes her. Who can you trust?")]),
    ("Act 3 · The truth", [("security-office", "The investigation", "Security investigates what happened at the restaurant. Wambui’s innocence is confirmed."),
                           ("hassan-detained", "Hassan detained", "The real owner of the bag, Hassan, is identified and detained. It was never hers.")]),
]
for n, (act, steps) in enumerate(SYN, 1):
    a, b = 2 * n - 1, 2 * n
    def step(k, s):
        img, h, p = s
        return f'''<div class="syn-step"><div class="still"><span class="num">{k}</span><img src="img/{img}.jpg" alt="{h}"></div><h3 class="h3">{h}</h3><p>{p}</p></div>'''
    tr = ''
    for k in range(1, 9):
        cls = 'on' if k in (a, b) else ('done' if k < a else '')
        target = f'synopsis-{(k + 1) // 2}.html'
        tr += f'<a href="{target}" class="s {cls}">{k}</a>'
        if k < 8:
            tr += f'<span class="ln{" done" if k < b else ""}"></span>'
    back = f'<a href="synopsis-{n - 1}.html" class="textlink grey">← Back</a>' if n > 1 else '<a href="story.html" class="textlink grey">← Story</a>'
    fwd = f'<a href="synopsis-{n + 1}.html" class="textlink">Continues →</a>' if n < 4 else '<a href="story.html" class="textlink">The end · It was never hers</a>'
    body = f'''<section class="syn"><div class="wrap">
  <div class="syn-top">{logo()}<div class="right"><span class="label" style="margin:0;color:var(--grey)">Full synopsis · {n} / 4</span><a href="story.html" class="close" aria-label="Close">✕</a></div></div>
  <p class="label" style="margin-top:40px">{act}</p><h2 class="h2" style="font-size:72px;line-height:76px">The story, step by step</h2>
  <div class="syn-steps">{step(a, steps[0])}<div class="arrow">→</div>{step(b, steps[1])}</div>
  <div class="tracker">{tr}<div class="nav-ctl">{back}{fwd}</div></div>
</div></section>'''
    page(f"synopsis-{n}.html", f"Synopsis {n}/4", body, chrome=False)

# ---------------- CAST ----------------
offs = [("F", "The friend", "Sends Wambui the message that starts it all."),
        ("B", "The boyfriend", "Seen only in a photograph. The first betrayal.")]
off_cards = ''.join(f'''<div class="card"><div class="offscreen"><span class="letter">{l}</span><span class="label" style="color:var(--grey);margin:0">Off-screen character</span></div>
  <div class="card-body"><span class="tag tag-bone">Supporting</span><h3 class="h3">{n}</h3><p>{d}</p></div></div>''' for l, n, d in offs)
CREW = [("Director", "Elsa Jemutai"), ("Producer", "Owen Murimi"), ("Screenwriter", "Wiggins Righa"),
        ("Cinematographer", "Enock Felix"), ("Editor", "Michael Ouma"), ("Sound designer", "Gabriel Kutsushi"),
        ("Production designer", "Caren Njeri"), ("Assistant director", "Michael Okeyo"),
        ("Lighting / Gaffer", "Brian Opini"), ("Costume &amp; make-up", "Willis Olulo"),
        ("Production manager", "Brian Kibet Chebii")]
crew = ''.join(f'<li><span class="role">{r}</span><span class="name">{n}</span></li>' for r, n in CREW)
cast = f'''
<section class="hero page-hero">
  <img class="hero-img" src="img/security-office-hero.jpg" alt="" style="object-position:50% 40%">
  <div class="wrap"><p class="crumb">Home / Cast &amp; Crew</p><h1 class="h1">Cast &amp; crew</h1>
  <p class="lead">The faces behind the night it happened.</p></div>
</section>
<section class="section"><div class="wrap">
  <p class="label">The cast</p><h2 class="h2" style="margin-bottom:32px">Characters</h2>
  <div class="cards cards-3">{''.join(char_card(c, True, False) for c in CHARS)}{off_cards}</div>
</div></section>
<section class="section bg-slate"><div class="wrap split" style="align-items:start">
  <div><p class="label">The crew</p><h2 class="h2">Group 7 Innovators</h2>
  <p class="body" style="margin-top:20px;max-width:520px">A student production team from Multimedia University of Kenya, FCU 105 — Web Design for Multimedia. 11 members, one night in Rongai.</p></div>
  <ul class="crew-list">{crew}</ul>
</div></section>
'''
page("cast.html", "Cast & Crew", cast, "Cast &amp; Crew")

# ---------------- TRAILER ----------------
MOM = [("rongai-streets", "0:02", "“One swap.” — Rongai streets"), ("one-mistake", "0:04", "“One mistake.”"),
       ("trailer-frame", "0:07", "“The truth is locked in.”"), ("who-can-you-trust", "0:10", "“Who can you trust?”")]
GAL = [("restaurant", "The restaurant"), ("back-to-campus", "Back to campus"), ("the-search", "The search"),
       ("security-office", "Security office"), ("hassan-detained", "Hassan detained"), ("who-can-you-trust", "Who can you trust?")]


def trailer(playing):
    moments = ''.join(f'<a href="trailer-playing.html" class="moment">{still(i, t)}<p>{p}</p></a>' for i, t, p in MOM)
    gallery = ''.join(f'<a href="lightbox.html">{still(i, c)}</a>' for i, c in GAL)
    return f'''
<section class="section" style="padding-top:64px"><div class="wrap">
  <p class="crumb">Home / Trailer &amp; Gallery</p><h1 class="h1" style="font-size:120px;line-height:112px;margin:8px 0 40px">Trailer &amp; gallery</h1>
  <div class="player{' playing' if playing else ''}"><img src="img/trailer-frame.jpg" alt="Trailer frame">
    <a href="trailer-playing.html" class="play" aria-label="Play">{PLAY_SVG}</a>
    <div class="bar"><span>{'0:06' if playing else '0:00'} / 0:15</span><span class="track"><i></i></span><span>HD</span></div></div>
  <div class="trailer-meta"><div><h2 class="h3" style="font-size:40px;line-height:44px">Official trailer</h2>
    <p class="body">Wrong Bag · Teaser trailer (0:15) · Directed by Elsa Jemutai · Group 7 Innovators · 2026</p></div>
    <div class="btns"><a href="states.html#toast" class="btn btn-secondary">Share</a><a href="https://youtube.com/@wrongbagfilm" class="btn btn-primary">Watch on YouTube</a></div></div>
  <p class="label" style="margin:56px 0 20px">Trailer moments</p>
  <div class="moments">{moments}</div>
</div></section>
<section class="section bg-slate"><div class="wrap">
  <div class="sec-head"><div><p class="label">Stills</p><h2 class="h2">Gallery</h2></div>
  <div class="filters"><span class="tag tag-amber">All</span><span class="tag tag-bone">Scenes</span><span class="tag tag-bone">Behind the scenes</span></div></div>
  <div class="gallery">{gallery}</div>
</div></section>
'''


page("trailer.html", "Trailer & Gallery", trailer(False), "Trailer &amp; Gallery")
page("trailer-playing.html", "Trailer playing", trailer(True), "Trailer &amp; Gallery")

# ---------------- SCREENINGS ----------------
SCR = [("12", "Dec 2026", "Campus premiere", "Multimedia University of Kenya · Main Auditorium · 6:00 PM", True),
       ("19", "Dec 2026", "Community screening", "Rongai Social Hall · 5:30 PM · Free entry", True),
       ("15", "Jan 2027", "Student film showcase", "Nairobi · Venue to be announced", False)]
rows = ''.join(f'''<div class="screening"><div class="date"><div class="d">{d}</div><div class="m">{m.upper()}</div></div>
  <div><h3 class="h3">{t}</h3><p>{v}</p></div>
  <a href="{'reserve.html' if r else 'states.html#toast'}" class="btn {'btn-primary' if r else 'btn-secondary'}">{'Reserve a seat' if r else 'Get notified'}</a></div>''' for d, m, t, v, r in SCR)

FORM = '''<form class="form" action="message-sent.html">
  <div class="row"><div class="field"><label>Name</label><input class="input" placeholder="Your name"></div>
  <div class="field"><label>Email</label><input class="input" placeholder="you@example.com"></div></div>
  <div class="field"><label>Subject</label><input class="input" placeholder="Press enquiry"></div>
  <div class="field"><label>Message</label><textarea class="input" placeholder="Write your message..."></textarea></div>
  <button class="btn btn-primary" type="submit">Send message →</button></form>'''
SENT = '''<div class="form success" style="min-height:560px;justify-content:center">
  <div class="check">✓</div><h3 class="h2" style="font-size:44px;line-height:48px">Message sent</h3>
  <p class="body">Thanks for reaching out. The team will reply within 48 hours.</p>
  <a href="index.html" class="btn btn-secondary">Back to home</a></div>'''


def screenings(sent):
    return f'''
<section class="hero page-hero">
  <img class="hero-img" src="img/back-to-campus-hero.jpg" alt="" style="object-position:50% 25%">
  <div class="wrap"><p class="crumb">Home / Screenings &amp; Contact</p><h1 class="h1">See it first</h1>
  <p class="lead">Catch Wrong Bag on the big screen, or get in touch with the team.</p></div>
</section>
<section class="section" id="where"><div class="wrap">
  <p class="label">Upcoming screenings</p><h2 class="h2" style="margin-bottom:16px">Where to watch</h2>{rows}
</div></section>
<section class="section bg-slate" id="contact"><div class="wrap contact-grid">
  <div><p class="label">Contact</p><h2 class="h2">Talk to the team</h2>
  <p class="body" style="margin-top:20px">Press, festival programmers, or just want to tell us what you thought? Send us a message.</p>
  <div class="info"><div><p class="label">Email</p><div class="v">groupiii.innovators@mail.com</div></div>
  <div><p class="label">Location</p><div class="v">Multimedia University of Kenya, Nairobi</div></div>
  <div><p class="label">Social</p><div class="v">@wrongbagfilm</div></div></div></div>
  {SENT if sent else FORM}
</div></section>
'''


page("screenings.html", "Screenings & Contact", screenings(False), "Screenings &amp; Contact")
page("message-sent.html", "Message sent", screenings(True), "Screenings &amp; Contact")

# ---------------- OVERLAYS ----------------
RESERVE = f'''<div class="modal"><a href="screenings.html" class="close">✕</a>
  <p class="label">Reserve a seat</p><h2 class="h2">Campus premiere</h2>
  <p class="body" style="margin-bottom:28px">Fri 12 Dec 2026 · 6:00 PM · Main Auditorium, MMU</p>
  <div class="field"><label>Full name</label><input class="input" placeholder="Your name"></div>
  <div class="field"><label>Email</label><input class="input" placeholder="you@example.com"></div>
  <div class="field"><label>Number of seats</label><div class="seats"><span class="on">1</span><span>2</span><span>3</span><span>4</span></div></div>
  <div class="field checkbox"><i>✓</i> I’m a student (free entry — bring your student ID)</div>
  <a href="reserved.html" class="btn btn-primary" style="width:100%;justify-content:center">Confirm reservation</a></div>'''
RESERVED = '''<div class="modal success"><a href="index.html" class="close">✕</a>
  <div class="check">✓</div><p class="label" style="margin:8px 0 0">Seat reserved</p><h2 class="h2">You’re on the list</h2>
  <p class="body">See you at the Main Auditorium, Multimedia University — Fri 12 Dec 2026, 6:00 PM. Bring your student ID. A confirmation has been sent to your email.</p>
  <div class="btns" style="margin-top:8px"><a href="index.html" class="btn btn-primary">Back to home</a><a href="screenings.html" class="btn btn-secondary">Add to calendar</a></div></div>'''
LIGHTBOX = f'''<div class="lightbox"><a href="trailer.html" class="close" style="position:absolute;right:-64px;top:0">✕</a>
  {still("the-search", "")}
  <div class="lb-bar"><a href="lightbox.html" class="lb-arrow">‹</a><div style="text-align:center"><div class="h3">The search</div><p class="body" style="font-size:14px">Still 3 of 6 · Scene 04 · The university gate</p></div><a href="lightbox.html" class="lb-arrow">›</a></div></div>'''
MENU = f'''<div class="mobile-menu"><div class="top">{logo()}<a href="index.html" class="close">✕</a></div>
  <nav><a href="index.html" class="active">Home</a><a href="story.html">Story</a><a href="cast.html">Cast &amp; Crew</a><a href="trailer.html">Trailer &amp; Gallery</a><a href="screenings.html">Screenings &amp; Contact</a></nav>
  <a href="screenings.html#where" class="btn btn-primary">Get tickets</a></div>'''

overlay_wrap = lambda inner: f'<div class="dim" style="min-height:100vh;align-items:center">{inner}</div>'
page("reserve.html", "Reserve a seat", overlay_wrap(RESERVE), chrome=False)
page("reserved.html", "Seat reserved", overlay_wrap(RESERVED), chrome=False)
page("lightbox.html", "Gallery", f'<div class="dim" style="min-height:100vh;align-items:center;background:rgba(5,6,9,.96)">{LIGHTBOX}</div>', chrome=False)
page("menu.html", "Menu", MENU.replace('class="mobile-menu"', 'class="mobile-menu" style="width:100%;min-height:100vh;height:auto;border:0"'), chrome=False)

# ---------------- STATES / COMPONENTS (one page to import as reference frames) ----------------
states = f'''<div class="wrap" style="padding-top:60px;padding-bottom:60px">
<p class="label">Wrong Bag · Figma import sheet</p><h1 class="h2">Components &amp; states</h1>
<p class="body">Import this page to get every hover state, overlay and pop-up as separate layers. Turn each into a Figma component / variant.</p>

<div class="state"><p class="state-title">Buttons · Default / Hover</p><div class="row-demo">
<a class="btn btn-primary">Watch trailer ▶</a><a class="btn btn-primary is-hover">Watch trailer ▶</a>
<a class="btn btn-secondary">Read the story</a><a class="btn btn-secondary is-hover">Read the story</a>
<a class="btn btn-primary btn-sm">Get tickets</a><a class="btn btn-primary btn-sm is-hover">Get tickets</a></div></div>

<div class="state"><p class="state-title">Nav link · Default / Hover / Active</p><div class="row-demo" style="gap:48px">
<span class="nav-link">Story</span><span class="nav-link" style="color:var(--amber)">Story</span><span class="nav-link active">Story</span></div></div>

<div class="state"><p class="state-title">Tags · Amber / Red / Bone</p><div class="tags"><span class="tag tag-amber">Protagonist</span><span class="tag tag-red">Suspect</span><span class="tag tag-bone">Security</span></div></div>

<div class="state"><p class="state-title">Filter chips · All / Scenes / Behind the scenes selected</p><div style="display:flex;flex-direction:column;gap:14px">
<div class="filters"><span class="tag tag-amber">All</span><span class="tag tag-bone">Scenes</span><span class="tag tag-bone">Behind the scenes</span></div>
<div class="filters"><span class="tag tag-bone">All</span><span class="tag tag-amber">Scenes</span><span class="tag tag-bone">Behind the scenes</span></div>
<div class="filters"><span class="tag tag-bone">All</span><span class="tag tag-bone">Scenes</span><span class="tag tag-amber">Behind the scenes</span></div></div></div>

<div class="state"><p class="state-title">Character card · Default / Hover</p><div class="cards cards-4" style="max-width:700px;grid-template-columns:1fr 1fr">{char_card(CHARS[0], link=False)}{char_card(CHARS[0], link=False).replace('class="card"', 'class="card is-hover"', 1)}</div></div>

<div class="state"><p class="state-title">Input · Empty / Focused</p><div class="row-demo"><input class="input" style="width:320px" placeholder="Your name"><input class="input is-focus" style="width:320px" value="Wambui K."></div></div>

<div class="state" id="toast"><p class="state-title">Toasts</p><div class="row-demo"><div class="toast"><b>✓</b>Link copied to clipboard</div><div class="toast"><b>✓</b>We’ll notify you when tickets open</div></div></div>

<div class="state"><p class="state-title">Overlay · Reserve a seat</p>{overlay_wrap(RESERVE)}</div>
<div class="state"><p class="state-title">Overlay · Seat reserved</p>{overlay_wrap(RESERVED)}</div>
<div class="state"><p class="state-title">Overlay · Gallery lightbox</p><div class="dim" style="background:#05060a">{LIGHTBOX}</div></div>
<div class="state"><p class="state-title">Mobile menu (390 × 844)</p>{MENU}</div>
</div>'''
page("states.html", "Components & states", states, chrome=False)


# ---------------- COMBINED IMPORT SHEETS (one import -> many frames) ----------------
def combo(file, title, files, width):
    frames = ''.join(f'<div class="frame" data-frame="{f}" style="width:{width}px">{BODIES[f]}</div>' for f in files)
    css = ('<style>.combo{display:flex;flex-direction:column;gap:240px;padding:0;background:#05060a}'
           '.combo .frame{position:relative;overflow:hidden;background:var(--ink)}'
           '.combo .nav{position:relative}</style>')
    page(file, title, css + f'<div class="combo">{frames}</div>', chrome=False)


combo("desktop-extras.html", "Desktop extras", ["screenings.html", "message-sent.html", "trailer-playing.html",
      "synopsis-1.html", "synopsis-2.html", "synopsis-3.html", "synopsis-4.html",
      "reserve.html", "reserved.html", "lightbox.html", "states.html"], 1440)
combo("mobile-all.html", "Mobile", ["index.html", "story.html", "cast.html", "trailer.html", "screenings.html",
      "synopsis-1.html", "reserve.html", "menu.html"], 390)
