"""Builds the CodeAxee games & apps site: index.html and one page per current app.

Edit APPS below, then run:  python tools/build.py
Images live in img/<slug>/ (icon.webp, feature.webp, s1.webp ...).
Older projects are in MORE. tools/make_banners.py draws their feature banners.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://codeaxee.github.io/games/"
PLAY = "https://play.google.com/store/apps/details?id="

# status: live | review | beta | soon
APPS = [
    dict(
        slug="block-bloom", kind="game", name="Block Bloom", full="Block Bloom: Block Puzzle Game",
        tagline="Every line you clear bursts into flowers.",
        short="A relaxing block puzzle with 1,000 levels, a 3D cube puzzle and five puzzle games in one. Fully offline.",
        lead="Drag and drop colourful blocks, fill rows and columns, and grow a living garden. Easy to learn, hard to master, and it plays fully offline with no Wi‑Fi needed.",
        status="live", package="com.codeaxee.blockbloom", genre="Puzzle", price="Free · contains ads",
        privacy="https://codeaxee.github.io/game-privacy/block-bloom.html",
        accent="#3f9b4f", accent2="#ff6fae", bg="#0d1610",
        shots=8, landscape=False,
        tags=["Block puzzle", "1,000 levels", "3D cube", "Offline"],
        features=[
            ("🌸", "Classic 8×8 with a garden", "Place blocks, clear lines and chain combos. Every clear grows a real flower in your garden."),
            ("🗺️", "1,000-level journey", "Spring, summer, autumn, winter and night gardens with crates, ice, vines and gems."),
            ("🧊", "3D Bloom Cube", "Twist a 3D cube back into bloom, from 2×2 up to 10×10, with a daily cube challenge."),
            ("🎮", "5 puzzle games in one", "Block Puzzle, Bloom Cube, Petal Drop, Bloom Merge and Nonogram logic puzzles."),
            ("🏆", "Daily puzzles", "Daily Bloom for everyone, a streak calendar and 30 Garden Trials of pure logic."),
            ("✨", "Made for everyone", "Colour-blind friendly symbols, day and night themes, and no timer unless you want one."),
        ],
    ),
    dict(
        slug="sky-stacker", kind="game", name="Sky Stacker", full="Sky Stacker: Offline Games",
        tagline="17 offline games in one app.",
        short="3D cricket, bowling, bike and car racing, Ludo, Chess, card games and the tower stacker it started with.",
        lead="Play solo, against the computer, as a 2-player game on one phone, or with friends nearby over Bluetooth and local Wi‑Fi. No internet, no account.",
        status="live", package="com.towerbloxx.game", genre="Casual · Party", price="Free · contains ads",
        privacy="https://codeaxee.github.io/game-privacy/sky-stacker.html",
        accent="#7a4dff", accent2="#ff5c8a", bg="#100c1f",
        shots=8, landscape=False,
        tags=["17 games", "2 player", "3D sports", "Offline"],
        features=[
            ("🏏", "3D cricket", "Coin toss, bat or bowl, swipe for fours and sixes, Super Over and Endless modes."),
            ("🏍️", "Bike & car racing", "Weave through traffic, drift, boost, hit ramps and unlock bikes and cars."),
            ("🎳", "Bowling & badminton", "Aim, spin and strike with full 10-frame scoring, or smash a rally."),
            ("♟️", "Board games", "Ludo, Chess, Checkers, Four in a Row, Snakes & Ladders, Dots & Boxes, Tic-Tac-Toe."),
            ("🃏", "Card games", "Colour Clash, classic Solitaire with daily deals, and Hearts."),
            ("👫", "Play together offline", "Pass & Play for 2–4 on one phone, or Nearby Play with a 4-letter code."),
        ],
    ),
    dict(
        slug="hollowtongue", kind="game", name="Hollowtongue", full="Hollowtongue",
        tagline="It speaks. It rings. It lies.",
        short="A 3D first-person stealth descent. Eyeless monks hunt you by sound, and the voice of the bell may not be on your side.",
        lead="Descend an upside-down sunken bell tower. The Vergers feel your footsteps through the floor, and every few minutes the great bell tolls and reveals you. An on-device AI writes each ring's inscriptions, warnings and your ending.",
        status="beta", package="com.codeaxee.hollowtongue", genre="Horror · Stealth", price="Free",
        privacy=None,
        accent="#c8894a", accent2="#e9c08a", bg="#0e0b09",
        shots=7, landscape=True,
        tags=["3D", "Stealth", "On-device AI", "Offline"],
        features=[
            ("👂", "Hunted by sound", "Stone is quiet, wood louder, metal loudest. Dead stone is silent. Every step matters."),
            ("🔔", "The bell tolls", "Hide on dead stone, inside bronze or under a muffle when the great bell rings."),
            ("🧩", "Puzzles in every ring", "Strike tuning bells in the carved order or carry iron weights to the scale."),
            ("🗣️", "A voice that lies", "The Hollowtongue helps or misleads you depending on how far you trust it."),
            ("🤖", "Written by on-device AI", "Names, litanies and your epilogue are written on your phone, fully offline."),
            ("🏛️", "Three endings", "At the crown, silence the bell, free it, or take its place."),
        ],
    ),
    dict(
        slug="antapexai", kind="app", name="AntapexAI", full="AntapexAI",
        tagline="Private AI on your phone and laptop: chat, images, documents and videos.",
        short="A real language model running on your device. No servers, no accounts, and it works offline after a one-time setup.",
        lead="Chat, create images, make PDF, Word and Excel files and talk by voice, all processed locally. Add the free Windows app and your laptop can even make narrated videos. There is no cloud to trust, because there is no cloud.",
        status="live", package="com.antapexai.app", genre="Productivity · AI", price="Free · no ads",
        privacy="https://codeaxee.github.io/antapex/",
        site="https://codeaxee.github.io/antapexai/",
        accent="#7b6cff", accent2="#b9a8ff", bg="#0d0b1a",
        shots=6, landscape=False,
        tags=["On-device AI", "Private", "No account", "Offline"],
        features=[
            ("🔒", "Truly private", "Every conversation is processed on your phone. Nothing is uploaded, logged or sold."),
            ("✈️", "Fully offline", "After one model download, no connection is needed. Great for flights and travel."),
            ("🧠", "Choose your model", "Pick from Qwen, Llama, Gemma and Phi models to match your phone."),
            ("📄", "Ask your documents", "Attach a PDF, Word or text file and ask questions about it."),
            ("🎙️", "Voice in and out", "Speak your question and have the answer read aloud."),
            ("🛡️", "Lock & profiles", "PIN or fingerprint lock, personas, multiple profiles and backups."),
            ("🖼️", "Images on your phone", "Describe a picture and create it on the device, no internet needed."),
            ("📑", "Make documents", "Ask for a PDF, Word, Excel or PowerPoint file and it saves a real file you can share."),
            ("🎬", "Studio with your laptop", "AntapexAI Desktop writes scripts and makes narrated videos on a schedule; your phone is the remote."),
        ],
    ),
    dict(
        slug="hasna", kind="app", name="HASNA", arabic="حَسْنَاء", full="حَسْنَاء: Prayer, Qur'an & Dua",
        tagline="A calm Islamic companion for every day.",
        short="Prayer times and adhan, the Qur'an with translation, ḥadīth, duas, tasbīḥ and Qibla. Free, no ads, no account.",
        lead="Everything stays on your phone: prayer times are worked out offline, and there are no ads, no in-app purchases and no tracking.",
        status="beta", package="com.codeaxee.hasna", genre="Lifestyle · Islamic", price="Free · no ads",
        privacy="https://codeaxee.github.io/hasna/privacy-policy.html",
        accent="#1f8a6e", accent2="#d9b45a", bg="#081512",
        shots=8, landscape=False,
        tags=["Prayer times", "Qur'an", "No ads", "Private"],
        features=[
            ("🕌", "Prayer times & adhan", "Offline times for your city, regional methods, Ḥanafī Asr and per-prayer alerts."),
            ("📖", "The Qur'an", "Uthmani text with English, Urdu, Hindi and Chinese translations and verse-by-verse audio."),
            ("📚", "Ḥadīth", "Ṣaḥīḥ al-Bukhārī, Ṣaḥīḥ Muslim and An-Nawawī's Forty, with search and favourites."),
            ("🤲", "Duas & adhkār", "160+ duas in 30 categories and morning and evening adhkār with counters."),
            ("📿", "Tasbīḥ", "100 dhikr sets, each with its source and a short animated story, or a simple counter."),
            ("🧭", "Qibla & more", "Qibla compass, Hijri calendar, zakāh calculator, Guide articles and a kids' corner."),
        ],
    ),
]

MORE = [
    dict(
        slug="ricochet", kind="more", name="Ricochet", full="Ricochet", platform="Web",
        tagline="One shot. Every angle.",
        short="An original one-shot bounce puzzle. Aim a single shot and let it ricochet off the walls to smash every target in the room.",
        lead="Bite-sized trick shots you can play in ten seconds, with learnable bounce physics, combos and a PERFECT! one-shot clear. Plays right in your browser.",
        status="web", url="https://codeaxee.github.io/ricochet/", genre="Puzzle · Arcade", price="Free",
        privacy=None, accent="#2fd38a", accent2="#5ab8ff", bg="#0b1226",
        shots=4, landscape=False,
        tags=["Browser", "Trick shots", "16 levels"],
        features=[
            ("🎯", "One shot, big cascade", "Charge, aim with a live bounce preview and fire one ball to clear the room."),
            ("🗺️", "16 hand-tuned levels", "Two worlds with a gentle difficulty curve."),
            ("💣", "Moving targets & bombs", "Armoured multi-hit targets, moving targets and chain-reaction bombs."),
            ("✨", "See what you'll hit", "Targets your shot will reach light up while you aim."),
            ("⭐", "Combos & stars", "Combo scoring, and 3 stars for the fewest shots."),
            ("🎁", "Daily fun", "A daily challenge, daily reward, ball shop and trophies."),
        ],
    ),
    dict(
        slug="survivor-arena", kind="more", name="Survivor Arena", full="Survivor Arena", platform="Android",
        tagline="Outlast the swarm.",
        short="A fast, one-thumb sci-fi survivor roguelike. Steer, auto-fire and evolve your ship against endless waves.",
        lead="Pilot a lone starfighter, scoop up glowing XP and level up into a storm of lasers, rockets, orbiting blades and energy auras. How long can you last?",
        status="dev", package="com.survivorarena.game", genre="Action · Roguelike", price="Free",
        privacy="https://codeaxee.github.io/game-privacy/survivor-arena.html",
        accent="#ff6b6b", accent2="#6be4ff", bg="#0a0a16",
        shots=3, landscape=False,
        tags=["Roguelike", "One thumb", "Sci-fi"],
        features=[
            ("👍", "One-thumb controls", "Just steer. Weapons fire automatically, so you dodge, position and choose upgrades."),
            ("🚀", "Evolve your ship", "Pick fresh upgrades every level and turn a peashooter into a screen-clearing arsenal."),
            ("⚔️", "An arsenal of weapons", "Knives, energy bolts, orbiting blades, auras, an arcing slash, rockets and a laser."),
            ("👾", "Endless escalation", "Crawlers, runners, brutes, swarmers, sentinels and screen-filling bosses."),
            ("🧑‍🚀", "Unlock pilots", "Earn coins every run and unlock pilots with their own stats and weapons."),
            ("⚡", "Built for mobile", "Lightweight portrait play, neon-on-space visuals and instant restarts."),
        ],
    ),
    dict(
        slug="neon-heist", kind="more", name="Neon Heist", full="Neon Heist", platform="Android",
        tagline="Hold. Dodge the lasers. Crack the vault.",
        short="A one-thumb synthwave stealth-timing arcade. Hold to climb, release to brace, and thread the rotating lasers.",
        lead="You are Cipher, a master thief climbing neon security shafts. Grab the glowing data cores and reach the vault. Each heist gets faster and deadlier.",
        status="dev", package="com.neonheist.game", genre="Arcade", price="Free",
        privacy="https://codeaxee.github.io/game-privacy/neon-heist.html",
        accent="#ff2e97", accent2="#19e0ff", bg="#0d0818",
        shots=2, landscape=False,
        tags=["One tap", "Synthwave", "Reflex"],
        features=[
            ("👆", "One-tap control", "The whole game is hold and release: pure timing and nerve."),
            ("🚨", "Escalating heists", "Lasers sweep faster and the alarm floor rises quicker every job."),
            ("💾", "Grab the loot", "Snag data cores for score and cash, and bank it between jobs."),
            ("🧰", "Gadgets", "Shield, magnet, steady hands and backup, plus a daily reward."),
            ("🌆", "Sleek & juicy", "Glowing vector visuals, screen shake, particles and a synthwave pulse."),
            ("🔁", "One more job", "Quick runs that are easy to learn and hard to master."),
        ],
    ),
    dict(
        slug="block-bloom-web", kind="more", name="Block Bloom Web", full="Block Bloom Web", platform="Web",
        tagline="Block Bloom, in your browser.",
        short="The web edition of Block Bloom: the relaxing 8×8 block puzzle, playable instantly in any browser with no download.",
        lead="No install and no account. Just open a link and start clearing lines.",
        status="dev", genre="Puzzle", price="Free",
        privacy=None, accent="#7b5cff", accent2="#5ad1ff", bg="#120f22",
        shots=2, landscape=False,
        tags=["Browser", "Block puzzle", "No install"],
        features=[
            ("🌐", "Instant browser play", "Jump straight in. No install and no account."),
            ("🧩", "8×8 drag & clear", "The Block Bloom puzzle, tuned for the web."),
            ("🎨", "Seasons & themes", "The same colourful scenery and themes."),
            ("😌", "No pressure", "Relaxed, timer-free puzzling anywhere."),
        ],
    ),
]

STATUS = {
    "live": ("Live on Google Play", "live"),
    "review": ("Coming soon to Google Play", "soon"),
    "beta": ("In closed testing", "beta"),
    "soon": ("Coming soon", "soon"),
    "web": ("Play in your browser", "live"),
    "dev": ("In development", "dev"),
}

e = html.escape
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%23ffb547'/%3E%3Ctext x='16' y='22.5' font-size='19' font-family='Arial' font-weight='900' text-anchor='middle' fill='%23140d02'%3EC%3C/text%3E%3C/svg%3E"


def head(title, desc, canonical, image, prefix, extra=""):
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canonical}">
<meta property="og:image" content="{image}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0b10">
<link rel="icon" href="{FAVICON}">
<link rel="preload" href="{prefix}fonts/Geist-Regular.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="{prefix}site.css">{extra}
</head><body>"""


