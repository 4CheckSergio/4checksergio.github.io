"""Builds the ForeCheck feature pages. Run from the repo root: python3 build/site.py

Every visible string goes through t(key, english). Translations live in build/i18n_pages.json
as {key: {"de": ..., "fr": ..., "it": ...}}; anything missing falls back to English.
All numbers and players on these pages are invented demo data.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import charts as C
import seo
import langs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TR_PATH = os.path.join(ROOT, "build", "i18n_pages.json")
TR = json.load(open(TR_PATH, encoding="utf-8")) if os.path.exists(TR_PATH) else {}

PAGES = [
    ("hockey", "hockey.html", "Ice hockey"),
    ("load", "load.html", "Load"),
    ("conditioning", "conditioning.html", "Conditioning"),
    ("calendar", "calendar.html", "Calendar"),
    ("strength", "strength.html", "Strength & testing"),
    ("rehab", "rehab.html", "Rehab"),
    ("players", "players.html", "Players"),
    ("security", "security.html", "Security"),
    ("science", "science.html", "Science"),
]

_dict = {}


def t(key, en, tag="span", cls=None):
    _dict[key] = dict({"en": en}, **TR.get(key, {}))
    c = ' class="%s"' % cls if cls else ""
    return '<%s%s data-i18n="%s">%s</%s>' % (tag, c, key, en, tag)


def tt(key, en):
    """Register a string and return it bare, for elements that carry data-i18n themselves."""
    _dict[key] = dict({"en": en}, **TR.get(key, {}))
    return en


LOGO = '<svg viewBox="6 12 104 90" fill="currentColor" aria-hidden="true"><polygon points="44,98 57,98 104,16"/><polygon points="62,98 68,98 104,16"/><polygon points="73,98 76,98 104,16"/><polygon points="12,56 32,56 58,98 38,98"/><polygon points="10,52 100,52 100,55.5 10,55.5"/><polygon points="104,16 19,52 11,52"/></svg>'


THEME_BTN = ('<button class="themeb" id="theme-btn" type="button" aria-label="Light mode" title="Light mode">'
             '<svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
             '<svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button>')


def header(active):
    links = "".join('<a href="%s"%s data-i18n="nav_%s">%s</a>' % (href, ' aria-current="page"' if pid == active else "", pid, tt("nav_" + pid, label)) for pid, href, label in PAGES)
    return """<header class="top">
  <div class="wrap">
    <a class="mark" href="index.html" aria-label="ForeCheck home">%s<span>FORECHECK</span></a>
    <nav class="links pages" aria-label="Product">%s</nav>
    <div class="actions">
      %s
      <label class="lang" title="Language"><span class="sr">Language</span><select id="lang-select" aria-label="Language"><option value="en">EN</option><option value="de">DE</option><option value="fr">FR</option><option value="it">IT</option></select></label>
      <a class="btn" href="index.html#contact" data-i18n="cta_talk">%s</a>
    </div>
  </div>
  <details class="menu"><summary data-i18n="menu">%s</summary><nav aria-label="Product">%s</nav></details>
</header>""" % (LOGO, links, THEME_BTN, tt("cta_talk", "Talk to us"), tt("menu", "Product"), links)


ABOUT = "ForeCheck (fore-check.ch) is science-backed sports performance and athlete monitoring software for coaches and medical staff in team and individual sports: training load and ACWR, heart rate, Wattbike conditioning, strength programming, fitness testing, return to play, wellness check-ins and team calendars. Built first for ice hockey, in Switzerland."


def footer(active):
    nxt = PAGES[(next((i for i, p in enumerate(PAGES) if p[0] == active), -1) + 1) % len(PAGES)]   # pages outside the menu (legal) point to the first page
    return """<section class="next">
  <div class="wrap next-row">
    <div><p class="eyebrow">%s</p><a class="next-link" href="%s" data-i18n="nav_%s">%s</a></div>
    <div class="contact"><span class="eyebrow">%s</span><a href="mailto:info@fore-check.ch">info@fore-check.ch</a></div>
  </div>
</section>
<footer><div class="wrap"><span>© 2026 ForeCheck · info@fore-check.ch · <a href="legal.html" data-i18n="nav_legal">%s</a></span>%s</div><div class="wrap"><span class="about">%s</span></div></footer>""" % (
        t("next", "Next"), nxt[1], nxt[0], tt("nav_" + nxt[0], nxt[2]), t("email_eyebrow", "Email us"), tt("nav_legal", "Privacy &amp; legal notice"), t("footer_demo", "All player examples on this site use invented demo data."), t("footer_about", ABOUT))


RAIL = [("", ["Today", "Team", "Games", "Plan", "Training", "Rehab", "Athletes"])]   # the seven places of the app since 12/2026
MIC = '<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'


def appbar(active_room):
    """The app shell since the October makeover: grouped side menu, then a slim top bar with search and the round mic."""
    groups = "".join('%s%s' % ('<span class="grp">%s</span>' % g if g else "", "".join('<span class="rm%s">%s</span>' % (" on" if r == active_room else "", r.replace("&", "&amp;")) for r in rooms)) for g, rooms in RAIL)
    return '<div class="rail"><span class="appmark">%s FORECHECK</span>%s</div>' % (LOGO, groups)


def topbar():
    return '<div class="mtop"><span class="srch">%s</span><span class="micb">%s</span><span class="sp"></span><span class="tag demo">%s</span><span class="bell">3</span><span class="av">DC</span></div>' % (
        t("find_ph", "Find a player, session or drill…"), MIC, t("tag_demo", "Demo data"))


def kpis(items):
    return '<div class="kpis">%s</div>' % "".join('<div class="kpi%s"><span>%s</span><b>%s</b></div>' % (" acc" if acc else "", lab, val) for lab, val, acc in items)


def screen(room, title, sub, body):
    return '<figure class="screen shell">%s<div class="smain">%s<div class="app"><div class="apphead"><h4>%s</h4><span class="sub">%s</span></div>%s</div></div></figure>' % (
        appbar(room), topbar(), title, sub, body)


def panel(title, body, cls=""):
    return '<div class="pnl %s"><p class="ptitle">%s</p>%s</div>' % (cls, title, body)


# real app screens (demo club, invented players), shown at the top of each page; method details covered before export
SIZES = json.load(open(os.path.join(ROOT, "assets", "app", "new", "_sizes.json"), encoding="utf-8"))
REAL = {p: "hero_" + p for p in ("hockey", "load", "conditioning", "calendar", "strength", "rehab")}


def real_shot(name, alt_key="alt_demo", alt="ForeCheck screen with invented demo data"):
    """A crop of the real app (demo club, invented players) from assets/app/new; size read from _sizes.json."""
    w, h = SIZES[name]
    return '<figure class="appshot">%s</figure>' % pic(name, ' width="%d" height="%d" data-i18n-alt="%s" alt="%s" loading="lazy"' % (w, h, alt_key, tt(alt_key, alt)))


def pic(name, attrs):
    """App picture with its light-mode twin (name-light.webp): the <source> follows the device setting,
    assets/mode.js forces it on or off when the visitor picks a mode with the sun/moon button."""
    img = '<img src="assets/app/new/%s.webp"%s>' % (name, attrs)
    if not os.path.exists(os.path.join(ROOT, "assets", "app", "new", name + "-light.webp")):
        return img
    return '<picture><source data-lt srcset="assets/app/new/%s-light.webp" media="(prefers-color-scheme: light)">%s</picture>' % (name, img)


def hero(pid, room, h1, lead, art):
    return """<section class="phero" data-bg="%s">
  <canvas class="bgfx" aria-hidden="true"></canvas>
  <div class="wrap phero-in">
    <p class="eyebrow">%s</p>
    <h1>%s</h1>
  </div>
  <div class="wrap shot">%s</div>
