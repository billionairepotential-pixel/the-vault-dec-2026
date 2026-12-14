#!/usr/bin/env python3
"""Build The Vault from its sources.

Sources (edit these):
  ydk/<slug>.ydk            each deck's card list (the final word on what is in a deck)
  content/decks.json        chapters, deck names, labels, taglines, best opening hands
  content/analysis.json     collection report: ratings, verdicts, hand-odds roles
  content/notes.json        deck notes from the reference guides
  data/cards.json           card text shown in the decklist viewer
  data/guides.json          visual-guide slides and card positions
  build/template.html       the page itself (layout, styles, scripts)

Generated (do not edit by hand):
  index.html                the live page, with all data built in
  content/decklists.json    decklists rebuilt from the .ydk files
  web/                      smaller copies of art/ and cards/ that the live site loads
  dist/                    offline copies (with --dist)

What the build does:
  * reads every .ydk file and rebuilds that deck's list; when a list changes, the
    deck's "updated" date is set to today
  * fills in card text for cards new to a deck (copied from another deck that runs the
    card, or imported from YGOPRODeck and flagged for checking against Konami's database)
  * recalculates card counts, the Extra Deck breakdown, exact hand odds and the hand test,
    then the overall scores, letter tiers and the ranking (see "scoring model" below)
  * checks the result and prints anything that needs a human look

Usage:  python build/build.py [--dist DIR] [--offline-ok]
"""
import argparse, base64, datetime, hashlib, io, json, os, re, struct, sys, urllib.parse, urllib.request, zipfile
from math import comb

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
TODAY = datetime.datetime.now(datetime.timezone.utc).astimezone().date().isoformat()

warnings, errors, changes = [], [], []
def warn(m): warnings.append(m)
def error(m): errors.append(m)

def load(path):
    with open(P(path), encoding="utf8") as f: return json.load(f)
def save(path, obj, indent=2):
    if indent is None:   # compact, like the site's own data files
        text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    else:
        text = json.dumps(obj, ensure_ascii=False, indent=indent) + "\n"
    old = open(P(path), encoding="utf8").read() if os.path.exists(P(path)) else None
    if old != text:
        with open(P(path), "w", encoding="utf8", newline="\n") as f: f.write(text)
        return True
    return False

# ---------------------------------------------------------------- .ydk handling
def parse_ydk(text):
    out, sec = {"main": [], "extra": [], "side": []}, None
    for line in text.splitlines():
        line = line.strip()
        if line in ("#main", "#extra"): sec = line[1:]; continue
        if line == "!side": sec = "side"; continue
        if not line or line.startswith("#") or sec is None: continue
        if not line.isdigit(): error(f"unreadable line in .ydk: {line!r}"); continue
        out[sec].append(str(int(line)))
    return out

def ydke(p):
    enc = lambda a: base64.b64encode(b"".join(struct.pack("<I", int(x)) for x in a)).decode()
    return "ydke://" + enc(p["main"]) + "!" + enc(p["extra"]) + "!" + enc(p["side"]) + "!"

# ---------------------------------------------------------------- card lookups (YGOPRODeck fallback)
API = "https://db.ygoprodeck.com/api/v7/cardinfo.php?misc=yes&"
_api_cache = {}
def api_card(**q):
    key = json.dumps(q, sort_keys=True)
    if key not in _api_cache:
        url = API + urllib.parse.urlencode(q)
        req = urllib.request.Request(url, headers={"User-Agent": "the-vault-build"})
        with urllib.request.urlopen(req, timeout=30) as r:
            _api_cache[key] = json.load(r)["data"][0]
    return _api_cache[key]

def list_type(c):
    """YGOPRODeck card -> the type label the decklist uses (e.g. 'Quick-Play Spell', 'Synchro Tuner')."""
    t = c["type"]
    if t == "Spell Card": return c["race"] + " Spell"
    if t == "Trap Card": return c["race"] + " Trap"
    m = {"Effect Monster": "Effect", "Flip Effect Monster": "Effect", "Spirit Monster": "Effect",
         "Union Effect Monster": "Effect", "Gemini Monster": "Effect", "Toon Monster": "Effect",
         "Tuner Monster": "Tuner", "Normal Tuner Monster": "Tuner", "Flip Tuner Effect Monster": "Tuner",
         "Normal Monster": "Normal", "Ritual Monster": "Ritual", "Ritual Effect Monster": "Ritual Effect",
         "Pendulum Effect Monster": "Pendulum Effect", "Pendulum Normal Monster": "Pendulum Normal",
         "Pendulum Tuner Effect Monster": "Pendulum Effect", "Pendulum Effect Ritual Monster": "Pendulum Effect Ritual",
         "Fusion Monster": "Fusion", "Pendulum Effect Fusion Monster": "Fusion",
         "Synchro Monster": "Synchro", "Synchro Tuner Monster": "Synchro Tuner", "Synchro Pendulum Effect Monster": "Synchro",
         "XYZ Monster": "Xyz", "XYZ Pendulum Effect Monster": "Xyz", "Link Monster": "Link"}
    return m.get(t, t.replace(" Monster", ""))

def section_of(t):
    if t.endswith(" Spell"): return "spells"
    if t.endswith(" Trap"): return "traps"
    if t.split()[0] in ("Fusion", "Synchro", "Xyz", "Link"): return "extra"
    return "monsters"