def nav(prefix, back=False):
    right = (f'<a class="navlink" href="{prefix}">← All games &amp; apps</a>' if back else
             '<a class="navlink" href="#games">Games</a><a class="navlink" href="#apps">Apps</a>'
             '<a class="navlink hide-sm" href="#more">More</a>')
    return f"""<nav class="top"><div class="wrap navin">
<a class="brand" href="{prefix}"><span class="mark">C</span>CodeAxee</a>
<div class="navr">{right}</div></div></nav>"""


def footer(prefix):
    links = "".join(f'<a href="{a["privacy"]}">{e(a["name"])} privacy</a>' for a in APPS if a.get("privacy"))
    return f"""<footer><div class="wrap foot">
<div><a class="brand" href="{prefix}"><span class="mark">C</span>CodeAxee</a>
<p class="muted small">Indie games and private apps for Android, made natively with Kotlin and Jetpack Compose.</p></div>
<div class="footlinks"><span class="fh">Privacy</span>{links}</div>
<div class="footlinks"><span class="fh">Elsewhere</span>
<a href="https://codeaxee.itch.io/">itch.io</a><a href="https://github.com/codeAxee">GitHub</a>
<a href="https://codeaxee.github.io/antapexai/">AntapexAI site</a></div>
</div><div class="wrap copy muted small">© 2026 CodeAxee · Google Play is a trademark of Google LLC.</div></footer>
</body></html>"""