</section>""" % (pid, room, h1, real_shot(REAL[pid]).replace(' loading="lazy"', ' fetchpriority="high"') if pid in REAL else art)


def rows(items):
    out = []
    for i, (eyebrow, h, p, art) in enumerate(items):
        out.append('<div class="frow%s"><div class="ftext"><p class="eyebrow">%s</p><h3>%s</h3><details class="fmore"><summary><i>i</i>%s</summary><p>%s</p></details></div><div class="fart">%s</div></div>' % (
            " flip" if i % 2 else "", eyebrow, h, t("fmore", "More"), p, art))
    return '<section class="features"><div class="wrap">%s</div></section>' % "".join(out)


NEW_ROWS = {
    "load": [("nf_hrz_h", "nf_hr_p", None, "new_load")],
    "conditioning": [("nf_rec_h", "nf_rec_p", None, "new_conditioning")],
    "calendar": [("nf_rink_h", "nf_rink_p", None, "new_calendar")],
    "strength": [("nf_tl_h", "nf_tl_p", None, "new_strength")],
    "players": [("nf_ck_h", "nf_rpe_p", None, "new_players")],
}


def new_rows(pid):
    """What is new this season on this page, shown with a real screen from the app (invented players)."""
    out = []
    for h, p, p2, img in NEW_ROWS.get(pid, []):
        text = t(p, TR.get(p, {}).get("en", "")) + (" " + t(p2, TR.get(p2, {}).get("en", "")) if p2 else "")
        art = real_shot(img)
        out.append((t("new_eyebrow", "New this season"), t(h, TR.get(h, {}).get("en", "")), text, art))
    return out


def answers(qs, eyebrow=None, h2=None):
    return '<section class="sheet answers"><div class="wrap"><div class="sec-head"><p class="eyebrow">%s</p><h2>%s</h2></div><ul class="qa">%s</ul></div></section>' % (
        eyebrow or t("qa_eyebrow", "Questions it answers"), h2 or t("qa_h2", "What you decide with it"), "".join("<li>%s</li>" % q for q in qs))


# ---------------------------------------------------------------- pages

def page_load():
    chart, acwr = C.load_chart()
    shot = screen("Team", t("ld_screen_t", "Team · Load"), t("ld_screen_s", "Workload and readiness monitoring"),
                  kpis([(t("k_sessions", "Sessions"), "341", 0), (t("k_trimp", "TRIMP / session"), "125", 0), (t("k_acute", "Acute load"), "498", 0), (t("k_chronic", "Chronic load"), "450", 0), (t("k_hrmax", "HR avg % max"), "75", 0), ("ACWR", "%.2f" % acwr, 1)])
                  + panel(t("ld_p1", "Daily TRIMP, chronic load and ACWR · team average"), chart + '<div class="legend"><i class="lg bar"></i>%s<i class="lg area"></i>%s<i class="lg line"></i>ACWR</div>' % (t("lg_day", "Day TRIMP"), t("lg_chronic", "Chronic load")))
                  + panel(t("ld_p2b", "Every player · ACWR today"), C.player_acwr()))
    feats = [
        (t("ld_f1e", "Ice load"), t("ld_f1h", "Every shift, practice and game, already counted"),
         t("ld_f1p", "Catapult sessions sync on their own a couple of hours after the ice. ForeCheck turns them into volume, intensity and skating demand per player, so nobody exports or merges anything."),
         real_shot("load_strips")),
        (t("ld_f2e", "Heart rate"), t("ld_f2h", "Inside the effort, not only the distance"),
         t("ld_f2p2", "Heart-rate zones per player and per session. See who really worked in the red and who cruised."),
         real_shot("load_hr")),
        (t("ld_f3e", "Acute:chronic"), t("ld_f3h", "Spikes flagged before they hurt"),
         t("ld_f3p2", "An acute:chronic workload ratio for every player, with a word on every status, so the conversation starts with the right two names."),
         real_shot("load_today")),
    ]
    qs = [t("ld_q1", "Who needs less ice today?"), t("ld_q2", "Who is under-loaded and needs extra work?"), t("ld_q3", "Was last night's game harder than usual?"), t("ld_q4", "Is the team load climbing too fast this week?")]
    return ("load", tt("ld_title", "Load monitoring"),
            hero("load", t("ld_eyebrow", "Team · Load · Heart rate"), t("ld_h1", 'Know the load.<br><span class="r">Before it bites.</span>'),
                 t("ld_lead", "Ice load, intensity and heart rate for every player, every session. ForeCheck reads the Catapult data for you and shows only the players who need a different plan today."), shot)
            + rows(new_rows("load") + feats) + answers(qs))


def table_sessions():
    rows_ = [("10/10", "Ice practice", 14, 70, 112, 74), ("09/10", "Game · away", 19, 62, 168, 81), ("08/10", "Ice practice", 13, 75, 142, 77), ("07/10", "Ice practice", 14, 77, 136, 78), ("06/10", "Game · home", 19, 60, 171, 82)]
    head = "<tr><th>%s</th><th>%s</th><th>%s</th><th>min</th><th>TRIMP</th><th>%%HRmax</th></tr>" % (tt("th_date", "Date"), tt("th_session", "Session"), tt("th_players", "Players"))
    head = head.replace("<th>Date</th>", '<th data-i18n="th_date">Date</th>').replace("<th>Session</th>", '<th data-i18n="th_session">Session</th>').replace("<th>Players</th>", '<th data-i18n="th_players">Players</th>')
    body = ""
    for d, s, p, m, tr, hr in rows_:
        key = {"Ice practice": "s_ice", "Game · away": "s_away", "Game · home": "s_home"}[s]
        body += '<tr><td>%s</td><td data-i18n="%s">%s</td><td>%d</td><td>%d</td><td%s>%d</td><td>%d</td></tr>' % (d, key, tt(key, s), p, m, ' class="hot"' if tr > 160 else "", tr, hr)
    return '<div class="tblwrap"><table class="tbl">%s%s</table></div>' % (head, body)


def flags_card():
    items = [("hi", "#27 F", "1.48", t("fl1", "3 games in 4 days · cap ice time")), ("hi", "#7 D", "1.42", t("fl2", "Back from illness · build up gently")), ("lo", "#14 F", "0.71", t("fl3", "Scratched twice · add extra skate"))]
    li = "".join('<li class="%s"><b>%s</b><span class="v">%s</span>%s</li>' % (c, n, v, txt) for c, n, v, txt in items)
    return panel(t("fl_t", "Today's flags"), '<ul class="flags">%s</ul>' % li)


def page_conditioning():
    shot = screen("Training", t("cd_screen_t", "Conditioning"), t("cd_screen_s", "Off-ice bike sessions · efforts, fatigue, next-time targets"),
                  kpis([(t("k_dur", "Duration"), "56:00", 0), (t("k_np", "Average / NP"), "222 / 255 W", 0), (t("k_work", "Work"), "745 kJ", 0), (t("k_hr", "HR avg / max"), "146 / 174", 0), (t("k_best", "Best 5 s"), "834 W", 0), (t("k_ftp", "FTP (est.)"), "223 W", 1)])
                  + panel(t("cd_p1", "Workout · power by zone and heart rate"), C.power_trace() + '<div class="legend"><i class="lg z1"></i>%s<i class="lg z2"></i>%s<i class="lg z7"></i>%s<i class="lg hrl"></i>%s</div>' % (t("lg_rec", "Recovery"), t("lg_end", "Endurance"), t("lg_spr", "Sprint"), t("lg_hr", "Heart rate"))))
    target = '<div class="raise"><b>%s</b><ul><li>%s</li><li>%s</li><li>%s</li></ul></div>' % (
        t("cd_raise", "Raise · next time aim for 695 W"), t("cd_r1", "First rep 433 W, last rep 722 W: the last third rose 16% over the first."), t("cd_r2", "Decrement score 12.3%: every rep stayed close to the best one."), t("cd_r3", "You finished stronger than you started, so open at the level of your last reps."))
    feats = [
        (t("cd_f1e", "Wattbike"), t("cd_f1h", "Every ride in, without typing a number"),
         t("cd_f1p", "Athletes export their Wattbike Hub session (TCX) and ForeCheck reads it: power, cadence, heart rate and the structure of the workout, block by block."),
         panel(t("cd_import", "Rides this week"), rides_list())),
        (t("cd_f2e", "Rep by rep"), t("cd_f2h", "See fatigue inside the set"),
         t("cd_f2p", "Sprints and intervals are split into reps automatically. First versus last rep, decrement score and power per heartbeat show whether the athlete held the quality."),
         real_shot("cond_ride")),
        (t("cd_f3e", "Next time"), t("cd_f3h", "A target for the next session, not just a report"),
         t("cd_f3p", "Each block ends with a plain recommendation: raise, hold or lower, with the watts to aim for. The same session name is compared over the weeks."),
         panel(t("cd_tgt", "Recommendation"), target)),
    ]
    qs = [t("cd_q1", "Did the athlete hold power to the last rep?"), t("cd_q2", "What should the next session's target be?"), t("cd_q3", "Is aerobic fitness improving between blocks?"), t("cd_q4", "Who skipped their off-ice work this week?")]
    return ("conditioning", tt("cd_title", "Conditioning"),
            hero("conditioning", t("cd_eyebrow", "Training · Conditioning"), t("cd_h1", 'Off-ice work, <span class="r">analysed for you.</span>'),
                 t("cd_lead", "Bike sessions turned into efforts, fatigue and a clear target for next time. Your athletes ride, ForeCheck does the maths."), shot)
            + rows(new_rows("conditioning") + feats) + answers(qs))


def rides_list():
    rows_ = [("#27 F", "3×6 s · 3×10×10 s", "56 min", "ok"), ("#5 D", "15-10-5-5 min", "55 min", "ok"), ("#14 F", "4×4 min VO2", "42 min", "ok"), ("#44 D", "—", "", "miss")]
    li = "".join('<li class="%s"><b>%s</b><span>%s</span><span class="v">%s</span></li>' % (c, n, w if c == "ok" else '<span data-i18n="cd_missing">%s</span>' % tt("cd_missing", "No ride yet"), d) for n, w, d, c in rows_)
    return '<ul class="rides">%s</ul>' % li


def month_grid():
    # October 2026 starts on a Thursday
    days = ["M", "T", "W", "T", "F", "S", "S"]
    keys = ["d_mo", "d_tu", "d_we", "d_th", "d_fr", "d_sa", "d_su"]
    ev = {2: ("home", ""), 4: ("away", ""), 9: ("home", ""), 11: ("away", "t"), 13: ("away", "t"), 16: ("home", ""), 18: ("away", ""), 23: ("home", ""), 25: ("away", "t"), 30: ("home", "")}
    head = "".join('<div class="dh" data-i18n="%s">%s</div>' % (k, tt(k, d)) for k, d in zip(keys, ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]))
    cells = '<div class="dc mute"></div>' * 3
    for d in range(1, 32):
        e = ev.get(d)
        inner = '<span class="dn">%d</span>' % d
        if e:
            inner += '<i class="g %s"></i>' % e[0]
            if e[1]:
                inner += '<i class="bolt" title="travel"></i>'
        elif (d + 3) % 7 not in (6,):
            inner += '<i class="pr"></i>'
        cells += '<div class="dc">%s</div>' % inner
    legend = '<div class="legend"><i class="lg home"></i>%s<i class="lg away"></i>%s<i class="lg pr"></i>%s<i class="lg bolt"></i>%s</div>' % (t("lg_home", "Home game"), t("lg_away", "Away game"), t("lg_prac", "Practice"), t("lg_travel", "High travel strain"))
    return '<div class="month"><p class="mname" data-i18n="oct">%s 2026</p><div class="mgrid">%s%s</div>%s</div>' % (tt("oct", "October"), head, cells, legend)


def phone_calendar():
    items = [("17:30", t("pc1", "Ice practice"), ""), ("19:45", t("pc2", "Recovery bike · 20 min"), ""), ("Sat 19:45", t("pc3", "Away game · bus 15:00"), "away")]
    li = "".join('<li class="%s"><time>%s</time>%s</li>' % (c, a, b) for a, b, c in items)
    return '<div class="phone"><div class="notch"></div><p class="pt">%s</p><ul class="pcal">%s</ul><p class="sub-ok">%s</p></div>' % (t("pc_t", "Today"), li, t("pc_sub", "Subscribed · updates by itself"))


def page_calendar():
    shot = screen("Plan", t("cl_screen_t", "Calendar"), t("cl_screen_s", "Team, groups and every player · games, practices, travel"),
                  '<div class="two">%s%s</div>' % (panel(t("cl_p1", "Team calendar"), month_grid()), panel(t("cl_p2", "Season load plan · planned vs done"), C.season_plan() + '<div class="legend"><i class="lg plan"></i>%s<i class="lg done"></i>%s<i class="lg gm"></i>%s</div>' % (t("lg_plan", "Planned"), t("lg_done", "Done"), t("lg_games", "Games")))))
    feats = [
        (t("cl_f1e", "On every phone"), t("cl_f1h", "One link per player, always up to date"),
         t("cl_f1p", "Each player and staff member gets a private calendar link for their phone. Games, practices, gym and rehab sessions appear on their own, and changes show up without a message in the group chat."),
         phone_calendar()),
        (t("cl_f2e", "Travel strain"), t("cl_f2h", "Heavy road weeks, flagged in advance"),
         t("cl_f2p", "The full league schedule is imported and kept current. Weeks with long bus trips and late arrivals are marked, so recovery is planned before the trip, not after."),
         real_shot("cal_trips")),
        (t("cl_f3e", "Season plan"), t("cl_f3h", "Plan the hard weeks and the easy ones"),
         t("cl_f3p", "Weekly load targets for the whole season sit next to the game schedule. As the weeks are played, the real load fills in, so you see straight away when the plan and reality drift apart."),
         panel(t("cl_groups", "Groups"), groups_card())),
    ]
    qs = [t("cl_q1", "Where does everyone need to be this week?"), t("cl_q2", "Which road trips need an extra recovery day?"), t("cl_q3", "Are we on track with the season plan?"), t("cl_q4", "Did every player get the schedule change?")]
    return ("calendar", tt("cl_title", "Calendar & planning"),
            hero("calendar", t("cl_eyebrow", "Plan · Season · Calendar"), t("cl_h1", 'Everyone in the <span class="r">right place.</span>'),
                 t("cl_lead", "Team, group and individual calendars on every phone, the full game schedule, travel strain and the season load plan in one place."), shot)
            + rows(new_rows("calendar") + feats) + answers(qs))


def trip_card():
    rows_ = [(t("tr1", "Thu"), t("tr1b", "Bus 780 km · arrive 02:10"), "hi"), (t("tr2", "Fri"), t("tr2b", "Away game"), ""), (t("tr3", "Sat"), t("tr3b", "Away game · home 03:40"), "hi"), (t("tr4", "Sun"), t("tr4b", "Recovery day planned"), "ok")]
    return '<ul class="trip">%s</ul>' % "".join('<li class="%s"><b>%s</b>%s</li>' % (c, a, b) for a, b, c in rows_)


def groups_card():
    gs = [(t("gp1", "Forwards"), "12"), (t("gp2", "Defence"), "8"), (t("gp3", "Goalies"), "3"), (t("gp4", "Rehab group"), "2"), (t("gp5", "Junior call-ups"), "4")]
    return '<ul class="chips">%s</ul>' % "".join('<li>%s<span>%s</span></li>' % g for g in gs)


def page_strength():
    rows_ = [("A1", "Back squat", "4 × 5", "80%"), ("A2", "Copenhagen plank", "3 × 20 s", "—"), ("B1", "Trap-bar jump", "4 × 3", "30%"), ("B2", "Single-leg RDL", "3 × 8", "RPE 7")]
    trs = "".join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td>%s</tr>' % (a, b, c, d, "".join('<td>%s</td>' % kg for kg in kgs(d, i))) for i, (a, b, c, d) in enumerate(rows_))
    table = '<div class="tblwrap"><table class="tbl"><tr><th></th><th data-i18n="th_ex">%s</th><th data-i18n="th_sets">%s</th><th data-i18n="th_load">%s</th><th>#5 D</th><th>#14 F</th><th>#27 F</th></tr>%s</table></div>' % (tt("th_ex", "Exercise"), tt("th_sets", "Sets × reps"), tt("th_load", "Load"), trs)
    shot = screen("Training", t("st_screen_t", "Training · Strength"), t("st_screen_s", "Week 42 · in-season · forwards"),
                  '<div class="two">%s%s</div>' % (panel(t("st_p1", "Workout · kilos per player from their latest maxes"), table), panel(t("st_p2", "Testing · #27 F vs team"), test_profile())))
    feats = [
        (t("st_f1e", "Strength"), t("st_f1h", "Write the week once, every player gets their kilos"),
         t("st_f1p", "Build a session for the team, a position group or one player, with blocks and supersets. Percentages and RPE turn into kilos from each player's latest maxes."),
         real_shot("str_sections")),
        (t("st_f2e", "Testing"), t("st_f2h", "Fitness tests that mean something"),
         t("st_f2p", "Jumps, sprints, strength and hip tests in one profile per player, scored against the team, against clear thresholds and against the player's own history."),
         panel(t("st_hip", "Hip strength · N/kg"), hip_card())),
        (t("st_f3e", "Linked"), t("st_f3h", "Tests feed the program"),
         t("st_f3p", "A new test result updates the maxes behind every workout, so the program follows the athlete instead of last summer's numbers."),
         panel(t("st_trend", "Countermovement jump · #27 F"), trend_card())),
    ]
    qs = [t("st_q1", "What does each player lift this week?"), t("st_q2", "Who is improving and who is slipping?"), t("st_q3", "Is the groin-to-hip balance where it should be?"), t("st_q4", "Which maxes are out of date?")]
    return ("strength", tt("st_title", "Strength & testing"),
            hero("strength", t("st_eyebrow", "Training · Strength · Testing"), t("st_h1", 'Programs that <span class="r">follow the athlete.</span>'),
                 t("st_lead", "A workout builder that turns percentages into kilos for every player, and tests that show who is improving and who is slipping."), shot)
            + rows(new_rows("strength") + feats) + answers(qs))


def kgs(load, i):
    maxes = [(150, 132, 141), None, (150, 132, 141), None]
    if load.endswith("%") and maxes[i]:
        p = int(load[:-1]) / 100
        return ["%.1f kg" % (round(m * p / 2.5) * 2.5) for m in maxes[i]]
    return ["—", "—", "—"] if load == "—" else ["RPE 7"] * 3


def test_profile():
    tests = [("CMJ", 48.2, 46.0, "cm", "up"), ("10 m", 1.71, 1.74, "s", "down"), ("30 m", 4.12, 4.10, "s", "down"), ("Hip ADD", 6.4, 6.1, "N/kg", "up"), ("Hip ABD", 5.9, 5.6, "N/kg", "up"), ("ADD:ABD", 1.08, 1.09, "", "mid")]
    out = ""
    for name, v, team, unit, good in tests:
        better = (v > team) if good == "up" else (v < team) if good == "down" else True
        pct = 50 + (v - team) / team * 400 * (1 if good != "down" else -1)
        pct = max(8, min(96, pct))
        out += '<div class="tp"><span class="tn">%s</span><span class="tbar"><i class="team"></i><i class="me %s" style="left:%.0f%%"></i></span><span class="tv">%s %s</span></div>' % (name, "good" if better else "bad", pct, v, unit)
    return '<div class="tprof">%s<div class="legend"><i class="lg tmid"></i>%s<i class="lg me"></i>#27 F</div></div>' % (out, t("lg_team", "Team average"))


def hip_card():
    rows_ = [("#5 D", 6.9, 6.0, "1.15", "ok"), ("#14 F", 5.4, 5.2, "1.04", "warn"), ("#27 F", 6.4, 5.9, "1.08", "ok"), ("#44 D", 7.2, 5.8, "1.24", "warn")]
    head = '<tr><th></th><th>ADD</th><th>ABD</th><th>ADD:ABD</th></tr>'
    body = "".join('<tr><td><b>%s</b></td><td>%.1f</td><td>%.1f</td><td class="%s">%s</td></tr>' % r for r in rows_)
    return '<div class="tblwrap"><table class="tbl">%s%s</table></div>' % (head, body)


def trend_card():
    vals = [44.1, 45.0, 44.6, 46.2, 47.1, 48.2]
    w, h = 360, 120
    pts = [(20 + i * (w - 40) / 5, h - 20 - (v - 42) / 8 * (h - 40)) for i, v in enumerate(vals)]
    svg = '<svg viewBox="0 0 %d %d" class="chart">%s%s</svg>' % (w, h, C.polyline(pts, "trend"), "".join('<circle class="tdot" cx="%.1f" cy="%.1f" r="4"/><text class="ax" x="%.1f" y="%.1f" text-anchor="middle">%.1f</text>' % (x, y, x, y - 9, v) for (x, y), v in zip(pts, vals)))
    return svg


def page_rehab():
    stages = [("rh_s1", "Protect"), ("rh_s2", "Mobility"), ("rh_s3", "Strength"), ("rh_s4", "On-ice, no contact"), ("rh_s5", "Full contact")]
    st = "".join('<li class="%s"><i>%d</i><span data-i18n="%s">%s</span></li>' % ("done" if i < 3 else "now" if i == 3 else "", i + 1, k, tt(k, s)) for i, (k, s) in enumerate(stages))
    crit = [(t("rc1", "Single-leg hop · 94% of other side"), "ok"), (t("rc2", "Hip ADD:ABD · 1.06"), "ok"), (t("rc3", "Skating load · 82% of pre-injury"), "now"), (t("rc4", "Contact drills · physio sign-off Thu"), "")]
    cr = "".join('<li class="%s">%s</li>' % (c, x) for x, c in crit)
    shot = screen("Rehab", t("rh_screen_t", "Rehab"), t("rh_screen_s", "#5 D · lower-body injury · day 23"),
                  '<div class="two">%s%s</div>' % (panel(t("rh_p1", "Return-to-play stage"), '<ol class="stages">%s</ol>' % st + panel(t("rh_crit", "Criteria for the next stage"), '<ul class="crit">%s</ul>' % cr, "inner")),
                                                    panel(t("rh_p2", "Ice load during rehab vs pre-injury baseline"), rehab_chart())))
    feats = [
        (t("rh_f1e", "One view"), t("rh_f1h", "Physio, strength coach and head coach read the same page"),
         t("rh_f1p", "Stage, sessions and progress for every rehabbing player, in words the whole staff understands. Medical details stay with the people who need them."),
         real_shot("rh_slots")),
        (t("rh_f2e", "Back on the ice"), t("rh_f2h", "Load rebuilt against the player's own baseline"),
         t("rh_f2p", "Catapult data from rehab skates is compared with the player's own pre-injury load, so return-to-play is based on numbers, not on a feeling."),
         real_shot("rh_weeks")),
        (t("rh_f3e", "In the calendar"), t("rh_f3h", "Rehab sessions where the player sees them"),
         t("rh_f3p", "Rehab sessions go into the player's own calendar, alongside the team schedule, without exposing health details to the rest of the group."),
         phone_calendar()),
    ]
    qs = [t("rh_q1", "When will the player be ready, and for what?"), t("rh_q2", "Is the rehab load close to the player's normal level?"), t("rh_q3", "Who signs off the next stage?"), t("rh_q4", "Does everyone on the staff have the same information?")]
    return ("rehab", tt("rh_title", "Rehab"),
            hero("rehab", t("rh_eyebrow", "Rehab"), t("rh_h1", 'Back on the ice <span class="r">on facts.</span>'),
                 t("rh_lead", "Every rehabbing player's stage, sessions and load in one view, so the physio, the strength coach and the head coach make the same call."), shot)
            + rows(feats) + answers(qs))


def rehab_chart():
    vals = [0, 0, 18, 32, 41, 55, 63, 71, 82]
    w, h = 360, 190
    padl, padb = 30, 22
    bw = (w - padl - 10) / len(vals)
    y = lambda v: 10 + (h - 10 - padb) * (1 - v / 120)
    out = '<svg viewBox="0 0 %d %d" class="chart">' % (w, h)
    out += '<line class="base" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/><text class="ax" x="%d" y="%.1f" text-anchor="end">100%%</text>' % (padl, w - 10, y(100), y(100), w - 12, y(100) - 5)
    for i, v in enumerate(vals):
        if v:
            out += '<rect class="rb" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2"/>' % (padl + i * bw + bw * .18, y(v), bw * .64, y(0) - y(v))
        out += '<text class="ax" x="%.1f" y="%d" text-anchor="middle">W%d</text>' % (padl + i * bw + bw / 2, h - 6, i + 1)
    return out + "</svg>"


def page_players():
    qs_ = [("pl_w1", "Sleep", .8), ("pl_w2", "Energy", .56), ("pl_w3", "Soreness", .34), ("pl_w4", "Stress", .72), ("pl_w5", "Mood", .76)]
    ends = '<li class="gends"><span>%s</span><span>%s</span></li>' % (t("pl_vbad", "Very badly"), t("pl_vwell", "Very well"))
    q = ends + "".join('<li class="g"><span data-i18n="%s">%s</span><span class="gscale"><i style="left:%d%%"></i></span></li>' % (k, tt(k, s), round(v * 100)) for k, s, v in qs_)
    phone = '<div class="phone"><div class="notch"></div><p class="pt">%s</p><ul class="well">%s</ul><p class="sub-ok">%s</p></div>' % (t("pl_how", "How do you feel today?"), q, t("pl_sent", "Sent · thank you"))
    team = panel(t("pl_team", "Team check-in · this morning"), kpis([(t("k_ans", "Answered"), "22 / 25", 0), (t("k_below", "Below own normal"), "3", 0), (t("k_flag", "Flagged"), "2", 1)]) + '<ul class="flags"><li class="hi"><b>#11 F</b><span class="v">↓</span>%s</li><li class="lo"><b>#33 G</b><span class="v">↓</span>%s</li></ul>' % (t("pl_f1b", "Sleep low for three nights"), t("pl_f2", "Soreness high after travel")))
    shot = screen("Athletes", t("pl_screen_t", "Players"), t("pl_screen_s", "Morning check-in, calendar and session RPE from the players' phones"), '<div class="two narrow">%s%s</div>' % (phone, team))
    feats = [
        (t("pl_f1e", "Wellness"), t("pl_f1h", "Twenty seconds in the morning"),
         t("pl_f1p2", "Five quick questions on the phone: sleep, energy, soreness, stress and mood. Each answer is a slide on a grey scale from very badly to very well, with no numbers and no colours, so players answer how they feel, not what score they think the staff want. Staff see who is below their own normal and needs a conversation, not a spreadsheet."),
         real_shot("pl_answers")),
        (t("pl_f2e", "Session RPE"), t("pl_f2h", "How hard it felt, next to how hard it was"),
         t("pl_f2p", "After each session players rate the effort. ForeCheck sets it next to the Catapult and heart-rate load, so mismatches stand out."),
         panel(t("pl_rpe", "Felt vs measured · last practice"), rpe_card())),
        (t("pl_f3e", "Calendar"), t("pl_f3h", "Their week, on their phone"),
         t("pl_f3p", "The same private calendar link carries team practices, games, gym and individual sessions. No app to install, no login to remember."),
         phone_calendar()),
    ]
    qs = [t("pl_q1", "Who slept badly before today's game?"), t("pl_q2", "Did the practice feel harder than it measured?"), t("pl_q3", "Who hasn't checked in this week?"), t("pl_q4", "Does every player know tomorrow's schedule?")]
    return ("players", tt("pl_title", "For players"),
            hero("players", t("pl_eyebrow", "Athletes · iPad check-in"), t("pl_h1", 'Twenty seconds <span class="r">a day.</span>'),
                 t("pl_lead", "A morning check-in, session effort and a personal calendar on every player's phone. Quick for them, useful for you."), shot)
            + rows(new_rows("players") + feats) + answers(qs))


def page_security():
    path = '<ol class="dpath">%s</ol>' % "".join('<li class="%s"><b>%s</b><span>%s</span></li>' % (c, h, d) for c, h, d in [
        ("", t("sx_p1h", "Your staff"), t("sx_p1d", "Laptop, iPad, phone")),
        ("lock", t("sx_p2h", "HTTPS only"), t("sx_p2d", "Encrypted on the way")),
        ("ch", t("sx_p3h", "ForeCheck server"), t("sx_p3d", "Switzerland · Infomaniak")),
        ("ch", t("sx_p4h", "Nightly backup"), t("sx_p4d", "Encrypted · Swiss Backup"))])
    shot = '<figure class="screen secshot"><div class="app">%s%s</div></figure>' % (
        kpis([(t("sk_where", "Data stored in"), t("sk_where_v", "Switzerland"), 1), (t("sk_conn", "Connection"), "HTTPS", 0),
              (t("sk_backup", "Backups"), t("sk_backup_v", "Nightly, encrypted"), 0), (t("sk_ret", "Kept"), t("sk_ret_v", "14 d · 8 w · 12 m"), 0)]),
        panel(t("sx_path", "Where your data goes"), path))
    feats = [
        (t("sx_f1e", "Swiss hosting"), t("sx_f1h", "Your athletes' data stays in Switzerland"),
         t("sx_f1p", "ForeCheck runs on a server in Switzerland, with Infomaniak, a Swiss provider. Player data is stored and processed there, under Swiss law and the Swiss Federal Act on Data Protection (nFADP)."),
         panel(t("sx_loc", "Where it lives"), '<ul class="flags sec"><li class="lo"><b>%s</b><span class="v">CH</span>%s</li><li class="lo"><b>%s</b><span class="v">CH</span>%s</li></ul>' % (
             t("sx_app", "App"), t("sx_app_d", "Infomaniak server in Switzerland"), t("sx_bk", "Backup"), t("sx_bk_d", "Swiss Backup, Switzerland"))) ),
        (t("sx_f2e", "Backups"), t("sx_f2h", "Encrypted every night, kept for a year"),
         t("sx_f2p", "Every night the data is encrypted and copied to a separate backup in Switzerland. We keep 14 daily, 8 weekly and 12 monthly copies, so a mistake or a lost device never costs you a season."),
         panel(t("sx_ret", "Backup copies kept"), kpis([(t("sx_daily", "Daily"), "14", 0), (t("sx_weekly", "Weekly"), "8", 0), (t("sx_monthly", "Monthly"), "12", 1)]))),
        (t("sx_f3e", "Who sees what"), t("sx_f3h", "Health data only for the people who need it"),
         t("sx_f3p", "Every staff member gets a role. The head coach always sees each player's return-to-play stage, and the medical detail behind it can be limited to the physio and doctor whenever the club needs that. Health data such as rehab, heart rate and tests is a separate switch that the club turns on only when it is ready."),
         panel(t("sx_roles", "Roles"), '<ul class="trip"><li class="ok"><b>%s</b>%s</li><li class="ok"><b>%s</b>%s</li><li><b>%s</b>%s</li></ul>' % (
             t("sx_r1", "Head coach"), t("sx_r1d", "Availability, return-to-play stage, daily brief"), t("sx_r2", "Physio"), t("sx_r2d", "Rehab stages and medical notes"), t("sx_r3", "Player"), t("sx_r3d", "Own check-in and own calendar")))),
        (t("sx_f4e", "Your data"), t("sx_f4h", "Yours to keep, yours to take with you"),
         t("sx_f4p", "The club owns its data. It is never sold and never used for anyone else's purposes, including training AI. Ask and you get a full export in open formats, so you are never locked in."),
         panel(t("sx_exp", "Export"), '<ul class="chips"><li>CSV</li><li>JSON</li><li>%s</li></ul>' % t("sx_exp_all", "Everything, any time"))),
    ]
    qa = lambda q, a: q + '<span class="ans">%s</span>' % a
    qs = [qa(t("sx_q1", "In which country is our data stored?"), t("sx_a1", "In Switzerland, on Infomaniak servers, and the backups too.")),
          qa(t("sx_q2", "Who on the staff can see medical details?"), t("sx_a2", "You decide. Medical detail can be limited to the physio and team doctor, while the head coach still sees the return-to-play stage.")),
          qa(t("sx_q3", "What happens if a laptop is lost?"), t("sx_a3", "Nothing is lost. The data lives on the server, not on the laptop, and is backed up every night.")),
          qa(t("sx_q4", "Can we take our data with us if we leave?"), t("sx_a4", "Yes. You get a full export in open formats, CSV and JSON."))]
    return ("security", tt("sx_title", "Security"),
            hero("security", t("sx_eyebrow", "Security · Swiss hosting"), t("sx_h1", 'Swiss data. <span class="r">Swiss servers.</span>'),
                 t("sx_lead", "Player data is health data. ForeCheck keeps it in Switzerland, encrypted on the way and in the backups, and only in front of the people who need it."), shot)
            + rows(feats) + answers(qs, t("sx_qa_e", "Questions clubs ask"), t("sx_qa_h", "Answered before you ask")))


# ---------------------------------------------------------------- privacy and legal notice (footer link, not in the menu)

def page_legal():
    imprint = ('<p class="addr"><b>Sergio Gaggioni ForeCheck</b><br>%s<br>Tiefenaustrasse 127<br>3004 Bern<br>%s</p>'
               '<p>%s: <a href="mailto:info@fore-check.ch">info@fore-check.ch</a></p><p>%s</p><p>%s</p>') % (
        t('lg_imp_form', 'Sole proprietorship of Sergio Gaggioni'), t('lg_imp_country', 'Switzerland'), t('lg_imp_email', 'Email'), t('lg_imp_reg', 'Not entered in the commercial register. Not registered for VAT.'), t('lg_imp_disc', 'The information on this website is general product information. ForeCheck supports qualified staff. It does not give medical advice, diagnoses or injury predictions.'))
    privacy = "".join([
        '<h3>%s</h3><p>%s</p>' % (t('lg_p1_h', 'Who is responsible'), t('lg_p1', 'Sergio Gaggioni, Sergio Gaggioni ForeCheck, at the address above. For any question about your data, write to info@fore-check.ch.')),
        '<h3>%s</h3><p>%s</p>' % (t('lg_p2_h', 'Visiting this website'), t('lg_p2', 'This website is hosted on GitHub Pages (GitHub Inc., USA). To deliver and protect the site, GitHub processes your IP address and technical data such as browser and time in its server logs. We use no analytics, no advertising and no tracking cookies. Fonts, pictures and videos come from this website itself, so viewing a page sends no data to Google or any other company. Your choice of light or dark mode is saved only in your own browser.')),
        '<h3>%s</h3><p>%s</p>' % (t('lg_p3_h', 'Search engines'), t('lg_p3', 'We use Google Search Console and Bing Webmaster Tools to see how this site appears in search results. They give us only overall search figures and place nothing on your device.')),
        '<h3>%s</h3><p>%s</p>' % (t('lg_p4_h', 'Email'), t('lg_p4', 'When you write to info@fore-check.ch, we use your name, email address and message to answer you. Our email is hosted by Infomaniak in Switzerland. We keep emails as long as the conversation needs, and at most two years after the last message, unless they become part of a contract.')),
        '<h3>%s</h3><p>%s</p>' % (t('lg_p5_h', 'Clubs and staff who use ForeCheck'), t('lg_p5', 'For clubs we keep the contact persons’ names, email addresses and roles, contract and billing data and support requests, to provide the service, send invoices and give support. Bookkeeping records are kept for ten years, as Swiss law requires. For staff who sign in to the app we keep name, email address, role, the password only as a one-way hash, and a sign-in log for security.')),
        '<h3>%s</h3><p>%s</p>' % (t('lg_p6_h', 'Athlete data'), t('lg_p6', 'ForeCheck processes athlete data only on behalf of the club that uses it. The club decides what is collected and is responsible for it, so please contact your club first. If we receive a request about athlete data, we pass it on to the club. ForeCheck stores club data on servers in Switzerland.')),
        '<h3>%s</h3><p>%s</p>' % (t('lg_p7_h', 'Data abroad'), t('lg_p7', 'Data stays in Switzerland, except for the website hosting (GitHub, USA) and optional features that a club can choose to turn on. The list of these providers is available on request.')),
        '<h3>%s</h3><p>%s</p>' % (t('lg_p8_h', 'Your rights'), t('lg_p8', 'You can ask to see, correct or delete your data, object to its use, or receive a copy: write to info@fore-check.ch. You can also complain to the Swiss Federal Data Protection and Information Commissioner (FDPIC, edoeb.admin.ch) or, in the EU, to your national data protection authority.')),
    ])
    return ("legal", tt("lg_title", 'Privacy and legal notice'),
            '<section class="legal"><div class="wrap"><p class="eyebrow">%s</p><h1>%s</h1>'
            '<article><h2>%s</h2>%s<h2>%s</h2>%s<p class="upd">%s</p></article></div></section>' % (
                t('lg_eyebrow', 'Legal'), t('lg_h1', 'Privacy and <span class="r">legal notice.</span>'), t('lg_imp_h', 'Legal notice'), imprint, t('lg_pr_h', 'Privacy notice'), privacy, t('lg_updated', 'Last updated: 10 December 2026')))


# ---------------------------------------------------------------- science

# Every method on science.html. Source text: the manual page "The science behind ForeCheck".
# To add a method, append a dict to METHODS (status "live", "dev" or "part") and its papers to REFS.
# Reference strings stay in English; every DOI was checked against PubMed before it went in.
# Papers without a resolving DOI get (text, None, url) and link to their repository record instead; books get (text, None).
REFS = {
    "daanen2012": ("Daanen HAM, Lamberts RP, Kallen VL, Jin A, Van Meeteren NLU. A systematic review on heart-rate recovery to monitor changes in training status in athletes. Int J Sports Physiol Perform. 2012;7(3):251-260.", "10.1123/ijspp.7.3.251"),
    "aubry2015": ("Aubry A, Hausswirth C, Louis J, Coutts AJ, Buchheit M, Le Meur Y. The development of functional overreaching is associated with a faster heart rate recovery in endurance athletes. PLoS One. 2015.", "10.1371/journal.pone.0139754"),
    "lemeur2016": ("Le Meur Y, Buchheit M, Aubry A, Coutts AJ, Hausswirth C. Assessing overreaching with heart-rate recovery: what is the minimal exercise intensity required? Int J Sports Physiol Perform. 2016.", "10.1123/ijspp.2015-0675"),
    "nightingale2024": ("Nightingale S, Hughes J, De Ste Croix M, Pfeifer C. Practice and match load characteristics of elite men's ice hockey. Int J Strength Cond. 2024;4(1).", None, "https://eprints.glos.ac.uk/14636/"),
    "nightingale2026": ("Nightingale S, Hughes J, De Ste Croix M, Pfeifer C. A framework guide for the selection of external load metrics in ice hockey. Int J Strength Cond. 2026;6(1):1-9.", None, "https://eprints.glos.ac.uk/15875/"),
    "allard2022": ("Allard P, Martinez R, Deguire S, Tremblay J. In-season session training load relative to match load in professional ice hockey. J Strength Cond Res. 2022;36(2):486-492.", "10.1519/JSC.0000000000003490"),
    "bredt2020": ("Bredt SDGT, Chagas MH, Peixoto GH, Menzel HJ, de Andrade AGP. Understanding player load: meanings and limitations. J Hum Kinet. 2020;71:5-9.", "10.2478/hukin-2019-0072"),
    "williams2017": ("Williams S, West S, Cross MJ, Stokes KA. Better way to determine the acute:chronic workload ratio? Br J Sports Med. 2017;51(3):209-210.", "10.1136/bjsports-2016-096589"),
    "murray2017": ("Murray NB, Gabbett TJ, Townshend AD, Blanch P. Calculating acute:chronic workload ratios using exponentially weighted moving averages provides a more sensitive indicator of injury likelihood than rolling averages. Br J Sports Med. 2017;51(9):749-754.", "10.1136/bjsports-2016-097152"),
    "sampson2017": ("Sampson JA, Fullagar HHK, Murray A. Evidence is needed to determine if there is a better way to determine the acute:chronic workload. Br J Sports Med. 2017;51(7):621-622.", "10.1136/bjsports-2016-097085"),
    "lolli2019": ("Lolli L, Batterham AM, Hawkins R, Kelly DM, Strudwick AJ, Thorpe RT, Gregson WA, Atkinson G. Mathematical coupling causes spurious correlation within the conventional acute-to-chronic workload ratio calculations. Br J Sports Med. 2019;53(15):921-922.", "10.1136/bjsports-2017-098110"),
    "tiernan2022": ("Tiernan C, Comyns T, Lyons M, Nevill AM, Warrington G. The association between training load indices and injuries in elite soccer players. J Strength Cond Res. 2022;36(11):3143-3150.", "10.1519/JSC.0000000000003914"),
    "mccall2018": ("McCall A, Dupont G, Ekstrand J. Internal workload and non-contact injury: a one-season study of five teams from the UEFA Elite Club Injury Study. Br J Sports Med. 2018;52(23):1517-1522.", "10.1136/bjsports-2017-098473"),
    "wang2025": ("Wang C, Eliason P, Galarneau JM, Emery CA, Yusuf S, Steele RJ, Kaufman JS, Shrier I. The intention-to-treat effect of changes in planned participation on injury risk in adolescent ice hockey players: a target trial emulation. J Sci Med Sport. 2025;28(2):132-139.", "10.1016/j.jsams.2024.09.007"),
    "impellizzeri2020": ("Impellizzeri FM, Tenan MS, Kempton T, Novak A, Coutts AJ. Acute:chronic workload ratio: conceptual issues and fundamental pitfalls. Int J Sports Physiol Perform. 2020;15(6):907-913.", "10.1123/ijspp.2019-0864"),
    "mclaren2018": ("McLaren SJ, Macpherson TW, Coutts AJ, et al. The relationships between internal and external measures of training load and intensity in team sports: a meta-analysis. Sports Med. 2018;48(3):641-658.", "10.1007/s40279-017-0830-z"),
    "jones2017": ("Jones AM, Vanhatalo A. The 'critical power' concept: applications to sports performance with a focus on intermittent high-intensity exercise. Sports Med. 2017;47(Suppl 1):65-78.", "10.1007/s40279-017-0688-0"),
    "skiba2012": ("Skiba PF, Chidnok W, Vanhatalo A, Jones AM. Modeling the expenditure and reconstitution of work capacity above critical power. Med Sci Sports Exerc. 2012;44(8):1526-1532.", "10.1249/MSS.0b013e3182517a80"),
    "skiba2021": ("Skiba PF, Clarke DC. The W' balance model: mathematical and methodological considerations. Int J Sports Physiol Perform. 2021;16(11):1561-1572.", "10.1123/ijspp.2021-0205"),
    "bartram2018": ("Bartram JC, Thewlis D, Martin DT, Norton KI. Accuracy of W' recovery kinetics in high performance cyclists: modeling intermittent work capacity. Int J Sports Physiol Perform. 2018;13(6):724-728.", "10.1123/ijspp.2017-0034"),
    "welburn2025": ("Welburn AJ, Pugh CF, Bailey SJ, Ferguson RA. W' reconstitution modelling during intermittent exercise performed to task failure. Eur J Appl Physiol. 2025.", "10.1007/s00421-025-05912-0"),
    "montgomery1988": ("Montgomery DL. Physiology of ice hockey. Sports Med. 1988;5(2):99-126.", "10.2165/00007256-198805020-00003"),
    "vighlarsen2020": ("Vigh-Larsen JF, Ermidis G, Rago V, et al. Muscle metabolism and fatigue during simulated ice hockey match-play in elite players. Med Sci Sports Exerc. 2020;52(10):2162-2171.", "10.1249/MSS.0000000000002370"),
    "vighlarsen2022": ("Vigh-Larsen JF, Mohr M. The physiology of ice hockey performance: an update. Scand J Med Sci Sports. 2024;34(1):e14284.", "10.1111/sms.14284"),
    "green1976": ("Green H, Bishop P, Houston M, et al. Time-motion and physiological assessments of ice hockey performance. J Appl Physiol. 1976;40(2):159-163.", "10.1152/jappl.1976.40.2.159"),
    "brocherie2018": ("Brocherie F, Girard O, Millet GP. Updated analysis of changes in locomotor activities across periods in an international ice hockey game. Biol Sport. 2018;35(3):261-267.", "10.5114/biolsport.2018.77826"),
    "weston2011": ("Weston M, Drust B, Gregson W. Intensities of exercise during match-play in FA Premier League referees and players. J Sports Sci. 2011;29(5):527-532.", "10.1080/02640414.2010.543914"),
    "collins2025": ("Collins JJ, Navarro JF, McRobert AP, et al. The physical demands of Major League Soccer match-play with specific reference to high-intensity activity by position, venue and opposition quality. PLoS One. 2025;20(10):e0334460.", "10.1371/journal.pone.0334460"),
    "gualtieri2023": ("Gualtieri A, Rampinini E, Dello Iacono A, Beato M. High-speed running and sprinting in professional adult soccer: current thresholds definition, match demands and training strategies. A systematic review. Front Sports Act Living. 2023;5:1116293.", "10.3389/fspor.2023.1116293"),
    "saw2016": ("Saw AE, Main LC, Gastin PB. Monitoring the athlete training response: subjective self-reported measures trump commonly used objective measures: a systematic review. Br J Sports Med. 2016;50(5):281-291.", "10.1136/bjsports-2015-094758"),
    "buchheit2014": ("Buchheit M. Monitoring training status with HR measures: do all roads lead to Rome? Front Physiol. 2014;5:73.", "10.3389/fphys.2014.00073"),
    "twible2024": ("Twible BD, Ruggiero L, McNeil CJ, Dalton BH. A single bout of on-ice training leads to increased interlimb asymmetry in competitive youth hockey athletes. J Appl Biomech. 2024;40(5):390-398.", "10.1123/jab.2023-0196"),
    "twible2026": ("Twible BD, Ruggiero L, Dalton BH, McNeil CJ. The influence of repeated countermovement jumps on lower-limb function and inter-limb asymmetry in youth ice-hockey athletes. Int J Sports Physiol Perform. 2026;21(10):1115-1123.", "10.1123/ijspp.2025-0287"),
    "lemeur2014": ("Le Meur Y, Louis J, Aubry A, et al. Maximal exercise limitation in functionally overreached triathletes: role of cardiac adrenergic stimulation. J Appl Physiol. 2014;117(3):214-222.", "10.1152/japplphysiol.00191.2014"),
    "akubat2018": ("Akubat I, Barrett S, Sagarra ML, Abt G. The validity of external:internal training load ratios in rested and fatigued soccer players. Sports (Basel). 2018;6(2):44.", "10.3390/sports6020044"),
    "bejder2017": ("Bejder J, Andersen AB, Goetze JP, Aachmann-Andersen NJ, Nordsborg NB. Plasma volume reduction and hematological fluctuations in high-level athletes after an increased training load. Scand J Med Sci Sports. 2017;27(12):1605-1615.", "10.1111/sms.12825"),
    "edwards1993": ("Edwards S. The Heart Rate Monitor Book. Polar Electro; 1993.", None),
    "spiering2003": ("Spiering BA, Wilson MH, Judelson DA, Rundell KW. Evaluation of cardiovascular demands of game play and practice in women's ice hockey. J Strength Cond Res. 2003;17(2):329-333.", "10.1519/1533-4287(2003)017<0329:eocdog>2.0.co;2"),
}

METHODS = [
    dict(id="volume", status="live", cat=("sc_m1c", "Session load"),
         h=("sc_m1h2", "Volume and density"),
         q=("sc_m1q2", "How much did the player do in this session, and how much skating was packed into each minute on the ice?"),
         how=[("sc_m1s1", "Measured by the player's sensor vest: on-ice load (accelerometer load), explosive efforts, high-intensity load, active time on ice, skating strides and skating load."),
              ("sc_x1s2", "Daily volume is Skating Load: the skating strides the vest records, weighted by the player's body mass."),
              ("sc_x1s3", "Density shows how much skating is packed into each minute the player is actually skating, so players with little ice time are not made to look easier."),
              ("sc_x1s4", "Every screen uses the same volume measure, from the session tiles to the load ratio and the weekly plan.")],
         why=[("sc_v2w1", "Skating Load counts only skating strides, and weighs each one by the player's body mass. A heavier player pushing the same stride does more work, and Skating Load reflects that, which is why an ice-hockey framework for choosing load metrics calls it the biologically valid volume measure."),
              ("sc_v2w2", "On-ice load, the alternative, appears in one paper on professional hockey. It is the vest's total accelerometer load with the very smallest movements removed: it adds up every movement in every direction (stride, upper body, shooting, contact) and ignores the player's weight. The framework's criticism is that it mostly repeats that accelerometer total, whose formula is reported inconsistently in the literature, and that it under-counts defencemen, who glide and skate backwards more."),
              ("sc_x1w3", "Density describes how densely work is packed into the time, not how hard each movement was. So it raises no flags and has no load ratio of its own.")],
         lim=("sc_v2l", "Skating Load sees only skating. Off-ice work, such as the bike, is counted through heart-rate load instead, never mixed into skating volume."),
         refs=["nightingale2026", "allard2022", "bredt2020"]),
    dict(id="dropoff", status="live", cat=("sc_m8c", "Games"),
         h=("sc_m8h", "Late-game drop-off"),
         q=("sc_m8q", "Do players keep their skating density and stride force through a game, or do they fade in the later periods?"),
         how=[("sc_m8s1", "Each period is shown as a percentage of the 1st period: 100 % means the same as the 1st period, 90 % means 10 % less."),
              ("sc_m8s3", "The comparison is always with the same players' own 1st period, never with other players or with published values.")],
         why=[("sc_m8w", "A fall in density or in stride force late in a game shows which players keep their skating quality and which fade, in the units ForeCheck already uses for every session.")],
         lim=("sc_m8l", "A drop can also come from the game itself, such as penalties, the score or a changed role, not only from fatigue. ForeCheck shows the drop; it does not claim to know the cause."),
         refs=[]),
    dict(id="zscores", status="live", cat=("sc_m2c", "Every metric"),
         h=("sc_m2h", "Compared with the player's own normal"),
         q=("sc_m2q", "Was today hard or easy for this player, compared with what is normal for him?"),
         how=[("sc_m2s1", "The session is compared with the same player's earlier sessions of the same type: game days with game days, the day before a game with other days before a game."),
              ("sc_m2s2", "The session itself is never part of its own baseline."),
              ("sc_x2s3", "Until there are enough earlier sessions, ForeCheck shows \"insufficient baseline\" instead of a weak comparison."),
              ("sc_x2s4", "Two session scores, volume and intensity, each combine several skating measures. They are shown on an easy scale, from very easy to very hard, with a suggested next step.")],
         why=[("sc_m2w", "A z-score scales each player against himself, so a heavy defenceman and a light forward can be read on the same page."),
              ("sc_x2w2", "The approach follows a published framework for choosing load metrics in ice hockey.")],
         lim=("sc_x2l", "These scores have not been validated against injury or performance, so ForeCheck uses them to describe a session, never to predict one. Early in a season the history is short, so the comparison is less certain."),
         refs=["nightingale2026", "nightingale2024"]),
    dict(id="acwr", status="live", cat=("sc_m3c", "Load over time"),
         h=("sc_m3h", "Acute and chronic load (ACWR)"),
         q=("sc_m3q", "How does recent load compare with what the player is used to?"),
         how=[("sc_x3s1", "Recent load is compared with the load the player is used to, with recent days counting more than older ones."),
              ("sc_x3s2", "It is shown for Skating Load and for heart-rate exertion. Days without a session count as zero load."),
              ("sc_x3s3", "The ratio is a monitoring guide, never an injury threshold.")],
         why=[("sc_m3w1", "EWMA gives recent days more weight than older ones. A plain rolling average treats a session 27 days ago the same as yesterday's. EWMA was proposed for exactly this reason, and in a two-season study of 59 elite Australian football players it was more sensitive than the rolling average to the higher injury risk at very high ratios."),
              ("sc_m3w2", "Other researchers say the evidence for one averaging method is still thin, and that no study has shown that changing the ratio changes injury rates. So ForeCheck uses ACWR only to describe load, and never turns it into an injury prediction or a risk score.")],
         lim=("sc_m3l", "A ratio jumps when chronic load is low, for example after an injury or a break. Read it together with the absolute numbers."),
         refs=["williams2017", "murray2017", "sampson2017", "impellizzeri2020", "nightingale2026"]),
    dict(id="loadjump", status="live", cat=("sc_m3c", "Load over time"),
         h=("sc_m10h", "Load jump: one load flag"),
         q=("sc_m10q", "Has this player's load stayed well above what he is used to for several of the last days?"),
         how=[("sc_m10s1", "A player gets the Load jump flag when his Skating Load ratio or his heart-rate (TRIMP) ratio is above 1.3 on at least 3 of the last 5 days. Both ratios use the exponentially weighted averages described above, over 5 and 20 days."),
              ("sc_m10s2", "A day counts only when the player has at least 20 days of history. Days are counted, not a streak, so one rest day inside a hard block does not clear the flag. A low ratio is never flagged."),
              ("sc_m10s3", "Inside the flag, ForeCheck also shows the player's last 7 days against his own average week of the last 4 weeks, as a + or - %. It helps read the ratio but never raises the flag on its own."),
              ("sc_m10s4", "The 1.3, the 3 days and the 5 days are club settings.")],
         why=[("sc_m10w1", "Comparing the last 7 days with a 4-week total that contains those same 7 days puts the same numbers on both sides of the ratio. That mathematical coupling creates a link that is not in the data, so ForeCheck no longer flags a 7-day jump on its own."),
              ("sc_m10w2", "Exponentially weighted averages are not sums of the same days. In a season of elite football, a rise in the weighted ratio was linked with a higher injury risk a few days later, and the authors judged it possibly more sensitive than the rolling ratio."),
              ("sc_m10w3", "No load ratio predicts an individual injury well. In five elite football teams the ratio was linked with non-contact injuries but predicted them poorly, close to chance. In adolescent ice hockey players, injury risk rose steadily as participation rose against the previous 4 weeks, with no safe sweet spot. So a Load jump is a reason to look at a player and talk to him, not a risk score or a prediction.")],
         lim=("sc_m10l", "The 1.3 and the 3 of 5 days are the club's practical choice, not cut-offs validated in ice hockey. Most of the studies are in football, and the windows differ from study to study."),
         refs=["lolli2019", "impellizzeri2020", "tiernan2022", "mccall2018", "wang2025"]),
    dict(id="fatigue", status="live", cat=("sc_m7c", "Fatigue signs"),
         h=("sc_m7h", "Possible fatigue: a load context plus an independent sign"),
         q=("sc_m7q", "Is there a reason to talk to this player about fatigue, and what exactly is it?"),
         how=[("sc_m7s1", "A player is flagged only when two things are true at the same time. First, a load context: his recent load is clearly above what he is used to, or he has had several very hard sessions in a row against his own normal."),
              ("sc_m7s2", "Second, at least one sign that does not come from that load shows a poor response, measured against his own normal: his wellness check-in, an effort rating that is high for the skating he did, a drop in his session intensity, his left / right skating balance on his latest day, or his heart rate staying lower than usual for the same skating, counted only when a second piece of evidence (his check-in, his effort or a high load just before) confirms it."),
              ("sc_m7s3", "The card says which load context and which sign, in words: \"Possible fatigue · talk to him\". There is no fatigue score and no number."),
              ("sc_m7s4", "A player who sat out team games (a match ban, or left out of the lineup or the game sheet) is never flagged for working hard to make up for them. His card says \"Compensating for missed games\". Only a record counts: a missing vest is not taken as sitting out."),
              ("sc_m7s5", "A smaller shift in skating balance is only a neutral note: check tightness and mobility, ask how he feels. It is labelled as coaching practice, not a tested rule."),
              ("sc_m7s6", "Every threshold is a club setting, a starting point to be checked against the club's own data.")],
         why=[("sc_m7w1", "A systematic review found that athletes' self-reported measures reflected changes in training load more sensitively and consistently than commonly used objective markers. So the wellness check-in can be the independent sign on its own."),
              ("sc_m7w2", "ACWR describes load, but its conceptual and statistical pitfalls are well documented and it does not predict fatigue or injury by itself. ForeCheck uses it only as the context, never as the sign."),
              ("sc_m7w3", "Heart-rate markers can move in different directions depending on the training that came before, so a heart-rate based sign is always read together with the load the player has just done."),
              ("sc_m7w4", "In youth hockey players, one on-ice session increased the difference between the left and right leg, while repeated jumps did not change it in another youth group. The evidence is limited and comes from youth players only, which is why a skating balance shift alone stays a note."),
              ("sc_m7w5", "When athletes are overreached, their heart rate rises less for the same work, at submaximal and maximal efforts, while the effort feels harder, so ratios of external to internal load go up. The same lower heart rate also follows better fitness or a few days of hard training (more blood plasma, back to normal about two days after the load drops). So ForeCheck counts more skating per heart beat as a fatigue sign only with a second piece of evidence, shows it as a question otherwise, and treats a slow rise over weeks as fitness.")],
         lim=("sc_m7l", "Combining a load context with an independent sign is a ForeCheck rule built on these studies, not a validated model, and its thresholds are starting points. Wellness answers depend on honest reporting and are never shown as numbers."),
         refs=["saw2016", "impellizzeri2020", "buchheit2014", "twible2024", "twible2026", "lemeur2014", "akubat2018", "bejder2017"]),
    dict(id="offfeet", status="live", cat=("sc_m4c", "Data quality"),
         h=("sc_m4h", "Vest on, but on the bike"),
         q=("sc_m4q", "Did the player ride the bike with his sensor vest on, and is that distorting his skating numbers?"),
         how=[("sc_m4s0", "ForeCheck automatically detects on-ice and off-ice work, even within the same recording, giving the most accurate and detailed analysis possible according to the latest literature."),
              ("sc_m4s10", "The coach can confirm or undo any decision, and every one is logged.")],
         why=[("sc_m4w2", "Players often wear the vest on the bike so heart rate is recorded. Left in, that bike work would make their skating numbers look wrong.")],
         lim=("sc_m4l2", "Detection works from the vest's own data. When a recording is unclear, ForeCheck asks the coach instead of guessing."),
         refs=[]),
    dict(id="bikeload", status="part", cat=("sc_m5c", "Conditioning"),
         h=("sc_m5h", "Bike load against the player's own threshold"),
         q=("sc_m5q", "How hard was this ride for this player, and how close did it come to what a game asks of him?"),
         how=[("sc_m5s1", "Heart-rate load is valid on the ice and on the bike, so it is the one load measure compared across both. Bike work is never converted into \"ice units\" and never merged with skating into one number."),
              ("sc_m5s2", "On the bike, power is measured and scored against the player's own critical power (CP), his aerobic ceiling, and W′, the fixed amount of work available above it, his sprint reserve."),
              ("sc_x5s3", "CP and W′ come from a standard test on the Wattbike. Until a player is tested, his rides show measured values only."),
              ("sc_x5s4", "Rides can be built around the player's own game demands, and compared with them afterwards.")],
         why=[("sc_m5w1", "Internal load (heart rate, perceived exertion) tracks movement load across team-sport sessions, but how strongly depends on the type of session. There is no fixed exchange rate between bike and skating work."),
              ("sc_m5w2", "A single FTP number squeezes aerobic and anaerobic ability into one. For a power athlete, long blocks set from FTP end up above his real aerobic ceiling and sprints far below what he can produce. Setting long blocks from CP and sprints from W′ fixes both. How fast W′ comes back differs a lot between people, so each player is tested rather than given a population value."),
              ("sc_m5w3", "Ice hockey is played in shifts of about 30 to 80 seconds with long recoveries, about 40 seconds of it effective play. Heart rate climbs toward maximum each shift and averages about 85 % of maximum on the ice, and practices reach less time above 90 % than games.")],
         lim=("sc_m5l", "The W′ model is only as good as each player's own test. ForeCheck does not work out CP from ordinary rides."),
         refs=["mclaren2018", "jones2017", "skiba2012", "skiba2021", "bartram2018", "welburn2025", "montgomery1988", "green1976", "brocherie2018", "spiering2003", "vighlarsen2020", "vighlarsen2022"]),
    dict(id="running", status="live", cat=("sc_m6c", "Conditioning"),
         h=("sc_m6h", "Running and on-feet conditioning"),
         q=("sc_m6q", "How much running did the player do outdoors, how fast, and how hard was it on his heart?"),
         how=[("sc_x6s1", "ForeCheck recognises outdoor running automatically. The skating numbers leave the hockey load and the heart-rate load stays, and the log says why."),
              ("sc_x6s2", "Measured by the vest: distance, top speed, high-speed and sprint distance, accelerations and decelerations, and heart-rate exertion (Edwards TRIMP)."),
              ("sc_x6s3", "Speed and acceleration zones are a club setting."),
              ("sc_m6s6", "The same GPS metrics are the load model for field sports such as football and rugby: distance as volume, metres per minute as intensity, high-speed and sprint distance and accelerations as high-intensity load. Ice hockey keeps its skating model.")],
         why=[("sc_m6w", "The speed zones are the absolute thresholds most used in football research. A systematic review found no international agreement on the exact values, so in ForeCheck they are a club setting, as is the acceleration threshold.")],
         lim=("sc_m6l", "Absolute speed zones treat every player the same. A fast player reaches the sprint zone more easily than a slow one, so compare a player mainly with himself."),
         refs=["weston2011", "collins2025", "gualtieri2023", "edwards1993"]),
    dict(id="recovery", status="live", cat=("sc_m9c", "Heart rate"),
         h=("sc_m9h", "Recovery after shifts"),
         q=("sc_m9q", "How far did his heart rate fall after hard shifts, compared with his own normal?"),
         how=[("sc_m9s1", "ForeCheck finds the moments by itself in the vest's second-by-second data, in games and practices. No standard drill is needed."),
              ("sc_m9s2", "A bout counts only if it lasted 20 to 120 seconds, heart rate peaked at 85 % of the player's max or more, and real rest followed for the next 60 seconds."),
              ("sc_m9s3", "The session value is the median fall in 60 seconds, from each bout's own peak, over at least 8 clean bouts. With fewer, there is no value."),
              ("sc_m9s4", "In games the value is also adjusted for how hard each shift was, using a model fitted only on earlier games. Practices stay raw."),
              ("sc_m9s5", "Each value is compared with the player's own last 10 sessions of the same kind. The cut-offs are club settings.")],
         why=[("sc_m9w", "Heart-rate recovery is widely used to follow training status, but a systematic review found it must be read in context. Two studies in endurance athletes found recovery got faster during functional overreaching, so ForeCheck never calls a faster value fresher.")],
         lim=("sc_m9l", "These studies are in endurance athletes after a standard effort, none in ice hockey between shifts. Rest posture on the bench is not controlled. It is a description for staff, not part of any fatigue flag."),
         refs=["daanen2012", "aubry2015", "lemeur2016"]),
]


def ref_link(ref):
    if ref[1]:
        return ' <a href="https://doi.org/%s" rel="noopener" target="_blank">doi:%s</a>' % (ref[1], ref[1])
    if len(ref) > 2:
        return ' <a href="%s" rel="noopener" target="_blank">%s</a>' % (ref[2], ref[2].split("//")[1].rstrip("/"))
    return ""


def method_card(m, n):
    status = {"live": t("sc_live", "In ForeCheck", cls="tag live"), "dev": t("sc_dev", "In development", cls="tag dev"),
              "part": t("sc_part", "Measured load in ForeCheck · CP scoring in development", cls="tag dev")}[m["status"]]
    steps = "".join("<li>%s</li>" % t(k, v) for k, v in m["how"])
    why = "".join("<p>%s</p>" % t(k, v) for k, v in m["why"])
    refs = ""
    if m["refs"]:
        refs = '<div class="mrefs"><p class="eyebrow">%s</p><ol>%s</ol></div>' % (t("sc_refs", "Research"), "".join(
            '<li>%s%s</li>' % (REFS[r][0], ref_link(REFS[r])) for r in m["refs"]))
    return """<article class="method" id="%s">
  <header><p class="eyebrow">%02d · %s</p>%s</header>
  <h3>%s</h3>
  <p class="mq">%s</p>
  <div class="mgrid">
    <div><p class="eyebrow">%s</p><ol class="steps">%s</ol></div>
    <div class="mwhy"><p class="eyebrow">%s</p>%s<p class="eyebrow">%s</p><p>%s</p></div>
  </div>
  %s