def card_entry_from_api(c):
    """A basic viewer entry for a card that no deck in the collection had before."""
    t = list_type(c)
    frame = c.get("frameType", "effect").replace("_pendulum", "")
    chips = [t]
    if "attribute" in c:
        chips += [c["attribute"], c["race"]]
        if frame == "link": chips += [f"Link-{c.get('linkval')}", f"ATK {c.get('atk')}"]
        else:
            chips += [("Rank " if frame == "xyz" else "Level ") + str(c.get("level")), f"ATK {c.get('atk')} / DEF {c.get('def')}"]
        if c.get("linkmarkers"): chips.append("Arrows: " + ", ".join(c["linkmarkers"]))
        if "scale" in c: chips.append(f"Pendulum Scale {c['scale']}")
    ban = (c.get("banlist_info") or {}).get("ban_tcg")
    misc = (c.get("misc_info") or [{}])[0]
    paras = lambda s: [{"t": x.strip()} for x in re.split(r"\r?\n", s or "") if x.strip()]
    mat, desc = "", c.get("monster_desc") or c.get("desc", "")
    if section_of(t) == "extra":
        first, _, rest = desc.partition("\n"); mat, desc = first.strip(), rest
    fx = ([{"l": "Pendulum Effect", "x": paras(c.get("pend_desc"))}, {"l": "Monster Effect", "x": paras(desc)}]
          if c.get("pend_desc") else [{"l": "", "x": paras(desc)}])
    return {"f": frame, "chips": chips, "pw": str(c["id"]), "rel": misc.get("tcg_date", ""),
            "fl": ban or "Unlimited", "ocg": "", "mat": mat, "fx": fx, "src": "ygoprodeck",
            "n": [{"l": "Source", "h": "<ul>\n<li>Card text imported automatically from YGOPRODeck. Check it against Konami's official card database.</li>\n</ul>"}]}

# ---------------------------------------------------------------- hand odds and hand test (exact, hypergeometric)
# Cards that do nothing in a going-first opening hand (they need an opponent's board or a Battle Phase).
# The hand test ignores them when it judges a going-first hand. Add a card here if it is dead going first.
DEAD_GOING_FIRST = {"Evenly Matched", "Harpie's Feather Duster", "Lightning Storm", "Raigeki", "Dark Ruler No More",
                    "Gameciel, the Sea Turtle Kaiju", "Dogoran, the Mad Flame Kaiju", "Gadarla, the Mystery Dust Kaiju",
                    "Interrupted Kaiju Slumber", "The Winged Dragon of Ra - Sphere Mode", "Mulcharmy Purulia",
                    "Alpha, the Master of Beasts", "Gordian Slicer", "Enemy Controller", "Lava Golem"}
OPP_DECK, OPP_HAND_TRAPS = 40, 12      # the opponent the hand test plays against: 12 hand traps in 40 cards, 5-card hand

def odds(decklist, roles, deck_name):
    """Exact opening-hand odds and the hand test, over every possible hand.

    Line value of a hand = starters + half the engine pieces (two pieces make one start).
      going first (5 cards, cards in DEAD_GOING_FIRST ignored):
        thru1   plays through one hand trap: line value 1.5 or more
        surv5   builds its full board against the opponent's hand traps: line value 1 plays through
                none, 1.5 through one, 2 through two, 2.5 through three or more
        play1i5 / play2i5   a play plus at least one / two interaction cards that work going first
      going second (6 cards):
        strong6 a play, at least one breaker and two or more interaction cards (breakers count as interaction)
        play2i6 a play plus two or more interaction cards (breakers count as interaction)
    """
    q = {}
    for g in ("monsters", "spells", "traps"):
        for c in decklist[g]: q[c["n"]] = q.get(c["n"], 0) + c["q"]
    N = sum(q.values())
    st, pc, it, br = set(roles["starters"]), set(roles["pieces"]), set(roles["interaction"]), set(roles.get("breakers", []))
    for name in sorted((st | pc | it | br) - set(q)):
        warn(f"{deck_name}: the hand-odds role lists still name {name}, which is no longer in the Main Deck")
    # each card's roles: starter, piece, interaction (role list), interaction for the hand test (role list or breaker), breaker, dead going first
    groups = {}
    for name, n in q.items():
        sig = (name in st, name in pc, name in it, name in it or name in br, name in br, name in DEAD_GOING_FIRST)
        groups[sig] = groups.get(sig, 0) + n
    sigs = list(groups)
    C = lambda n, k: comb(n, k) if 0 <= k <= n else 0
    def hands(size):
        """yield (ways, counts) for every hand, where counts sums each role over the hand"""
        out = []
        def rec(i, left, w, tot, tot1):
            if i == len(sigs):
                if left == 0: out.append((w, tot, tot1))
                return
            g = sigs[i]
            for k in range(left + 1):
                ww = C(groups[g], k)
                if not ww: continue
                live = 0 if g[5] else k                    # copies that count going first
                rec(i + 1, left - k, w * ww,
                    tuple(t + k * f for t, f in zip(tot, g[:5])), tuple(t + live * f for t, f in zip(tot1, g[:5])))
        rec(0, size, 1, (0,) * 5, (0,) * 5)
        return out
    pct = lambda x, size: round(x / C(N, size) * 100, 1)
    opp = [C(OPP_HAND_TRAPS, h) * C(OPP_DECK - OPP_HAND_TRAPS, 5 - h) / C(OPP_DECK, 5) for h in range(6)]
    def through(L):          # chance the line value L builds the full board against the opponent's hand traps
        need = lambda h: 1 if h == 0 else 1.5 if h == 1 else 2 if h == 2 else 2.5
        return sum(p for h, p in enumerate(opp) if L >= need(h))
    h5, h6 = hands(5), hands(6)
    r = dict(brick5=0, starter5=0, ideal5=0, thru1=0, surv5=0, play1i5=0, play2i5=0,
             int6=0, int6x2=0, breaker6=0, strong6=0, play2i6=0)
    for w, (s, e, x, xi, b), (s1, e1, _, x1, _b) in h5:
        r["brick5"] += w * (not (s >= 1 or e >= 2)); r["starter5"] += w * (s >= 1)
        r["ideal5"] += w * ((s >= 1 or e >= 2) and x >= 1)
        L = s1 + e1 / 2
        r["thru1"] += w * (L >= 1.5); r["surv5"] += w * through(L)
        r["play1i5"] += w * (L >= 1 and x1 >= 1); r["play2i5"] += w * (L >= 1 and x1 >= 2)
    for w, (s, e, x, xi, b), _ in h6:
        r["int6"] += w * (x >= 1); r["int6x2"] += w * (x >= 2); r["breaker6"] += w * (b >= 1)
        r["strong6"] += w * (s + e / 2 >= 1 and b >= 1 and xi >= 2)
        r["play2i6"] += w * (s + e / 2 >= 1 and xi >= 2)
    out = {"S": sum(q.get(n, 0) for n in roles["starters"]), "E": sum(q.get(n, 0) for n in roles["pieces"]),
           "I": sum(q.get(n, 0) for n in roles["interaction"]), "B": sum(q.get(n, 0) for n in br)}
    out.update({k: pct(v, 6 if k in ("int6", "int6x2", "breaker6", "strong6", "play2i6") else 5) for k, v in r.items()})
    out.update({"starters": roles["starters"], "pieces": roles["pieces"], "interaction": roles["interaction"],
                "breakers": sorted(br)})
    return out