def play_btn(a, big=False):
    cls = "btn play big" if big else "btn play"
    if a["status"] == "live":
        return (f'<a class="{cls}" href="{PLAY}{a["package"]}" target="_blank" rel="noopener">'
                f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 2.8v18.4c0 .5.5.8 1 .6l15.6-9.2c.4-.3.4-.9 0-1.2L5 2.2c-.5-.2-1 .1-1 .6z"/></svg>'
                f'<span><small>Get it on</small>Google Play</span></a>')
    if a["status"] == "web":
        return (f'<a class="{cls} web" href="{a["url"]}" target="_blank" rel="noopener">'
                f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 2.8v18.4c0 .5.5.8 1 .6l15.6-9.2c.4-.3.4-.9 0-1.2L5 2.2c-.5-.2-1 .1-1 .6z"/></svg>'
                f'<span><small>Free · no download</small>Play in browser</span></a>')
    label = {"review": "Coming soon to Google Play", "soon": "Coming soon", "dev": "In development"}.get(a["status"], "Closed testing · coming soon")
    return f'<span class="{cls} disabled"><span><small>{a.get("platform", "Android")}</small>{label}</span></span>'


def pill(a):
    t, c = STATUS[a["status"]]
    return f'<span class="pill {c}"><i></i>{t}</span>'