</article>""" % (m["id"], n, t(*m["cat"]), status, t(*m["h"]), t(*m["q"]), t("sc_how2", "How it works"), steps,
                t("sc_why", "Why"), why, t("sc_lim", "Limits, stated openly"), t(*m["lim"]), refs)


def page_science():
    nref = len({r for m in METHODS for r in m["refs"]})
    toc = '<ul class="chips toc">%s</ul>' % "".join('<li><a href="#%s" data-i18n="%s">%s</a></li>' % (m["id"], m["h"][0], tt(m["h"][0], m["h"][1])) for m in METHODS)
    labels = '<ul class="flags lab"><li class="m"><b>%s</b>%s</li><li class="d"><b>%s</b>%s</li><li class="s"><b>%s</b>%s</li></ul>' % (
        t("sc_meas", "Measured"), t("sc_meas_d", "Straight from a device or a test: heart rate, power, strides, a jump height"),
        t("sc_der", "Derived"), t("sc_der_d", "Calculated from measured numbers with a published or documented method: ACWR, z-scores"),
        t("sc_set", "Club setting"), t("sc_set_d", "A choice by your staff, not from research. Shown as such, and changeable"))
    shot = '<figure class="screen secshot"><div class="app">%s%s</div></figure>' % (
        kpis([(t("sc_k1", "Methods explained"), str(len(METHODS)), 1), (t("sc_k2", "Research sources cited"), str(nref), 0),
              (t("sc_k3", "Estimated values"), "0", 0), (t("sc_k4", "Injury-risk scores"), "0", 0)]),
        panel(t("sc_labels", "Every number says what kind it is"), labels))
    principles = [
        (t("sc_p1e", "The rule behind everything"), t("sc_p1h", "ForeCheck never guesses"),
         t("sc_p1p", "When a value is missing, ForeCheck shows it as missing. It never fills the gap with an estimate, and never puts a modelled number in place of a measured one. When a method is a club choice rather than a research finding, it says so."),
         panel(t("sc_p1x", "Where the numbers come from"), '<ul class="chips"><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul>' % (t("sc_s1", "Sensor vest"), t("sc_s2", "Heart rate"), t("sc_s3", "Bike power"), t("sc_s4", "Tests and check-ins")))),
        (t("sc_p2e", "No black box"), t("sc_p2h", "No readiness or injury-risk score"),
         t("sc_p2p", "Research does not support one number that predicts injury. ForeCheck shows what changed, against what, and how sure it is, and the staff decide."),
         panel(t("sc_p2x", "What you see instead"), '<ul class="chips"><li>%s</li><li>%s</li><li>%s</li></ul>' % (t("sc_i1", "What changed"), t("sc_i2", "Against his own normal"), t("sc_i3", "Is the data complete")))),
    ]
    methods = '<section class="methods sheet" id="methods"><div class="wrap"><div class="sec-head"><p class="eyebrow">%s</p><h2>%s</h2>%s</div>%s<p class="more-soon">%s</p></div></section>' % (
        t("sc_me", "Methods"), t("sc_mh", "How each number is made"), toc, "".join(method_card(m, i + 1) for i, m in enumerate(METHODS)),
        t("sc_more", "More methods (heart-rate zones and TRIMP, fitness tests, strength estimates, wellness) are added here as they are documented."))
    return ("science", tt("sc_title", "The science behind it"),
            hero("science", t("sc_eyebrow", "The science behind it"), t("sc_h1", 'Every number. <span class="r">Explained.</span>'),
                 t("sc_lead", "How ForeCheck measures, how it calculates every number it shows, and the research behind each method. Written so you can show it to anyone: coaches, players, medical staff, club management."), shot)
            + rows(principles) + methods)


# ---------------------------------------------------------------- ice hockey

def hk_dropoff_chart(w=720, h=190):
    """Late-game drop-off: each period as % of the same players' own 1st period (team, invented)."""
    vals = [(100, 100), (97, 95), (92, 88)]
    padl, padr, padt, padb = 40, 16, 16, 28
    iw, ih = w - padl - padr, h - padt - padb
    lo, hi = 70, 105
    y = lambda v: padt + ih - (v - lo) / (hi - lo) * ih
    out = ['<svg viewBox="0 0 %d %d" class="chart" role="img">' % (w, h)]
    for g in (70, 80, 90, 100):
        out.append('<line class="grid" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/><text class="ax" x="%d" y="%.1f" text-anchor="end">%d%%</text>' % (padl, w - padr, y(g), y(g), padl - 6, y(g) + 4, g))
    out.append('<line class="band" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/>' % (padl, w - padr, y(100), y(100)))
    gw = iw / 3
    for i, (a, b) in enumerate(vals):
        x0 = padl + i * gw + gw * .2
        bw = gw * .28
        for j, (v, cls) in enumerate(((a, "d1"), (b, "d2"))):
            x = x0 + j * (bw + 6)
            out.append('<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2"/>' % (cls, x, y(v), bw, y(lo) - y(v)))
            out.append('<text class="ax" x="%.1f" y="%.1f" text-anchor="middle">%d%%</text>' % (x + bw / 2, y(v) - 5, v))
        out.append('<text class="ax" x="%.1f" y="%d" text-anchor="middle">P%d</text>' % (padl + i * gw + gw / 2, h - 8, i + 1))
    return "".join(out) + "</svg>"