# ---------------------------------------------------------------- scoring model
# Overall score, in four steps (settings live in content/analysis.json under "model"):
#  1. Going first, going second and interaction blend the written rating (g1, g2, int in analysis.json) 50/50
#     (the written int rating covers only board and engine interaction; the hand test covers interaction in hand)
#     with a hand-test anchor on a fixed scale:
#       g1  from surv5 (50% -> 5.5, 100% -> 9.5)
#       g2  from strong6 (20% -> 5.5, 75% -> 9.5)
#       int half going first: play1i5 (50% -> 5.5, 100% -> 9.5) and play2i5 (10% -> 5.5, 80% -> 9.5), equally;
#           half going second: play2i6 (50% -> 5.5, 95% -> 9.5)
#  2. Every category is put on the same spread: (rating - reference average) / reference spread, using the
#     reference values frozen in model.reference, so one deck's score never depends on the other decks.
#  3. The weighted sum of those, with turn versatility (the weaker of going first and going second) mixed in.
#  4. Shown on the familiar scale: center + spread x result (tiers on the page use that scale).
def anchor(v, lo_pct, hi_pct):
    return round(min(10.0, max(1.0, 5.5 + (v - lo_pct) * 4 / (hi_pct - lo_pct))), 2)

ANCHORED = ("g1", "g2", "int")
def hand_test_ratings(o):
    return {"g1": anchor(o["surv5"], 50, 100), "g2": anchor(o["strong6"], 20, 75),
            "int": round(0.25 * anchor(o["play1i5"], 50, 100) + 0.25 * anchor(o["play2i5"], 10, 80)
                         + 0.5 * anchor(o["play2i6"], 50, 95), 2)}

def score_deck(a, o, model):
    test = hand_test_ratings(o)
    for k in ANCHORED:               # written rating kept as <k>j, hand-test rating as <k>a, the blend replaces <k>
        a[k + "j"], a[k + "a"] = a[k], test[k]
        a[k] = round((a[k + "j"] + test[k]) / 2, 2)
    w, ref, v = model["weights"], model["reference"], model["versatility"]
    z = {k: (a[k] - ref[k][0]) / ref[k][1] for k in w}
    raw = (1 - v) * sum(w[k] * z[k] for k in w) + v * min(z["g1"], z["g2"])
    return round(model["center"] + model["spread"] * raw, 2)

def letter_tier(overall):          # same cut-offs as the hand-set grades used before December 2026
    return "A" if overall >= 7.7 else "B+" if overall >= 7.5 else "B" if overall >= 6.6 else "C"

def breakdown(dl):
    n = lambda g: sum(c["q"] for c in dl[g])
    pl = lambda k, w: f"{k} {w}" + ("" if k == 1 else "s")
    order, cnt = [], {}
    for c in dl["extra"]:
        t = "Synchro" if c["t"] == "Synchro Tuner" else c["t"]
        if t not in cnt: order.append(t); cnt[t] = 0
        cnt[t] += c["q"]
    order.sort(key=lambda t: -cnt[t])          # largest first; ties keep Extra Deck order
    return (f"{pl(n('monsters'), 'Monster')} · {pl(n('spells'), 'Spell')} · {pl(n('traps'), 'Trap')}  /  "
            + " · ".join(f"{cnt[t]} {t}" for t in order))

# ---------------------------------------------------------------- factoids (collection-wide counts)
# The 25 monster Types printed on TCG cards (Creator God is OCG-only, so it isn't listed).
MONSTER_TYPES = ["Aqua", "Beast", "Beast-Warrior", "Cyberse", "Dinosaur", "Divine-Beast", "Dragon", "Fairy", "Fiend",
                 "Fish", "Illusion", "Insect", "Machine", "Plant", "Psychic", "Pyro", "Reptile", "Rock", "Sea Serpent",
                 "Spellcaster", "Thunder", "Warrior", "Winged Beast", "Wyrm", "Zombie"]
SUMMON_METHODS = ["Fusion", "Ritual", "Synchro", "Xyz", "Pendulum", "Link"]
# Common hand-trap staples. Cards at 0 copies still show on the page as "not in the collection".
HAND_TRAPS = ["Ash Blossom & Joyous Spring", "Infinite Impermanence", "Effect Veiler", "Ghost Ogre & Snow Rabbit",
              "Nibiru, the Primal Being", "Droll & Lock Bird", "Mulcharmy Fuwalos", "Mulcharmy Purulia",
              "Ghost Belle & Haunted Mansion", "Ghost Mourner & Moonlit Chill", "Ghost Sister & Spooky Dogwood",
              "D.D. Crow", "PSY-Framegear Gamma", "Dimension Shifter", "Artifact Lancea"]

