"""Builds the cookbook's pages from data/. Run from anywhere: python tools/build.py"""
import json, re, shutil, unicodedata
from html import escape
from pathlib import Path
from urllib.parse import quote, urlparse

from policies import POLICIES, UPDATED
from social import ICONS, LINKS

ROOT = Path(__file__).resolve().parent.parent
SITE = NAME = "A&S Cookbook"
read = lambda f: json.loads((ROOT / "data" / f).read_text(encoding="utf8"))
RECIPES, CREDITS = read("recipes.json"), read("photo-credits.json")

# key, name, line under the name, id of the recipe whose photo opens the chapter
CHAPTERS = [
    ("breakfast", "Breakfast", "Chia pots, granola, oats and smoothies", "r111"),
    ("vegetarian", "Vegetarian", "Meat-free mains, some with cheese, eggs or honey", "r18"),
    ("vegan", "Vegan", "No animal products in the recipe as posted", "r165"),
    ("chicken", "Chicken and turkey", "Roasts, curries, stir fries and wraps", "r306"),
    ("meat", "Beef, lamb and pork", "Mince, steak, slow roasts and burgers", "r219"),
    ("fish", "Fish and seafood", "Cod, salmon, tuna and chowder", "r53"),
    ("salads", "Salads", "Bean, potato, grain, tuna and chicken salads", "r161"),
    ("sides", "Sides, soups and breads", "Vegetables, potatoes, noodles and flatbreads", "r202"),
    ("sauces", "Sauces, dips and dressings", "Shake, blend or whisk", "r276"),
    ("snacks", "Snacks and bars", "Flapjacks, energy balls and crunchy bites", "r62"),
    ("desserts", "Desserts", "Chocolate bark, brownies, frozen bites and bakes", "r12"),
    ("drinks", "Drinks", "Morning drinks and a few cocktails", "r171"),
]

# Index headings: a recipe is listed when its title or an ingredient matches.
SUBJECTS = {
    "Almonds": r"almonds?\b(?! (milk|extract))",
    "Aubergine": r"aubergines?|eggplant|parmigiana|alla norma|caponata",
    "Avocado": r"avocados?\b(?! oil)",
    "Beans, black": r"black beans?",
    "Beans, butter": r"butter beans?",
    "Beans, white": r"(white( kidney)?|cannellini) beans?",
    "Beef": r"beef(?! (stock|bone|broth))|steaks?|brisket|chuck",
    "Beetroot": r"beetroots?",
    "Blueberries": r"blueberr(y|ies)",
    "Broccoli": r"broccoli(ni)?",
    "Cabbage": r"cabbage",
    "Carrots": r"carrots?",
    "Chia seeds": r"chia",
    "Chicken": r"chicken(?! (stock|broth|seasoning|bouillon))|pollo|kozhi",
    "Chickpeas": r"chickpeas?|falafel",
    "Chocolate": r"chocolate|cacao|brownies?",
    "Coconut": r"coconut(?! (oil|sugar|aminos))",
    "Cod and white fish": r"cod|white fish|haddock",
    "Courgette": r"courgettes?|zucchini",
    "Cucumber": r"cucumbers?",
    "Dates": r"dates?",
    "Feta": r"feta",
    "Halloumi": r"halloumi",
    "Harissa": r"harissa",
    "Lamb": r"lamb(?! (stock|broth))",
    "Leeks": r"leeks?",
    "Lentils": r"lentils?",
    "Mushrooms": r"mushrooms?",
    "Oats": r"oats?|oat bran|porridge|granola",
    "Pasta": r"pasta(?! water)|spaghetti|lasagne|rigatoni|orzo|tagliatelle|linguine|penne",
    "Peanut butter": r"peanut butter",
    "Pistachios": r"pistachios?",
    "Pomegranate": r"pomegranate(?! molasses)",
    "Potatoes": r"(?<!sweet )potato(es)?",
    "Prawns and seafood": r"prawns?|shrimps?|seafood|mussels",
    "Pumpkin seeds": r"pumpkin( and sunflower)? seeds?",
    "Quinoa": r"quinoa",
    "Raspberries": r"raspberr(y|ies)",
    "Rice": r"rice(?! (vinegar|wine|noodles?|paper|flour|cakes?|syrup))|biryani|bariis",
    "Salmon": r"salmon",
    "Spinach": r"spinach",
    "Sweet potato": r"sweet potato(es)?",
    "Sweetcorn": r"sweetcorn|corn(?! (tortillas?|flour|starch|syrup|chips))",
    "Tofu": r"tofu",
    "Tuna": r"tuna",
    "Walnuts": r"walnuts?",
    "Yogurt": r"yogh?urt",
}

E = lambda s: escape(str(s), quote=True)
plain = lambda s: unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode()
bare = lambda t: re.sub(r"^\(No\) ", "No ", t)
sortkey = lambda t: re.sub(r"[^a-z0-9 ]", "", plain(bare(t)).lower())