def hk_acwr_chart(w=720, h=200):
    """Skating Load ACWR over 4 weeks with the 0.8-1.3 monitoring band (team average, invented)."""
    import random
    rnd = random.Random(21)
    days = 28
    padl, padr, padt, padb = 34, 34, 12, 26
    iw, ih = w - padl - padr, h - padt - padb
    a = c = 2000.0
    sl, acwr = [], []
    for d in range(days):
        rest = d % 7 == 6
        game = d % 7 in (2, 5)
        v = 0 if rest else rnd.uniform(2300, 2700) if game else rnd.uniform(1500, 2000)
        if d in (22, 23):
            v *= 1.3
        sl.append(v)
        a += (v - a) * 2 / 6
        c += (v - c) * 2 / 21
        acwr.append(a / c)
    bw = iw / days
    x = lambda i: padl + i * bw + bw / 2
    yb = lambda v: padt + ih - v / 3600 * ih
    ya = lambda r: padt + ih - (r - 0.4) / (1.8 - 0.4) * ih
    out = ['<svg viewBox="0 0 %d %d" class="chart" role="img">' % (w, h)]
    out.append('<rect class="okband" x="%d" y="%.1f" width="%d" height="%.1f"/>' % (padl, ya(1.3), iw, ya(0.8) - ya(1.3)))
    for r in (0.8, 1.3):
        out.append('<line class="band" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/>' % (padl, w - padr, ya(r), ya(r)))
    for i, v in enumerate(sl):
        if v:
            out.append('<rect class="slbar" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2"/>' % (x(i) - bw * .3, yb(v), bw * .6, yb(0) - yb(v)))
    out.append(C.polyline([(x(i), ya(r)) for i, r in enumerate(acwr) if i > 3], "acwr"))
    for i in range(0, days, 7):
        out.append('<text class="ax" x="%.1f" y="%d" text-anchor="middle">%02d/09</text>' % (x(i), h - 6, 1 + i))
    return "".join(out) + "</svg>"