def factoids(slugs, decklists, cards):
    types = {t: {} for t in MONSTER_TYPES}
    methods = {m: {"decks": {}, "cards": set()} for m in SUMMON_METHODS}
    traps = {n: {} for n in HAND_TRAPS}
    lead, ht_by_deck = [], {}
    for slug in slugs:
        dl, cd, per = decklists[slug], cards.get(slug, {}), {}
        for g in ("monsters", "extra"):
            for c in dl[g]:
                chips = cd.get(c["n"], {}).get("chips", [])
                ty = chips[2] if len(chips) > 2 else None
                if ty not in types:
                    warn(f"factoids: no monster Type found for {c['n']} ({slug}); it isn't counted in the Type totals"); continue
                types[ty][slug] = types[ty].get(slug, 0) + c["q"]; per[ty] = per.get(ty, 0) + c["q"]
                kinds = set(c["t"].replace("Synchro Tuner", "Synchro").split())
                if any("Pendulum Scale" in x for x in chips): kinds.add("Pendulum")
                for m in SUMMON_METHODS:
                    if m in kinds:
                        methods[m]["decks"][slug] = methods[m]["decks"].get(slug, 0) + c["q"]; methods[m]["cards"].add(c["n"])
        for g in ("monsters", "spells", "traps"):
            for c in dl[g]:
                if c["n"] in traps:
                    traps[c["n"]][slug] = traps[c["n"]].get(slug, 0) + c["q"]; ht_by_deck[slug] = ht_by_deck.get(slug, 0) + c["q"]
        ranked = sorted(per.items(), key=lambda kv: (-kv[1], MONSTER_TYPES.index(kv[0])))
        lead.append({"slug": slug, "monsters": sum(per.values()), "types": len(per), "ranked": [list(x) for x in ranked]})
    pairs = lambda d: [[s, d[s]] for s in slugs if d.get(s)]
    return {"types": [{"t": t, "q": sum(types[t].values()), "decks": pairs(types[t])} for t in MONSTER_TYPES],
            "lead": lead,
            "methods": [{"m": m, "q": sum(methods[m]["decks"].values()), "cards": len(methods[m]["cards"]), "decks": pairs(methods[m]["decks"])} for m in SUMMON_METHODS],
            "handTraps": [{"n": n, "q": sum(traps[n].values()), "decks": pairs(traps[n]),
                           "kind": next((c["t"] for s in slugs for g in decklists[s].values() for c in g if c["n"] == n), "")} for n in HAND_TRAPS],
            "handTrapsByDeck": [[s, ht_by_deck.get(s, 0)] for s in slugs]}

def playstyles(slugs):
    """content/playstyles.json: playstyle definitions and each deck's main (and optional second) playstyle."""
    if not os.path.exists(P("content/playstyles.json")): return None
    ps = load("content/playstyles.json")
    ids = {s["id"] for s in ps["styles"]}
    for slug in slugs:
        a = ps["decks"].get(slug)
        if not a: warn(f"playstyles: {slug} has no playstyle in content/playstyles.json, so it isn't in the Decks by playstyle section")
        elif a["style"] not in ids or a.get("also", a["style"]) not in ids:
            error(f"playstyles: {slug} names an unknown playstyle ({a['style']}/{a.get('also')}); use one of {', '.join(sorted(ids))}")
    for slug in ps["decks"]:
        if slug not in slugs: warn(f"playstyles: content/playstyles.json lists {slug}, which isn't a deck on the site")
    return ps

def eras(slugs):
    """content/eras.json: anime eras with the decks tied to them, and decks by archetype debut date."""
    if not os.path.exists(P("content/eras.json")): return None
    e = load("content/eras.json")
    ids = {x["id"] for x in e["eras"]}
    for slug, a in e["decks"].items():
        if slug not in slugs: warn(f"eras: content/eras.json lists {slug}, which isn't a deck on the site")
        elif a["era"] not in ids: error(f"eras: {slug} names an unknown era ({a['era']}); use one of {', '.join(sorted(ids))}")
    rel = e["release"]
    for slug in slugs:
        if slug not in rel["decks"] and slug not in rel.get("skip", {}):
            warn(f"eras: {slug} has no archetype debut date in content/eras.json, so it isn't in the release timeline")
    for slug, arcs in rel["decks"].items():
        for a in arcs:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.get("date", "")): error(f"eras: {slug}: {a.get('a')} needs a date as YYYY-MM-DD")
    return e