def slugs():
    seen = {}
    for r in RECIPES:
        s = re.sub(r"[^a-z0-9]+", "-", plain(r["t"].replace("'", "").replace("’", "")).lower()).strip("-")
        seen[s] = seen.get(s, 0) + 1
        r["slug"] = s if seen[s] == 1 else f"{s}-{seen[s]}"


def social():
    out = ""
    for name, path in ICONS.items():
        svg = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{path}"/></svg>'
        url = LINKS[name]
        out += f'<li><a href="{E(url)}" rel="noopener" aria-label="{name}">{svg}</a></li>' if url else (
            f'<li><span role="img" aria-label="{name}, coming soon" title="{name}, coming soon">{svg}</span></li>')
    soon = "" if all(LINKS.values()) else "<p>Coming soon</p>"
    return f'<div class="social"><h2>Follow us</h2><ul>{out}</ul>{soon}</div>'


def page(path, title, body, desc, here=""):
    up = "../" * path.count("/")
    link = lambda h, t: f'<a href="{up}{h}"{" aria-current=page" if h == here else ""}>{t}</a>'
    search = "" if here == "a-z.html" else (
        f'<form action="{up}a-z.html" role="search"><input type="search" name="q" id="q" '
        f'placeholder="Dish or ingredient" aria-label="Search recipes"></form>')
    full = SITE if title == SITE else f"{title} | {NAME}"
    policy_links = "".join(link(f"{k}.html", n) for k, n, *_ in POLICIES)
    out = f"""<!DOCTYPE html>
<html lang="en-GB" data-root="{up}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/caslon.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="head"><a class="name" href="{up}index.html">{E(NAME)}</a>
{link("index.html#contents", "Contents")}{link("a-z.html", "Index")}{link("saved.html", "Saved")}{search}</header>
<main id="main">
{body}
</main>
<footer class="foot"><div><p>Methods are shortened from the original posts, and Fahrenheit is converted to Celsius. Check the original before cooking for anyone with an allergy. Parmesan and Worcestershire sauce are not strictly vegetarian unless the label says so.</p>
<p>Food photos show a similar dish, not the original author’s own picture.</p></div>
<nav aria-label="Policies"><h2>About this site</h2>{policy_links}<a href="{up}credits.html">Photo credits</a></nav>
{social()}
<p class="promise">We do not collect any information from anyone who visits this website. <span>GitHub, which hosts the site, logs visitors’ IP addresses for its own security. We can’t see them.</span> <a href="{up}privacy.html">Read our privacy page</a></p></footer>
<script src="{up}assets/book.js"></script>
</body>
</html>
"""
    f = ROOT / path
    f.parent.mkdir(exist_ok=True)
    f.write_text(out, encoding="utf8", newline="\n")


def credit(name):
    title, lic, url, who = CREDITS[name]
    if not title:
        return "public domain"
    src = "https://commons.wikimedia.org/wiki/File:" + quote(title.replace(" ", "_"))
    licence = f'<a href="{E(url.replace("http:", "https:"))}">{E(lic)}</a>' if url else E(lic)
    return f'<a href="{E(src)}">{E(who or "Wikimedia Commons")}</a>, {licence}, cropped'


def source(u):
    host = urlparse(u).hostname.replace("www.", "")
    for k, v in {"instagram": "Instagram", "facebook": "Facebook", "youtu": "YouTube"}.items():
        if k in host:
            return v
    return host


def serves(s):
    return f"Serves {s}" if re.fullmatch(r"\d+( to \d+)?", s) else s