def hk_intensity_table():
    rows_ = [("#27 F", "151", "34 %", "63", "hi"), ("#7 D", "138", "28 %", "47", ""), ("#14 F", "144", "31 %", "52", ""), ("#44 D", "133", "22 %", "38", "lo")]
    head = '<tr><th></th><th data-i18n="hk_th_den">%s</th><th data-i18n="hk_th_hf">%s</th><th data-i18n="hk_th_t">%s</th></tr>' % (tt("hk_th_den", "Density (SL/min)"), tt("hk_th_hf", "High-force strides"), tt("hk_th_t", "Intensity (T)"))
    body = "".join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td class="%s">%s</td></tr>' % (n, d, hf, c, tv) for n, d, hf, tv, c in rows_)
    return '<div class="tblwrap"><table class="tbl">%s%s</table></div>' % (head, body)


def hk_md_week():
    days = [("hk_mon", "Mon", "MD+1", "hk_rec", "Recovery"), ("hk_tue", "Tue", "MD-3", "hk_ice", "Ice + gym"), ("hk_wed", "Wed", "MD-2", "hk_ice2", "Ice"),
            ("hk_thu", "Thu", "MD-1", "hk_act", "Activation"), ("hk_fri", "Fri", "MD", "hk_game", "Game"), ("hk_sat", "Sat", "MD+1", "hk_rec", "Recovery"), ("hk_sun", "Sun", "", "hk_off", "Off")]
    li = "".join('<li class="%s"><b>%s</b><span class="md">%s</span>%s</li>' % ("gd" if md == "MD" else "", tt(k, d), md or "·", t(k2, lab)) for k, d, md, k2, lab in days)
    return '<ul class="mdweek">%s</ul>' % li