# ---------------------------------------------------------------- main build
def build(allow_offline):
    decks = load("content/decks.json"); analysis = load("content/analysis.json")
    notes = load("content/notes.json"); decklists = load("content/decklists.json")
    aliases = load("content/passcode-aliases.json"); cards = load("data/cards.json")
    guide_rects = load("data/guides.json")["rects"]

    known = {}                                   # passcode -> (name, list type) for every card already in the collection
    for slug, dl in decklists.items():
        for g in dl.values():
            for c in g:
                pw = cards.get(slug, {}).get(c["n"], {}).get("pw")
                if pw: known[pw] = (c["n"], c["t"])
    for pw, a in aliases.items():
        if "type" in a or a["name"] in {v[0] for v in known.values()}:
            known.setdefault(pw, (a["name"], a.get("type") or next(v[1] for v in known.values() if v[0] == a["name"])))

    def resolve(pw):
        if pw in known: return known[pw]
        try:
            c = api_card(id=pw)
        except Exception as e:
            (warn if allow_offline else error)(f"passcode {pw} is unknown and YGOPRODeck could not be reached ({e})")
            return None
        name, t = c["name"], list_type(c)
        aliases[pw] = {"name": name, "type": t}
        if str(c["id"]) != pw: aliases[pw]["note"] = "alternate-artwork passcode"
        known[pw] = (name, t)
        return known[pw]

    slugs = [d["slug"] for col in decks["collections"] for d in col["decks"]]
    # Guest chapter (content/decks.json "guests"): decks shown on their own page, outside the collection.
    # They get decklists, card text and .ydk downloads, but no scores, hand odds, factoids or visual guides.
    guest = decks.get("guests")
    guest_slugs = [d["slug"] for d in guest["decks"]] if guest else []
    for s in guest_slugs:
        if s in slugs: error(f"{s}: used both in the collection and in the guest chapter")
    all_slugs = slugs + guest_slugs
    for f in sorted(os.listdir(P("ydk"))):
        if f.endswith(".ydk") and f[:-4] not in all_slugs:
            warn(f"ydk/{f} doesn't match any deck in content/decks.json, so it isn't on the site (check the file name)")
    all_entries = {}                              # card name -> viewer entry from any deck (for reuse)
    for slug in cards:
        for name, e in cards[slug].items(): all_entries.setdefault(name, e)

    ydk_out = {}
    for col in decks["collections"] + ([guest] if guest else []):
        is_guest = col is guest
        for deck in col["decks"]:
            slug = deck["slug"]
            path = P("ydk", slug + ".ydk")
            if not os.path.exists(path): error(f"{slug}: ydk/{slug}.ydk is missing"); continue
            text = open(path, encoding="utf8").read().replace("\r\n", "\n")
            p = parse_ydk(text)
            ydk_out[slug] = {"ydk": text, "ydke": ydke(p)}

            want = {}                               # (section, name) -> copies, from the .ydk
            types = {}
            for sec in ("main", "extra"):
                for pw in p[sec]:
                    r = resolve(pw)
                    if not r: continue
                    name, t = r
                    s = section_of(t) if sec == "main" else "extra"
                    if sec == "main" and s == "extra": error(f"{slug}: {name} is an Extra Deck card listed under #main")
                    if sec == "extra" and section_of(t) != "extra": error(f"{slug}: {name} is a Main Deck card listed under #extra")
                    want[(s, name)] = want.get((s, name), 0) + 1; types[name] = t
            old = decklists.get(slug, {"monsters": [], "spells": [], "traps": [], "extra": []})
            have = {(g, c["n"]): c["q"] for g in old for c in old[g]}
            if want and want != have:
                new = {g: [] for g in ("monsters", "spells", "traps", "extra")}
                for g in new:                       # keep the existing order, update copies, drop removed cards
                    for c in old.get(g, []):
                        k = (g, c["n"])
                        if want.get(k): new[g].append({"q": want[k], "n": c["n"], "t": c["t"]})
                for (g, name), q in want.items():   # new cards go at the end of their section
                    if (g, name) not in have: new[g].append({"q": q, "n": name, "t": types[name]})
                added = sorted(n for (g, n) in want if (g, n) not in have)
                removed = sorted(n for (g, n) in have if (g, n) not in want)
                recount = sorted(n for k, n in [(k, k[1]) for k in want] if k in have and have[k] != want[k])
                changes.append(f"{deck['name']}: list rebuilt from ydk/{slug}.ydk"
                               + (f"; added {', '.join(added)}" if added else "")
                               + (f"; removed {', '.join(removed)}" if removed else "")
                               + (f"; new copy counts for {', '.join(recount)}" if recount else ""))
                decklists[slug] = new
                deck["updated"] = TODAY

            dl = decklists[slug]
            # card text for the viewer: keep in step with the list
            names = [c["n"] for g in dl.values() for c in g]
            cd = cards.setdefault(slug, {})
            for name in list(cd):
                if name not in names: del cd[name]
            for name in names:
                if name in cd: continue
                if name in all_entries:
                    e = json.loads(json.dumps(all_entries[name]))
                    e["n"] = [n for n in e.get("n", []) if n.get("l") == "All decks"]
                    cd[name] = e
                else:
                    try:
                        cd[name] = card_entry_from_api(api_card(name=name))
                        warn(f"{deck['name']}: card text for {name} was imported from YGOPRODeck; check it against Konami's database")
                    except Exception as ex:
                        warn(f"{deck['name']}: no card text for {name} ({ex}); its entry in the decklist viewer will be empty")
                    all_entries.setdefault(name, cd.get(name))
            cards[slug] = {n: cd[n] for n in names if n in cd}   # same order as the list

            # checks
            main = sum(c["q"] for g in ("monsters", "spells", "traps") for c in dl[g]); extra = sum(c["q"] for c in dl["extra"])
            if not 40 <= main <= 60: error(f"{deck['name']}: Main Deck has {main} cards (must be 40-60)")
            if extra > 15: error(f"{deck['name']}: Extra Deck has {extra} cards (max 15)")
            if len(p["side"]) > 15: error(f"{deck['name']}: Side Deck has {len(p['side'])} cards (max 15)")
            per = {}
            for g in dl.values():
                for c in g: per[c["n"]] = per.get(c["n"], 0) + c["q"]
            limit = {"Forbidden": 0, "Limited": 1, "Semi-Limited": 2}
            for name, n in per.items():
                if n > 3: error(f"{deck['name']}: {n} copies of {name} (max 3)")
                fl = cards[slug].get(name, {}).get("fl", "Unlimited")
                if n > limit.get(fl, 3):
                    warn(f"{deck['name']}: runs {n}× {name}, which is {fl} in the TCG (per the card text file; confirm against the current Forbidden & Limited List)")
            kc = {}
            for k in deck.get("keyCards", []): kc[k] = kc.get(k, 0) + 1
            eb = deck.get("endBoard")
            if not eb: warn(f"{deck['name']}: no ideal end board (\"endBoard\") in content/decks.json")
            else:
                for c in eb.get("cards", []):
                    if c.get("z", "field") not in ("field", "set", "hand", "gy", "xd"): error(f"{deck['name']}: end board zone \"{c.get('z')}\" should be field, set, hand, gy or xd (face-up in the Extra Deck)")
                    if c["n"] not in per: warn(f"{deck['name']}: the ideal end board shows {c['n']}, which isn't in the deck")
            if is_guest:
                for k, n in kc.items():
                    if per.get(k, 0) < n: warn(f"{deck['name']}: best opening hand shows {n}× {k}, but the deck runs {per.get(k, 0)}")
                continue
            for k, n in kc.items():
                if per.get(k, 0) < n: warn(f"{deck['name']}: best opening hand shows {n}× {k}, but the deck runs {per.get(k, 0)}")
            a = analysis["decks"].get(slug)
            if not a: error(f"{deck['name']}: no entry in content/analysis.json"); continue
            roles = a["roles"]; inrole = set(roles["starters"]) | set(roles["pieces"]) | set(roles["interaction"]) | set(roles.get("breakers", []))
            fresh = [n for g in ("monsters", "spells", "traps") for c in dl[g] for n in [c["n"]] if n not in inrole and deck["updated"] > analysis["asOf"]]
            if fresh: warn(f"{deck['name']}: not counted as starter, engine piece or interaction: {', '.join(fresh)}")
            if deck["updated"] > analysis["asOf"]:
                warn(f"{deck['name']}: list updated {deck['updated']}, after the collection report ({analysis['asOf']}); review its ratings, role lists, breaker count and verdict text")
            gd = guide_rects.get(slug, {}).get("r", {})
            missing = [n for n in names if gd and n not in gd]
            if missing: warn(f"{deck['name']}: the visual guide photo has no position for {', '.join(missing)} (retake the card photo to update it)")

    # derived numbers
    collections = json.loads(json.dumps(decks["collections"]))
    for col in collections:
        for d in col["decks"]:
            dl = decklists[d["slug"]]
            d["main"] = sum(c["q"] for g in ("monsters", "spells", "traps") for c in dl[g])
            d["extra"] = sum(c["q"] for c in dl["extra"])
            d["breakdown"] = breakdown(dl)
    guest_page = json.loads(json.dumps(guest)) if guest else None
    if guest_page:
        for d in guest_page["decks"]:
            dl = decklists[d["slug"]]
            d["main"] = sum(c["q"] for g in ("monsters", "spells", "traps") for c in dl[g])
            d["extra"] = sum(c["q"] for c in dl["extra"])
            d["breakdown"] = breakdown(dl)
    model = analysis["model"]
    if abs(sum(model["weights"].values()) - 1) > 1e-6: error(f"content/analysis.json: model weights add up to {sum(model['weights'].values()):.2f}, not 1")
    page_analysis = json.loads(json.dumps(analysis))
    page_analysis["weights"] = model["weights"]
    names_by_slug = {d["slug"]: d["name"] for col in decks["collections"] for d in col["decks"]}
    for slug, a in page_analysis["decks"].items():
        a["odds"] = odds(decklists[slug], a.pop("roles"), names_by_slug.get(slug, slug))
        a["overall"] = score_deck(a, a["odds"], model)
        a["tier"] = letter_tier(a["overall"])
        for k, lab in (("g1", "going first"), ("g2", "going second")):   # written int covers board interaction, a different thing from the hand test
            if abs(a[k + "j"] - a[k + "a"]) >= 1.5 and not a.get("anchorNotes", {}).get(k):
                warn(f"{names_by_slug.get(slug, slug)}: the written {lab} rating ({a[k + 'j']}) and the hand test ({a[k + 'a']}) are "
                     f"{abs(a[k + 'j'] - a[k + 'a']):.1f} apart; review the rating or the role lists, or give the reason in the deck's \"anchorNotes\" in content/analysis.json")
    if guest_page:                                   # guest chapter: same model and hand test, kept out of the ranking
        ga = json.loads(json.dumps(analysis.get("guests", {})))
        ga.pop("_readme", None)
        overalls = sorted((a["overall"] for a in page_analysis["decks"].values()), reverse=True)
        gnames = {d["slug"]: d["name"] for d in guest_page["decks"]}
        for slug in guest_slugs:
            a = ga.get(slug)
            if not a: warn(f"{gnames[slug]}: no entry under \"guests\" in content/analysis.json, so it has no analysis on its page"); continue
            a["odds"] = odds(decklists[slug], a.pop("roles"), gnames[slug])
            a["overall"] = score_deck(a, a["odds"], model)
            a["tier"] = letter_tier(a["overall"])
            a["wouldRank"] = 1 + sum(1 for x in overalls if x > a["overall"])
            for k, lab in (("g1", "going first"), ("g2", "going second")):
                if abs(a[k + "j"] - a[k + "a"]) >= 1.5 and not a.get("anchorNotes", {}).get(k):
                    warn(f"{gnames[slug]}: the written {lab} rating ({a[k + 'j']}) and the hand test ({a[k + 'a']}) are {abs(a[k + 'j'] - a[k + 'a']):.1f} apart")
            fresh = [c["n"] for g in ("monsters", "spells", "traps") for c in decklists[slug][g]
                     if c["n"] not in set(a["odds"]["starters"]) | set(a["odds"]["pieces"]) | set(a["odds"]["interaction"]) | set(a["odds"]["breakers"])]
            if fresh: warn(f"{gnames[slug]}: not counted as starter, engine piece or interaction: {', '.join(fresh)}")
        guest_page["analysis"] = {s: ga[s] for s in guest_slugs if s in ga}
        guest_page["collectionSize"] = len(overalls)
        guest_page["factoids"] = factoids(guest_slugs, decklists, cards)
        ps = load("content/playstyles.json") if os.path.exists(P("content/playstyles.json")) else {}
        ids = {x["id"] for x in ps.get("styles", [])}
        for slug, x in ps.get("guests", {}).items():
            if x["style"] not in ids or x.get("also", x["style"]) not in ids: error(f"playstyles: guest {slug} names an unknown playstyle")
        guest_page["playstyles"] = {"styles": ps.get("styles", []), "decks": ps.get("guests", {})}
        er = load("content/eras.json") if os.path.exists(P("content/eras.json")) else {}
        eids = {x["id"] for x in er.get("eras", [])}
        for slug, x in er.get("guests", {}).get("decks", {}).items():
            if x["era"] not in eids: error(f"eras: guest {slug} names an unknown era ({x['era']})")
        guest_page["eras"] = {"eras": er.get("eras", []), **er.get("guests", {})}
    prev = {s: i for i, s in enumerate(analysis.get("rank", []))}
    page_analysis["rank"] = sorted(page_analysis["decks"], key=lambda s: (-page_analysis["decks"][s]["overall"], prev.get(s, 99)))
    for i, s in enumerate(page_analysis["rank"]): page_analysis["decks"][s]["rank"] = i + 1
    analysis["rank"] = page_analysis["rank"]
    for s in analysis["decks"]:
        analysis["decks"][s]["rank"] = page_analysis["decks"][s]["rank"]
        analysis["decks"][s]["overall"] = page_analysis["decks"][s]["overall"]
        analysis["decks"][s]["tier"] = page_analysis["decks"][s]["tier"]

    # write sources back (only if something changed)
    save("content/decklists.json", decklists, indent=1); save("content/decks.json", decks)
    save("content/analysis.json", analysis); save("content/passcode-aliases.json", aliases)
    if save("data/cards.json", cards, indent=None): changes.append("card text file updated")

    # render the page
    js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = open(P("build/template.html"), encoding="utf8").read()
    # reference guides: reference-guides/<slug>_referenceGuide.pdf (personal viewing) and
    # reference-guides/<slug>_referenceGuide_forClaudeAi.md (for uploading to an AI)
    refguides = {}
    for slug in all_slugs:
        pdf = P("reference-guides", f"{slug}_referenceGuide.pdf"); md = P("reference-guides", f"{slug}_referenceGuide_forClaudeAi.md")
        if not (os.path.exists(pdf) and os.path.exists(md)):
            warn(f"{slug}: no reference guide pair in reference-guides/ (needs both the .pdf and the _forClaudeAi.md)"); continue
        head = open(md, encoding="utf8").readline()
        m = re.search(r"\(v([0-9][0-9.]*)\)", head)
        refguides[slug] = {"pdf": os.path.getsize(pdf), "md": os.path.getsize(md), "v": m.group(1) if m else None}
    # flyers: flyers/<slug>/profile.webp (the portrait Deck Profile) and alternate-1/-2.webp (the two-slide
    # alternate flyer: title slide, then decklist slide). Small previews come from web/flyers/.
    flyers = {}
    for slug in all_slugs:
        items = []
        for name in FLYER_NAMES:
            f = P("flyers", slug, name + ".webp")
            if not os.path.exists(f): continue
            try:
                from PIL import Image
                w, h = Image.open(f).size
            except Exception: w = h = 0
            items.append({"k": name, "b": os.path.getsize(f), "w": w, "h": h,
                          "v": hashlib.sha1(open(f, "rb").read()).hexdigest()[:8]})   # cache-buster: changes when the flyer does
        if items: flyers[slug] = items
        elif slug in slugs: warn(f"{slug}: no flyers in flyers/{slug}/ (profile.webp, alternate-1.webp, alternate-2.webp)")
    for key, val in {"COLLECTIONS": js(collections), "DECKLISTS": js({s: decklists[s] for s in all_slugs}), "GUESTS": js(guest_page), "REFGUIDES": js(refguides), "FLYERS": js(flyers),
                     "YDK": js(dict(sorted(ydk_out.items()))), "NOTES": js(notes), "ANALYSIS": js(page_analysis),
                     "FACTOIDS": js(factoids(slugs, decklists, cards)),
                     "PLAYSTYLES": js(playstyles(slugs)),
                     "ERAS": js(eras(slugs)),
                     "CHANGES": js(load("content/changes.json") if os.path.exists(P("content/changes.json")) else None),
                     "DATA_GUIDES": open(P("data/guides.json"), encoding="utf8").read().strip().replace("</", "<\\/"),
                     "DATA_CARDS": open(P("data/cards.json"), encoding="utf8").read().strip().replace("</", "<\\/")}.items():
        marker = f"/*@{key}@*/null" if key not in ("DATA_GUIDES", "DATA_CARDS") else f"/*@{key}@*/"
        if page.count(marker) != 1: error(f"template marker {marker} found {page.count(marker)} times"); continue
        page = page.replace(marker, val)
    if not errors:
        with open(P("index.html"), "w", encoding="utf8", newline="\n") as f: f.write(page)
    return page