def recipe_page(i, r, book):
    ch = next(c for c in CHAPTERS if c[0] == r["c"])
    steps = re.split(r"(?<=[a-z)%C0-9]\.) (?=[A-Z])", r["m"]) if r["l"] == 2 else []
    first = source(r["u"][0]) if r["u"] else ""
    links = "".join(f'<a href="{E(u)}" rel="noopener">{"Original on " + E(first) if not k else "Also on " + E(source(u))}</a>'
                    for k, u in enumerate(r["u"]))
    items = "".join(f'<li><label><input type="checkbox"><span>{E(x)}</span></label></li>' for x in r["i"])
    left = f"<h2>Ingredients</h2><ul>{items}</ul>" if items else (
        "<h2>Ingredients</h2><p>The post doesn’t list them in its text. Open the original to see the recipe.</p>")
    if steps:
        right = "<h2>Method</h2><ol>" + "".join(f"<li>{E(s)}</li>" for s in steps) + "</ol>"
    elif r["m"]:
        right = f"<h2>Notes</h2><p>{E(r['m'])}</p>"
    else:
        right = "<h2>Method</h2><p>Not written in the post. Open the original for the steps.</p>"
    if r.get("n"):
        right += f'<p class="note">{E(r["n"])}</p>'
    if r["l"] == 0 and r["c"] in ("vegetarian", "vegan"):
        right += '<p class="note">Placed in this chapter by its title. Check the original for the full ingredients.</p>'
    meta = " · ".join(E(x) for x in (r["by"] and "From " + r["by"], serves(r["s"])) if x)
    turn = ""
    if i:
        turn += f'<a href="{book[i-1]["slug"]}.html" rel="prev">← {E(book[i-1]["t"])}</a>'
    if i + 1 < len(book):
        turn += f'<a href="{book[i+1]["slug"]}.html" rel="next">{E(book[i+1]["t"])} →</a>'
    body = f"""<article class="recipe"><div class="top"><div><p class="no">{r["no"]} · <a href="../chapters/{ch[0]}.html">{ch[1]}</a></p>
<h1>{E(r["t"])}</h1>{f"<p>{meta}</p>" if meta else ""}
<div class="act">{links}<button id="save" data-id="{r["id"]}" hidden>Save recipe</button><button id="print" hidden>Print</button></div></div>
<figure><img src="../food/{r["photo"]}.webp" width="660" height="440" alt="A dish similar to {E(r["t"])}"></figure></div>
<div class="cook"><section>{left}</section><section>{right}</section></div>
<p class="credit">Photo of a similar dish: {credit(r["photo"])}.</p>
<nav class="turn" aria-label="Neighbouring recipes">{turn}</nav></article>"""
    page(f"recipes/{r['slug']}.html", r["t"], body, f"{r['t']}, recipe {r['no']} in {NAME}.")


def index_page(book):
    groups = {}
    put = lambda word, html: groups.setdefault(word[0].upper() if word[0].isalpha() else "#", []).append((word, html))
    ref = lambda r: f'<a href="recipes/{r["slug"]}.html">{E(r["t"])}&nbsp;<i>{r["no"]}</i></a>'
    for r in book:
        k = sortkey(r["t"])
        put(k + f" {r['no']:03}", f"<li>{ref(r)}</li>")
    for name, rx in SUBJECTS.items():
        rx = re.compile(rf"\b({rx})\b", re.I)
        found = [r for r in book if rx.search(r["t"]) or any(rx.search(x) for x in r["i"])]
        if not found:
            continue
        found.sort(key=lambda r: sortkey(r["t"]))
        rows = [f'<li class="in">{ref(r)}</li>' for r in found]
        rows[-1] = rows[-1].replace('"in"', '"in z"')
        put(sortkey(name), f'<li class="sub">{E(name)}</li>' + "".join(rows))
    letters = "#ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    label = lambda l: "0–9" if l == "#" else l
    anchor = lambda l: "letter-" + ("num" if l == "#" else l.lower())
    bar = "".join(f'<a href="#{anchor(l)}">{label(l)}</a>' if l in groups else f"<span>{l}</span>" for l in letters)
    secs = "".join(f'<section id="{anchor(l)}"><h2>{label(l)}</h2><ul>' + "".join(h for _, h in sorted(groups[l])) + "</ul></section>"
                   for l in letters if l in groups)
    page("a-z.html", "Index", f"""<div class="plain"><h1>Index</h1>
<p>Every dish by name, and main ingredients in bold with the recipes that use them. The numbers are recipe numbers.</p>
<form class="find" role="search"><input type="search" id="find" name="q" placeholder="Search dish, ingredient or cook" aria-label="Search recipes"></form>
<p id="say" role="status" class="soft"></p><ul class="list" id="results" hidden></ul>
<div id="book"><nav class="az" aria-label="Jump to letter">{bar}</nav><div class="idx">{secs}</div></div></div>""",
         "Every recipe by name and main ingredient.", "a-z.html")