def page_hockey():
    shot = screen("Games", t("hk_screen_t", "Games"), t("hk_screen_s", "Last game · each period as % of the same players' own 1st period"),
                  kpis([(t("hk_k1", "Skating Load · per player"), "2 480", 0), (t("hk_k2", "Density (SL/min)"), "142", 0), (t("hk_k3", "High-force strides"), "31 %", 0), (t("hk_k4", "3rd period vs 1st"), "−8 %", 1)])
                  + panel(t("hk_p1", "Late-game drop-off · team · % of own 1st period"), hk_dropoff_chart() + '<div class="legend"><i class="lg d1"></i>%s<i class="lg d2"></i>%s</div>' % (t("hk_lg1", "Density (SL/min)"), t("hk_lg2", "% high-force strides"))))
    drop = panel(t("hk_p2", "3rd period · % of his own 1st period"), '<ul class="flags"><li class="hi"><b>#27 F</b><span class="v">84 %%</span>%s</li><li class="hi"><b>#7 D</b><span class="v">79 %%</span>%s</li><li class="lo"><b>#19 F</b><span class="v">101 %%</span>%s</li></ul>' % (
        t("hk_d1", "Density fades after the 2nd intermission"), t("hk_d2", "Fewer high-force strides late"), t("hk_d3", "Holds his skating to the end")))
    dnp = panel(t("hk_p3", "After the game · played vs did not play"),
                kpis([(t("hk_k5", "Played · Skating Load"), "2 480", 0), (t("hk_k6", "Did not play"), "310", 1)])
                + '<ul class="flags"><li class="lo"><b>#14 F</b><span class="v">0:00</span>%s</li><li class="lo"><b>#44 D</b><span class="v">0:00</span>%s</li></ul>' % (t("hk_n1", "After-game lifting session drafted"), t("hk_n2", "After-game lifting session drafted")))
    bike = panel(t("hk_p4", "Off the ice, vest still on"), '<ul class="flags"><li class="lo"><b>#19 F</b><span class="v">32′</span>%s</li><li class="hi"><b>#5 D</b><span class="v">24′</span>%s</li><li class="lo"><b>#11 F</b><span class="v">41′</span>%s</li></ul>' % (
        t("hk_b1", "Wattbike file matches · confirmed automatically"), t("hk_b2", "Likely off-ice · confirm or deny"), t("hk_b3", "Outdoor run · recognised from steps")))
    feats = [
        (t("hk_f1e", "Skating Load"), t("hk_f1h", "Volume that counts strides, not wobbles"),
         t("hk_f1p2", "Daily volume counts skating strides, weighted by the player's body mass. Shooting, contact and bench movement don't inflate it, and a heavier player gets credit for the work he does."),
         panel(t("hk_p5b", "Skating Load trend · team"), hk_acwr_chart())),
        (t("hk_f2e", "Density (SL/min)"), t("hk_f2h", "How packed each minute on the ice was"),
         t("hk_f2p2", "Shows how much skating went into each minute a player actually skated, against his own normal."),
         real_shot("hk_skaters")),
        (t("hk_f3e", "Late-game drop-off"), t("hk_f3h", "Who fades in the third period"),
         t("hk_f3p", "Games shows every period as a percentage of the same players' own first period, for density and % high-force strides. Both are per minute or per stride, so a period with more or less ice time is still compared fairly."),
         drop),
        (t("hk_f4e", "Played vs did not play"), t("hk_f4h", "The players who sat out don't fall behind"),
         t("hk_f4p", "After a game, ForeCheck sets the load of the players who did not play against those who did and drafts their after-game session, so scratched players and extras keep their conditioning instead of losing a week."),
         dnp),
        (t("hk_f5e", "Off-ice detection"), t("hk_f5h2", "On the ice or off it, recognised automatically"),
         t("hk_f5p2", "ForeCheck automatically detects on-ice and off-ice work, even when both are in the same recording, giving the most accurate and detailed analysis possible according to the latest literature. A bike session after practice never passes as easy skating, and outdoor runs are recognised too."),
         bike),
        (t("hk_f6e", "Match-day tags"), t("hk_f6h", "Every session knows how far it is from the game"),
         t("hk_f6p", "Sessions are tagged by days to the game, from MD-3 to MD+1. A player's MD-1 practice is compared with his other MD-1 practices, never with a game, so “harder than normal” really means harder than his normal for that day."),
         panel(t("hk_p7", "Game week · match-day tags"), hk_md_week())),
    ]
    ids = ["volume", "dropoff", "zscores", "acwr", "offfeet", "running"]
    hs = {m["id"]: m["h"] for m in METHODS}
    sci = '<section class="sheet"><div class="wrap"><div class="sec-head"><p class="eyebrow">%s</p><h2>%s</h2><p class="lead">%s</p></div><ul class="chips toc">%s</ul></div></section>' % (
        t("hk_se", "The science behind it"), t("hk_sh", "Every hockey number has a source"),
        t("hk_sl2", "Each method is on the Science page: what is measured, the research behind it, and its limits."),
        "".join('<li><a href="science.html#%s" data-i18n="%s">%s</a></li>' % (i, hs[i][0], tt(hs[i][0], hs[i][1])) for i in ids))
    qs = [t("hk_q1", "Who faded in the third period last night?"), t("hk_q2", "Was today's MD-1 practice denser than this player's normal?"),
          t("hk_q3", "Which players who sat out need a top-up today?"), t("hk_q4", "Was that low skating load really a bike session in the vest?")]
    return ("hockey", tt("hk_title", "Ice hockey"),
            hero("hockey", t("hk_eyebrow", "Ice hockey · Games"), t("hk_h1", 'Built on the ice <span class="r">first.</span>'),
                 t("hk_lead", "ForeCheck was built with hockey staff on real season data. Every metric was chosen for skating, shifts and the game calendar, and every one is backed by ice-hockey research."), shot)
            + rows(feats) + sci + answers(qs))