# ---------------------------------------------------------------- web images
# The live site loads smaller copies of the photos from web/ (the offline zip keeps the full-quality originals).
WEB_SCALES = (("art", 0.85), ("cards", 0.6))
def web_path(folder, f): return P("web", folder, os.path.splitext(f)[0] + ".webp")
FLYER_NAMES = ("profile", "alternate-1", "alternate-2")
FLYER_THUMB_W = {"profile": 360, "alternate-1": 520, "alternate-2": 520}   # 2x the size shown on the deck page

def web_images():
    """Write web/<folder>/<name>.webp for every photo whose source changed since the last build."""
    try:
        from PIL import Image
    except ImportError:
        error("the photo step needs Pillow: pip install Pillow"); return
    manifest_path = "web/sources.json"
    manifest = load(manifest_path) if os.path.exists(P(manifest_path)) else {}
    fresh, made = {}, []
    for folder, scale in WEB_SCALES:
        os.makedirs(P("web", folder), exist_ok=True)
        for f in sorted(os.listdir(P(folder))):
            src = f"{folder}/{f}"
            digest = hashlib.sha1(open(P(folder, f), "rb").read()).hexdigest()
            fresh[src] = digest
            if manifest.get(src) == digest and os.path.exists(web_path(folder, f)): continue
            im = Image.open(P(folder, f)); im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
            im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
            im.save(web_path(folder, f), "WEBP", quality=68, method=6)
            made.append(src)
        keep = {os.path.basename(web_path(folder, f)) for f in os.listdir(P(folder))}
        for f in os.listdir(P("web", folder)):            # photos whose source was deleted
            if f not in keep: os.remove(P("web", folder, f)); made.append(f"web/{folder}/{f} (removed)")
    # flyer previews: web/flyers/<slug>/<name>.webp (the full flyers stay in flyers/)
    if os.path.isdir(P("flyers")):
        wanted = set()
        for slug in sorted(os.listdir(P("flyers"))):
            if not os.path.isdir(P("flyers", slug)): continue
            for f in sorted(os.listdir(P("flyers", slug))):
                name = os.path.splitext(f)[0]
                if name not in FLYER_THUMB_W: continue
                src = f"flyers/{slug}/{f}"; dst = P("web", "flyers", slug, name + ".webp"); wanted.add(dst)
                digest = hashlib.sha1(open(P(src), "rb").read()).hexdigest(); fresh[src] = digest
                if manifest.get(src) == digest and os.path.exists(dst): continue
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                im = Image.open(P(src)).convert("RGB"); w = FLYER_THUMB_W[name]
                if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                im.save(dst, "WEBP", quality=72, method=6); made.append(src)
        if os.path.isdir(P("web", "flyers")):
            for root, _, files in os.walk(P("web", "flyers")):
                for f in files:
                    if os.path.join(root, f) not in wanted: os.remove(os.path.join(root, f)); made.append(f"web/flyers/{f} (removed)")
    save(manifest_path, fresh)
    if made: changes.append(f"web photos updated: {', '.join(made)}")

