import sys, os
S = sys.argv[1]
ICONV = "20261215"  # bump when any game icon changes, so browsers fetch the new file
EMAIL = "info@naturaldopaminestudios.com"
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.6 2.3c-.2.2-.3.6-.3 1v17.4c0 .4.1.8.3 1l9.7-9.7L3.6 2.3zm10.8 10.8 2.9 2.9-11.1 6.3 8.2-9.2zm0-2.2L6.2 1.7l11.1 6.3-2.9 2.9zm3.9 4.4-3-3 3-3 3.4 1.9c1 .6 1 1.5 0 2.1l-3.4 2z"/></svg>'

APPS = [
  dict(slug="laneguard", name="Lane Guard", genre="Tower defense",
       pkg="com.naturaldopaminestudio.laneguard", live=False,
       desc="One road, one Beacon, one Guard. Build and evolve five kinds of towers on a hand-built miniature battlefield, beat eight lords and keep the Beacon burning across 200 stages. Plus a Daily Challenge with optional online leaderboards."),
  dict(slug="empirestreet", name="Empire Street", genre="Idle tycoon",
       pkg="com.naturaldopaminestudio.empirestreet", live=False,
       desc="From lemonade stand to city empire. Grow a street of small shops into a business empire. Upgrade your businesses, prepare for storms and other disasters before they hit, and climb the daily and weekly leaderboards."),
  dict(slug="lanternjunction", name="Lantern Junction", genre="Puzzle",
       pkg="com.naturaldopaminestudio.lanternjunction", live=False,
       desc="Route the wagons, light the yard. Set the switches so every wagon rolls into the right siding: four of a color couple up and leave. Switches flip after every wagon, so plan ahead. Hundreds of levels, plays offline."),
  dict(slug="beeline", name="Bee Line", genre="Puzzle",
       pkg="com.naturaldopaminestudios.beeline", live=False,
       desc="A calm, clever honeycomb puzzle. Tap a bee to free it, match three in your flower tray and keep the tray clear. Queen bees, spinning combs, hundreds of levels and a new Daily Puzzle every day. Plays offline."),
  dict(slug="groveblocks", name="Grove Blocks", genre="Block puzzle",
       pkg="com.naturaldopaminestudios.groveblocks", live=False,
       desc="A relaxing block puzzle with a garden twist. Fit blocks on the board and clear rows and columns to make hidden buds bloom. Garden levels, an endless Classic mode, no timer, and it plays offline."),
]

def head(title, active, root=""):
    cur = lambda k: ' aria-current="page"' if active == k else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="NaturalDopamineStudios is an independent studio making feel-good mobile games: Lane Guard, Empire Street, Lantern Junction, Bee Line and Grove Blocks.">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <header class="site-header">
    <div class="container">
      <a class="brand" href="/"><img class="brand-mark" src="/assets/studio-icon.png" alt="">NaturalDopamineStudios</a>
      <nav class="nav" aria-label="Main">
        <a href="/#apps"{cur("apps")}>Games</a>
        <a href="/support.html"{cur("support")}>Support</a>
        <a href="/privacy.html"{cur("privacy")}>Privacy</a>
      </nav>
    </div>
  </header>
'''

FOOT = '''
  <footer class="site-footer">
    <div class="container">
      <span>© <span id="year">2026</span> NaturalDopamineStudios. All rights reserved.</span>
      <span><a href="/support.html">Support</a><a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a></span>
    </div>
  </footer>
  <script>document.getElementById("year").textContent = new Date().getFullYear();</script>
</body>
</html>
'''

def card(a):
    url = f"https://play.google.com/store/apps/details?id={a['pkg']}"
    # Set live=True in APPS once the game is public on Google Play.
    badge = (f'<a class="store-badge" href="{url}" aria-label="Get {a['name']} on Google Play">{PLAY}<span>Get it on<strong>Google Play</strong></span></a>'
             if a.get("live") else
             f'<span class="store-badge soon" aria-label="{a['name']} is coming soon to Google Play">{PLAY}<span>Coming soon to<strong>Google Play</strong></span></span>')
    return f'''        <article class="app-card" id="{a['slug']}">
          <div class="app-icon"><img src="/assets/{a['slug']}-icon.png?v={ICONV}" alt="{a['name']} icon" width="72" height="72"></div>
          <h3>{a['name']}</h3>
          <p class="app-genre">{a['genre']}</p>
          <p>{a['desc']}</p>
          <div class="badges">
            {badge}
          </div>
          <div class="app-links"><a href="/{a['slug']}/privacy/">Privacy policy</a><a href="/support.html">Support</a></div>
        </article>