def card(a):
    style = f'--a:{a["accent"]};--a2:{a["accent2"]}'
    tags = "".join(f"<span>{e(t)}</span>" for t in a["tags"][:3])
    ar = f' <span class="ar" lang="ar">{a["arabic"]}</span>' if a.get("arabic") else ""
    return f"""<article class="card" style="{style}">
<a class="cardimg" href="{a['slug']}/" aria-label="{e(a['name'])} details"><img src="img/{a['slug']}/feature.webp" alt="{e(a['full'])} feature graphic" width="1024" height="500" loading="lazy">{pill(a)}</a>
<div class="cardbody">
<div class="cardhead"><img class="ic" src="img/{a['slug']}/icon.webp" alt="" width="56" height="56" loading="lazy">
<div><h3><a href="{a['slug']}/">{e(a['name'])}</a>{ar}</h3><div class="tg">{e(a['tagline'])}</div></div></div>
<p>{e(a['short'])}</p>
<div class="tags">{tags}</div>
<div class="cardcta">{play_btn(a)}<a class="btn ghost" href="{a['slug']}/">Details →</a></div>
</div></article>"""


def index():
    games = "".join(card(a) for a in APPS if a["kind"] == "game")
    apps = "".join(card(a) for a in APPS if a["kind"] == "app")
    older = "".join(card(a) for a in MORE)
    live = sum(a["status"] == "live" for a in APPS)
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "CodeAxee", "url": SITE,
          "sameAs": ["https://github.com/codeAxee", "https://codeaxee.itch.io/"]}
    out = head("CodeAxee — Games & Apps for Android",
               "Indie Android games and private apps by CodeAxee: Block Bloom, Sky Stacker, Hollowtongue, AntapexAI, HASNA and Ricochet. Built natively, made to work offline.",
               SITE, SITE + "img/block-bloom/feature.webp", "",
               f'\n<script type="application/ld+json">{json.dumps(ld)}</script>')
    out += nav("")
    out += f"""
<header class="hero"><div class="wrap">
<span class="eyebrow"><i></i>{live} live on Google Play · {len(APPS) - live} on the way</span>
<h1>Games and apps<br><span class="grad">that just work offline.</span></h1>
<p class="lead">CodeAxee makes small, polished Android games and private apps. Native Kotlin, no sign-ups, and built to run without an internet connection.</p>
<div class="herocta"><a class="btn solid" href="#games">See the games</a><a class="btn ghost" href="#apps">See the apps</a></div>
<ul class="facts"><li><b>17</b><span>games in Sky Stacker</span></li><li><b>1,000</b><span>levels in Block Bloom</span></li><li><b>0</b><span>accounts needed</span></li></ul>
</div></header>
<main>
<section id="games" class="wrap sec"><div class="sechead"><span class="kick">Games</span><h2>Play anywhere, even offline</h2></div>
<div class="cards">{games}</div></section>
<section id="apps" class="wrap sec"><div class="sechead"><span class="kick">Apps</span><h2>Private by design</h2>
<p class="muted">Your data stays on your phone. No accounts, no ads.</p></div>
<div class="cards two">{apps}</div></section>
<section id="more" class="wrap sec"><div class="sechead"><span class="kick">More games</span><h2>From the workshop</h2>
<p class="muted">Play Ricochet in your browser now. The others are still in development.</p></div>
<div class="cards four">{older}</div></section>
</main>"""
    out += footer("")
    return out