def main():
    for d in ("recipes", "chapters"):
        shutil.rmtree(ROOT / d, ignore_errors=True)
    slugs()
    by_id = {r["id"]: r for r in RECIPES}
    book, contents = [], ""
    for key, name, line, star in CHAPTERS:
        rs = sorted((r for r in RECIPES if r["c"] == key), key=lambda r: sortkey(r["t"]))
        for r in rs:
            book.append(r)
            r["no"] = len(book)
        span = f"{rs[0]['no']} to {rs[-1]['no']}"
        contents += f'<li><a href="chapters/{key}.html"><span class="ld">{name}<b>{span}</b></span><span>{line}</span></a></li>'
        pics = "".join(
            f'<li><a href="../recipes/{r["slug"]}.html"><img src="../food/{r["photo"]}.webp" alt="" loading="lazy" width="660" height="440">'
            f'<b>{E(r["t"])}</b><small><span class="no">{r["no"]}</span>{" · " + E(r["by"]) if r["by"] else ""}</small></a></li>' for r in rs)
        page(f"chapters/{key}.html", name, f"""<div class="opener"><div><h1>{name}</h1><p>{line}. Recipes {span}.</p></div>
<img src="../food/{by_id[star]["photo"]}.webp" alt="" width="660" height="440"></div><ul class="pics">{pics}</ul>""", f"{name}: {line}.")
    assert len(book) == len(RECIPES), "a recipe has an unknown chapter"

    for i, r in enumerate(book):
        recipe_page(i, r, book)
    page("index.html", SITE, f"""<div class="welcome"><img src="assets/kitchen.webp" width="1536" height="1024" fetchpriority="high" alt="Ahmed smiling in a kitchen apron, arms folded, under the words Sinead &amp; Ahmed, From our Kitchen">
<div><h1>Welcome</h1><p class="sub">From Our Kitchen to Yours</p><p>Real People. Real Food. Different Cultures. One Table.</p><div class="act"><a href="#contents">See the recipes</a><a href="a-z.html">Index</a></div></div></div>
<section class="letter"><p class="lead">We’re Sinead &amp; Ahmed. No fancy chefs, no professional kitchens, just two ordinary people who love good food, home cooking and exploring flavours from around the world.</p>
<div><p>We believe great food doesn’t need expensive ingredients or a big budget. Just a little creativity, a love of cooking and the curiosity to try something new.</p>
<p>From comforting home-cooked favourites to dishes inspired by different cultures and traditions, we share recipes that bring people together, celebrate diversity and make everyday meals something special.</p>
<p>Our approach is simple: eat well, spend less, enjoy more, with health, balance and flavour always in mind.</p>
<p>We’re home cooks, not professionals, so please check ingredients for allergens and adapt our recipes to suit your dietary needs.</p>
<p><b>Different Roots. Shared Recipes. Endless Flavours.</b></p>
<p>Made with love, inspired by the world, and shared from our kitchen to yours.</p>
<p class="sign">Sinead &amp; Ahmed</p></div></section>
<section class="contents" id="contents"><div><h2>Contents</h2><p class="soft">{len(book)} recipes in {len(CHAPTERS)} chapters</p></div><div><ol>{contents}
<li><a href="a-z.html"><span class="ld">Index<b>A to Z</b></span><span>Every dish, and every main ingredient</span></a></li></ol></div></section>""",
         f"{len(book)} recipes in {len(CHAPTERS)} chapters, with a full A to Z index.")
    index_page(book)
    page("saved.html", "Saved recipes", """<div class="plain"><h1>Saved recipes</h1>
<p id="empty">Nothing saved yet. Open a recipe and choose Save recipe. Saved recipes stay in this browser only.</p><ul class="list" id="saved"></ul></div>""",
         "Recipes saved in this browser.", "saved.html")
    for key, name, first, text in POLICIES:
        page(f"{key}.html", name, f'<article class="plain policy"><h1>{name}</h1><p class="lead">{first}</p>{text}<p class="soft">Last updated {UPDATED}</p></article>', first, f"{key}.html")
    used = sorted({r["photo"] for r in RECIPES})
    page("credits.html", "Photo credits", f"""<div class="plain"><h1>Photo credits</h1>
<p>Photos come from Wikimedia Commons under open licences, or from public-domain recipe collections. All are cropped.</p>
<ul class="credits">{"".join(f"<li>{E(CREDITS[n][0] or n)}: {credit(n)}</li>" for n in used)}</ul></div>""", "Photographers and licences.")
    page("404.html", "Page not found", '<div class="plain"><h1>That page isn’t in the book</h1><p>Try the <a href="/a-z.html">index</a> or the <a href="/index.html">contents</a>.</p></div>', "Page not found.")
    f = ROOT / "404.html"  # served at any depth, so its links must be absolute
    f.write_text(re.sub(r'(href|src|action)="(?!https?:|#|/)', r'\1="/', f.read_text(encoding="utf8")).replace('data-root=""', 'data-root="/"'),
                 encoding="utf8", newline="\n")

    names = {c[0]: c[1] for c in CHAPTERS}
    rows = [{"i": r["id"], "n": r["no"], "t": r["t"], "s": r["slug"], "p": r["photo"], "c": names[r["c"]],
             "x": " ".join([r["t"], r["by"], names[r["c"]], *r["i"]])} for r in book]
    (ROOT / "data/search.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf8", newline="\n")
    (ROOT / "assets/icon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="#1b3a24" d="M10 6h40a4 4 0 0 1 4 4v44a4 4 0 0 1-4 4H10z"/><path fill="#d3ecbd" d="M18 6h4v52h-4z"/><circle cx="38" cy="32" r="10" fill="#d3ecbd"/></svg>\n', encoding="utf8", newline="\n")
    print(f"{len(book)} recipes, {len(CHAPTERS)} chapters")


main()