def rpe_card():
    rows_ = [("#7 D", 6, 7, ""), ("#11 F", 9, 6, "hi"), ("#21 F", 5, 5, ""), ("#27 F", 7, 7, "")]
    head = '<tr><th></th><th data-i18n="th_felt">%s</th><th data-i18n="th_meas">%s</th></tr>' % (tt("th_felt", "Felt (RPE)"), tt("th_meas", "Measured (0-10)"))
    body = "".join('<tr><td><b>%s</b></td><td class="%s">%d</td><td>%d</td></tr>' % (a, c, b, d) for a, b, d, c in rows_)
    return '<div class="tblwrap"><table class="tbl">%s%s</table></div>' % (head, body)


# ---------------------------------------------------------------- write

def write(builder):
    global _dict
    _dict = {}
    pid, title, body = builder()
    head = header(pid)
    foot = footer(pid)
    html = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
%s
<link rel="icon" type="image/png" sizes="192x192" href="favicon.png">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="favicon.png">
<meta name="color-scheme" content="dark light">
<script src="assets/mode.js"></script>
<link rel="stylesheet" href="assets/fonts/fonts.css">
<link rel="stylesheet" href="assets/site.css">
<link rel="stylesheet" href="assets/pages.css">
<link rel="stylesheet" href="assets/theme.css">
<link rel="stylesheet" href="assets/light.css">
</head>
<body class="page-%s">
%s
<main>
%s
</main>
%s
<script src="assets/i18n.js"></script>
<script src="assets/bg.js"></script>
</body>
</html>
""" % (seo.head(pid), pid, head, body, foot)
    html = html.replace('class="chart" role="img">', 'class="chart" role="img" aria-label="ForeCheck %s: example chart with invented demo data">' % title.replace("&amp;", "and"))
    open(os.path.join(ROOT, pid + ".html"), "w", encoding="utf-8").write(html)
    langs.write_copies(pid, html, _dict)
    return pid, len(_dict)


if __name__ == "__main__":
    allen = {}
    for b in (page_hockey, page_load, page_conditioning, page_calendar, page_strength, page_rehab, page_players, page_security, page_science, page_legal):
        print(*write(b))
        allen.update({k: v["en"] for k, v in _dict.items()})
    missing = {k: v for k, v in allen.items() if not all(l in TR.get(k, {}) for l in ("de", "fr", "it"))}
    json.dump(missing, open(os.path.join(ROOT, "build", "untranslated.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("untranslated:", len(missing))