# ---------------------------------------------------------------- offline copies
def build_dist(page, out):
    os.makedirs(out, exist_ok=True)
    # the offline copies load the original photos (package) or embedded ones (standalone), not web/
    flag = "var WEB_IMAGES = true;"
    if page.count(flag) != 1: raise SystemExit("offline copies: could not find the WEB_IMAGES switch")
    page = page.replace(flag, "var WEB_IMAGES = false;")
    # 1. package: the site folder as a zip
    top = "The Vault offline package (local host)/The Vault/"
    zpath = os.path.join(out, "The Vault offline package (local host).zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(top, "")
        z.writestr(top + "index.html", page)
        z.write(P("build/README-offline.txt"), top + "README.txt")
        for folder in ("art", "cards", "fonts", "ydk"):
            for f in sorted(os.listdir(P(folder))): z.write(P(folder, f), top + folder + "/" + f)
        for f in ("cards.json", "guides.json"): z.write(P("data", f), top + "data/" + f)
        for root, _, files in os.walk(P("web", "flyers")):
            for f in sorted(files):
                full = os.path.join(root, f); z.write(full, top + os.path.relpath(full, P()).replace(os.sep, "/"))
    # 2. standalone: one file, fonts and smaller photos built in
    def font(m):
        b = open(P(m.group(1)), "rb").read()
        return "url(data:font/woff2;base64," + base64.b64encode(b).decode() + ")"
    st = re.sub(r"url\((fonts/[^)]+\.woff2)\)", font, page)
    blocks = []
    for folder, _ in WEB_SCALES:                         # same smaller photos as the live site
        for f in sorted(os.listdir(P(folder))):
            b = open(web_path(folder, f), "rb").read()
            blocks.append(f'<script type="text/plain" id="img:{folder}/{f}" data-type="image/webp">{base64.b64encode(b).decode()}</script>')
    for root, _, files in sorted(os.walk(P("web", "flyers"))):
        for f in sorted(files):
            full = os.path.join(root, f); rel = os.path.relpath(full, P()).replace(os.sep, "/")
            blocks.append(f'<script type="text/plain" id="img:{rel}" data-type="image/webp">{base64.b64encode(open(full, "rb").read()).decode()}</script>')
    anchor = "<script>\n/* Offline build"
    if st.count(anchor) != 1: raise SystemExit("standalone: could not find where to insert the photos")
    st = st.replace(anchor, "\n".join(blocks) + "\n" + anchor)
    with open(os.path.join(out, "The Vault offline (standalone).html"), "w", encoding="utf8", newline="\n") as f: f.write(st)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", help="also build the offline copies into this folder")
    ap.add_argument("--offline-ok", action="store_true", help="don't fail when YGOPRODeck can't be reached")
    a = ap.parse_args()
    web_images()
    page = build(a.offline_ok)
    report = []
    if changes: report += ["## Changes", *[f"- {c}" for c in changes]]
    if warnings: report += ["## Needs a look", *[f"- {w}" for w in warnings]]
    if errors: report += ["## Errors (site not rebuilt)", *[f"- {e}" for e in errors]]
    if not report: report = ["Everything is in step: no deck lists changed."]
    print("\n".join(report))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as f: f.write("# The Vault build\n" + "\n".join(report) + "\n")
    if errors: sys.exit(1)
    if a.dist: build_dist(page, a.dist); print(f"Offline copies written to {a.dist}")

if __name__ == "__main__":
    main()