def page(a):
    p = "../"
    style = f'<style>:root{{--a:{a["accent"]};--a2:{a["accent2"]};--bg:{a["bg"]}}}</style>'
    canon = f"{SITE}{a['slug']}/"
    out = head(f"{a['full']} — CodeAxee", a["short"], canon, f"{SITE}img/{a['slug']}/feature.webp", p, "\n" + style)
    out += nav(p, back=True)
    ar = f'<div class="arname" lang="ar">{a["arabic"]}</div>' if a.get("arabic") else ""
    site = (f'<a class="btn ghost" href="{a["site"]}">Visit the AntapexAI site ↗</a>' if a.get("site") else "")
    shots_cls = "shots land" if a["landscape"] else "shots"
    w, h = (1280, 720) if a["landscape"] else (540, 960)
    shots = "".join(f'<img src="{p}img/{a["slug"]}/s{i}.webp" alt="{e(a["name"])} screenshot {i}" width="{w}" height="{h}" loading="lazy">'
                    for i in range(1, a["shots"] + 1))
    feats = "".join(f'<div class="feat"><span class="fi">{ic}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for ic, t, d in a["features"])
    priv = f'<a href="{a["privacy"]}">Read the privacy policy</a>' if a.get("privacy") else "—"
    rows = [("Platform", a.get("platform", "Android")), ("Category", a["genre"]), ("Price", a["price"]),
            ("Status", STATUS[a["status"]][0])]
    if a.get("package"): rows.append(("Package", f'<code>{a["package"]}</code>'))
    if a.get("url"): rows.append(("Play", f'<a href="{a["url"]}">{a["url"].split("//")[1]}</a>'))
    rows.append(("Privacy", priv))
    table = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
    tags = "".join(f"<span>{e(t)}</span>" for t in a["tags"])
    out += f"""
<header class="dhero"><div class="wrap dgrid">
<div class="dtext">
<div class="dtitle"><img class="dic" src="{p}img/{a['slug']}/icon.webp" alt="{e(a['name'])} icon" width="88" height="88">
<div>{pill(a)}<h1>{e(a['name'])}</h1>{ar}</div></div>
<p class="dtag">{e(a['tagline'])}</p>
<p class="lead">{e(a['short'])} {e(a['lead'])}</p>
<div class="herocta">{play_btn(a, big=True)}{site}</div>
<div class="tags">{tags}</div>
</div>
<div class="dart"><img src="{p}img/{a['slug']}/feature.webp" alt="{e(a['full'])} feature graphic" width="1024" height="500"></div>
</div></header>
<main>
<section class="sec"><div class="wrap sechead"><span class="kick">Screenshots</span><h2>A look inside</h2></div>
<div class="{shots_cls}" tabindex="0" aria-label="Screenshots, scroll sideways">{shots}</div></section>
<section class="wrap sec"><div class="sechead"><span class="kick">Highlights</span><h2>What's inside</h2></div>
<div class="feats">{feats}</div></section>
<section class="wrap sec"><div class="infobox"><div><span class="kick">Details</span><h2>{e(a['full'])}</h2>
<div class="herocta">{play_btn(a)}</div></div><dl>{table}</dl></div></section>
</main>"""
    out += footer(p)
    return out


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", path)


if __name__ == "__main__":
    write("index.html", index())
    for a in APPS + MORE:
        write(f"{a['slug']}/index.html", page(a))
    today = __import__("datetime").date.today().isoformat()
    urls = [SITE] + [f"{SITE}{a['slug']}/" for a in APPS + MORE]
    body = "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