'''

def write(path, s):
    full = os.path.join(S, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(s)

write("index.html", head("NaturalDopamineStudios · Feel-good mobile games", "home") + f'''  <main>
    <section class="hero">
      <div class="container">
        <h1>Games that give you a<br><span class="gradient-text">natural dopamine boost</span></h1>
        <p>NaturalDopamineStudios is an independent studio making small, satisfying mobile games. Easy to pick up, hard to put down, and free to play.</p>
        <a class="btn" href="#apps">See our games</a>
      </div>
    </section>

    <section id="apps">
      <div class="container">
        <h2 class="section-title">Our games</h2>
        <p class="section-sub">Free-to-play Android games, launching on Google Play soon.</p>
        <div class="apps-grid">
{"".join(card(a) for a in APPS)}        </div>
      </div>
    </section>

    <section id="about">
      <div class="container">
        <div class="about">
          <h2 class="section-title">About the studio</h2>
          <p>We build games that are simple, fair and genuinely fun. No accounts to create, progress saved on your device, and ads you mostly choose to watch. Have an idea, a bug report or just want to say hi? Visit our <a href="/support.html">support page</a>.</p>
        </div>
      </div>
    </section>
  </main>
''' + FOOT)

write("support.html", head("Support · NaturalDopamineStudios", "support") + f'''  <main class="page">
    <div class="container prose">
      <h1>Support</h1>
      <p class="updated">Need help with one of our games? We're here for you.</p>

      <div class="contact-card">
        <p>Email us and we'll usually reply within 1 to 2 business days:</p>
        <p><a class="email" href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p>To help us help you faster, please include the game name, your device model, your Android version and a short description of the problem.</p>
      </div>

      <h2>Frequently asked questions</h2>
      <details>
        <summary>Where is my progress saved?</summary>
        <p>All of our games save your progress on your device. There's no account to create. Uninstalling a game or clearing its data deletes that progress, so be careful before you do.</p>
      </details>
      <details>
        <summary>Why do I see ads, and can I change ad personalization?</summary>
        <p>Our games are free and supported by ads. Most ads are rewarded ads you choose to watch for a bonus. You can change whether ads are personalized in each game's settings (look for Ad privacy), or reset your advertising ID in your Android settings under Privacy &gt; Ads.</p>
      </details>
      <details>
        <summary>How do I delete my data?</summary>
        <p>Your game data lives on your device, so uninstalling removes it. Empire Street also has Settings &gt; Delete my data, and Lane Guard lets you leave the online leaderboards from the Daily screen. For anything else, email us. See each game's <a href="/privacy.html">privacy policy</a> for details.</p>
      </details>
      <details>
        <summary>I found a bug or have a feature idea</summary>
        <p>We love hearing from you. Send it to the email above and we'll take a look.</p>
      </details>
    </div>
  </main>
''' + FOOT)

items = "".join(f'''        <li><a href="/{a['slug']}/privacy/"><img src="/assets/{a['slug']}-icon.png?v={ICONV}" alt="">{a['name']} privacy policy</a></li>
''' for a in APPS)
write("privacy.html", head("Privacy · NaturalDopamineStudios", "privacy") + f'''  <main class="page">
    <div class="container prose">
      <h1>Privacy</h1>
      <p class="updated">Last updated: December 15, 2026</p>

      <h2>Our games</h2>
      <p>Each game has its own privacy policy that explains exactly what it collects, which ad and leaderboard services it uses, and the choices you have.</p>
      <ul class="policy-list">
{items}      </ul>

      <h2>This website</h2>
      <p>This website is a simple static site. It does not use cookies, analytics, ads or forms, and we do not collect any personal information through it. The site is hosted on GitHub Pages, and GitHub may log basic technical data such as your IP address for security, as described in the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a>.</p>
      <p>If you email us, we use your email address and message only to reply to you.</p>

      <h2>Contact</h2>
      <p>Questions about privacy? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
  </main>
''' + FOOT)

write("terms.html", head("Terms of Use · NaturalDopamineStudios", "terms") + f'''  <main class="page">
    <div class="container prose">
      <h1>Terms of Use</h1>
      <p class="updated">Last updated: December 4, 2026</p>
      <p>By downloading or playing a game from NaturalDopamineStudios, you agree to these terms.</p>
      <h2>Use of the games</h2>
      <p>We grant you a personal, non-transferable license to use our games on devices you own or control, in line with the Google Play terms that apply to your download. Don't copy, modify, reverse engineer, cheat in online features, or otherwise misuse the games.</p>
      <h2>Ads and online features</h2>
      <p>Our games are supported by ads served by third parties. Optional online features such as leaderboards may change or end at any time. Display names on leaderboards are generated automatically.</p>
      <h2>Disclaimer</h2>
      <p>The games are provided "as is" without warranties of any kind. To the extent permitted by law, we are not liable for any indirect or consequential damages, or for lost game progress, arising from your use of the games.</p>
      <h2>Changes</h2>
      <p>We may update these terms from time to time. Continuing to play means you accept the updated terms.</p>
      <h2>Contact</h2>
      <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
  </main>
''' + FOOT)

write("404.html", head("Page not found · NaturalDopamineStudios", "none") + '''  <main class="page">
    <div class="container prose" style="text-align:center">
      <h1>Page not found</h1>
      <p class="updated">That page doesn't exist.</p>
      <a class="btn" href="/">Back to home</a>
    </div>
  </main>
''' + FOOT)
print("ok")
