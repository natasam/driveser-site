#!/usr/bin/env python3
"""Guide and adapter pages for driveser.eu: one question per page, for search engines and AI assistants.
Run from the repo root:  python3 tools/build_guides.py   (writes dist/…/index.html, sitemap.xml, robots.txt)
The two home pages, dist/index.html and dist/de/index.html, are edited by hand."""
import html, json, os

from adapter_pages import ADAPTER_PAGES, adapter_body
from code_pages import code_body, code_pages, code_translations

HOME = "https://driveser.eu/"
PLAY = "https://play.google.com/store/apps/details?id=app.driveser&utm_source=website&utm_medium=owned&utm_campaign=driveser_guides"

# When a page's text last changed, for sitemap.xml. Update it with the text.
UPDATED = "2026-12-23"

# The same page in both languages. Search engines need each version to name itself and the other.
TRANSLATIONS = [
  {"en": "", "de": "de/"},
  {"en": "adapter-guide/", "de": "de/obd2-adapter/"},
  {"en": "guides/read-fault-codes-with-phone/", "de": "de/fehlercodes-auslesen-mit-dem-handy/"},
] + code_translations()

# Texts around the page content.
UI = {
  "en": dict(home="", adapters="adapter-guide/", skip="Skip to content", brand="Driveser home", nav="Main navigation",
    footer_nav="Footer navigation", demo="Demo", adapter_link="Adapters", pricing="Pricing", try_demo="Try the demo",
    share="share-en.jpg", more_apps="Explore more apps", other="de", other_name="Deutsch", privacy="Privacy",
    links=[("codes/", "Fault codes"), ("guides/read-fault-codes-with-phone/", "Read fault codes"), ("guides/used-car-obd-check/", "Used-car check")]),
  "de": dict(home="de/", adapters="de/obd2-adapter/", skip="Zum Inhalt springen", brand="Driveser Startseite", nav="Hauptnavigation",
    footer_nav="Fußnavigation", demo="Demo", adapter_link="Adapter", pricing="Preise", try_demo="Demo ansehen",
    share="share-de.jpg", more_apps="Weitere Apps", other="en", other_name="English", privacy="Datenschutz (Englisch)",
    links=[("de/fehlercodes/", "Fehlercodes"), ("de/fehlercodes-auslesen-mit-dem-handy/", "Fehlercodes auslesen")]),
}

GUIDES = [
  dict(path="guides/read-fault-codes-with-phone/", lang="en", up="../../", eyebrow="Guide",
    title="How to read your car's fault codes with your phone", title_tag="Read car fault codes with your phone (OBD2)",
    description="Read OBD2 fault codes with a phone and a small adapter: what you need, the steps, and what the codes mean. Works on petrol, diesel, hybrid and electric cars.",
    lead="You need three things: a car with an OBD2 port, an ELM327-compatible adapter (about €15–30), and an app. Plug the adapter in, connect the phone, and the app shows what the car reports.",
    sections=[
      ("Step by step", ["Find the OBD2 socket. It is usually under the dashboard on the driver's side.",
        "Plug in an ELM327-compatible adapter and switch the ignition on.",
        "Open Driveser, choose your adapter and connect. Android works with classic Bluetooth, Bluetooth LE and Wi-Fi adapters; iPhone with Bluetooth LE and Wi-Fi.",
        "Run a scan. You see stored, pending and permanent codes, each with what it means in plain language.",
        "Save the session or share the PDF report with your workshop."]),
    ],
    faq=[
      ("Which cars have OBD2?", "In Europe, petrol cars from 2001 and diesels from 2004. In the US, all cars from 1996. That covers petrol, diesel, hybrid, LPG/CNG and electric cars."),
      ("What do the letters in a code mean?", "P is powertrain (engine and gearbox), B is body, C is chassis and U is network. Codes starting with P0 are standard across makes; P1 codes are specific to the manufacturer."),
      ("What is the difference between stored, pending and permanent codes?", "A stored code is a confirmed fault. A pending code was seen once and is not confirmed yet. A permanent code stays until the car itself has verified the repair, even if someone cleared the codes."),
      ("Can the app clear the check engine light?", "Driveser cannot, on purpose. It only reads: it never clears codes or writes anything to the car. Clearing a code hides the symptom, not the fault."),
      ("What does it cost?", "The demo car is free, so you can see every screen first. Scanning your own car needs Driveser Pro: €14.99 a year, or €59.99 once."),
      ("Does this replace a workshop?", "No. It tells you what the car reports so you can talk to the workshop with facts. If a warning light is on, have the car checked."),
    ], cta="Get Driveser on Google Play", faq_title="Questions and answers",
    adapter_cta="Which OBD2 adapter fits your phone?"),
  dict(path="guides/used-car-obd-check/", lang="en", up="../../", eyebrow="Guide",
    title="Used-car check with OBD: what the car can tell you before you buy", title_tag="Used-car check with OBD2 before you buy",
    description="Before buying a used car, read its OBD2 data: fault codes, recently cleared codes, emission self-checks and battery voltage. What to look for in ten minutes.",
    lead="A seller can clear fault codes minutes before you arrive, and the dashboard looks clean. The car still remembers: its emission self-checks reset when codes are cleared, and that is visible through the OBD2 port.",
    sections=[
      ("What to check in ten minutes", ["Fault codes: stored, pending and permanent. Permanent codes survive a simple clear.",
        "Emission self-checks (readiness): many \"not ready\" checks on a car that was supposedly driven daily suggest the codes were cleared recently. Driveser warns you about this.",
        "12 V battery: resting voltage with the engine off, charging voltage with it running.",
        "Live readings on a short test drive: engine temperature, load and intake values.",
        "On diesels that report it: the particulate filter's history and the distance between cleanings."]),
      ("How to do it", ["Ask the seller for permission to plug in an OBD2 adapter. A refusal tells you something too.",
        "Plug the adapter in, switch the ignition on, and run a scan with Driveser.",
        "Save the session and export the PDF report, so you can compare cars or show it to a mechanic."]),
    ],
    faq=[
      ("Can an OBD check prove a car is fine?", "No. It shows what the car's computers report at that moment. Rust, accident repairs, worn clutches and many mechanical faults are not visible over OBD. Use it together with an inspection, not instead of one."),
      ("Can it show a rolled-back odometer?", "Not reliably. Driveser reads the standard OBD2 data, which does not include a tamper-proof mileage record."),
      ("Will it change anything in the car?", "No. Driveser is read-only by design. It never clears codes, resets or writes anything."),
      ("What do I need?", "An ELM327-compatible OBD2 adapter and the app. On Android: classic Bluetooth, Bluetooth LE or Wi-Fi adapters. On iPhone: Bluetooth LE or Wi-Fi."),
      ("What does it cost?", "The demo car is free. Scanning real cars needs Driveser Pro: €14.99 a year, or €59.99 once. One avoided bad purchase pays for it many times over."),
    ], cta="Get Driveser on Google Play", faq_title="Questions and answers",
    adapter_cta="Which OBD2 adapter fits your phone?"),
  dict(path="de/fehlercodes-auslesen-mit-dem-handy/", lang="de", up="../../", eyebrow="Ratgeber",
    title="Fehlercodes am Auto mit dem Handy auslesen: so geht es", title_tag="Fehlerspeicher auslesen mit dem Handy: so geht es",
    description="OBD2-Fehlerspeicher mit Handy und Adapter auslesen: was du brauchst, die Schritte und was die Codes bedeuten. Für Benziner, Diesel, Hybrid und Elektroautos.",
    lead="Du brauchst drei Dinge: ein Auto mit OBD2-Buchse, einen ELM327-kompatiblen Adapter (etwa 15–30 €) und eine App. Adapter einstecken, Handy verbinden, und die App zeigt, was das Auto meldet.",
    sections=[
      ("Schritt für Schritt", ["OBD2-Buchse suchen. Sie sitzt meist unter dem Armaturenbrett auf der Fahrerseite.",
        "ELM327-kompatiblen Adapter einstecken und die Zündung einschalten.",
        "Driveser öffnen, Adapter wählen und verbinden. Android: klassisches Bluetooth, Bluetooth LE und WLAN. iPhone: Bluetooth LE und WLAN.",
        "Scan starten. Du siehst gespeicherte, vorläufige und permanente Fehlercodes, jeweils verständlich erklärt.",
        "Sitzung speichern oder den PDF-Bericht (auf Deutsch) an die Werkstatt geben."]),
    ],
    faq=[
      ("Welche Autos haben OBD2?", "In Europa Benziner ab 2001 und Diesel ab 2004. Dazu gehören Benziner, Diesel, Hybrid, LPG/CNG und Elektroautos."),
      ("Was bedeuten die Buchstaben im Code?", "P steht für Antrieb (Motor und Getriebe), B für Karosserie, C für Fahrwerk und U für Netzwerk. Codes mit P0 sind herstellerübergreifend genormt, P1-Codes sind herstellerspezifisch."),
      ("Was ist der Unterschied zwischen gespeichert, vorläufig und permanent?", "Ein gespeicherter Code ist ein bestätigter Fehler. Ein vorläufiger Code wurde einmal erkannt und ist noch nicht bestätigt. Ein permanenter Code bleibt, bis das Auto die Reparatur selbst geprüft hat, auch wenn jemand den Fehlerspeicher gelöscht hat."),
      ("Kann die App die Motorkontrollleuchte löschen?", "Driveser kann das bewusst nicht. Die App liest nur: Sie löscht keine Codes und schreibt nichts ins Auto. Löschen versteckt das Symptom, nicht den Fehler."),
      ("Was kostet das?", "Das Demo-Auto ist kostenlos, du kannst also erst alle Ansichten ansehen. Für den Scan deines eigenen Autos brauchst du Driveser Pro: 14,99 € im Jahr oder einmalig 59,99 €."),
      ("Ist die App auf Deutsch?", "Die Oberfläche der App ist zurzeit auf Englisch. Den PDF-Bericht für die Werkstatt gibt es auf Deutsch und Englisch."),
      ("Ersetzt das die Werkstatt?", "Nein. Du erfährst, was das Auto meldet, und kannst mit Fakten in die Werkstatt gehen. Leuchtet eine Warnlampe, lass das Auto prüfen."),
    ], cta="Driveser bei Google Play holen", faq_title="Fragen und Antworten",
    adapter_cta="Welcher OBD2-Adapter passt zu deinem Handy?"),
]

E = html.escape

def apps_menu(ui):
    """The menu with the developer's other apps, as on the home pages."""
    apps = [("https://talas-balkanmusic.eu/", "Talas Balkan Radio"), ("https://ingred-app.com/", "Ingred"), ("https://whispa-app.com/", "Whispa")]
    items = "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in apps)
    return f"""
        <details class="apps-menu">
          <summary><span class="apps-long">{E(ui['more_apps'])}</span><span class="apps-short" aria-hidden="true">Apps</span></summary>
          <ul role="list">{items}</ul>
        </details>
      """

def alternates(path):
    for pair in TRANSLATIONS:
        if path in pair.values():
            tags = [f'  <link rel="alternate" hreflang="{lang}" href="{HOME}{p}">' for lang, p in pair.items()]
            return "\n".join(tags + [f'  <link rel="alternate" hreflang="x-default" href="{HOME}{pair["en"]}">']) + "\n"
    return ""

def other_language(path, lang):
    """The same page in the other language, or that language's home page."""
    other = UI[lang]["other"]
    return next((pair[other] for pair in TRANSLATIONS if pair[lang] == path), UI[other]["home"])

def faq_html(faq):
    return "\n".join(f"        <h3>{E(q)}</h3>\n        <p>{E(a)}</p>" for q, a in faq)

def guide_body(g):
    sections = "\n".join(f'        <h2>{E(h)}</h2>\n        <ol>\n' + "\n".join(f"          <li>{E(s)}</li>" for s in steps) + "\n        </ol>" for h, steps in g["sections"])
    ui = UI[g["lang"]]
    return f"""    <div class="wrap guide-article">
{sections}
        <p><a href="{g['up']}{ui['adapters']}">{E(g['adapter_cta'])}</a></p>
        <h2>{E(g['faq_title'])}</h2>
{faq_html(g['faq'])}
        <p class="guide-cta"><a class="button button-primary" href="{E(PLAY)}">{E(g['cta'])}</a></p>
    </div>"""

def page(g, body):
    url = HOME + g["path"]; up = g["up"]; ui = UI[g["lang"]]; home = up + ui["home"]
    title = g.get("title_tag", g["title"])
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name, "item": HOME + path} for i, (path, name) in enumerate(
                [(ui["home"], "Driveser")] + ([g["parent"]] if "parent" in g else []) + [(g["path"], g["title"])], 1)]}]}
    current = ' aria-current="page"' if g["path"] == ui["adapters"] else ""
    script = f'  <script src="{up}assets/site.js" defer></script>\n' if g.get("script") else ""
    other = f'<a href="{up}{other_language(g["path"], g["lang"])}" lang="{ui["other"]}" hreflang="{ui["other"]}">{ui["other_name"]}</a>'
    menu = apps_menu(ui) if g["path"] == ui["adapters"] else ""
    links = "".join(f'<a href="{up}{p}">{E(t)}</a>' for p, t in ui["links"] if p != g["path"])
    return f"""<!doctype html>
<html lang="{g['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0b1017">
  <meta name="description" content="{E(g['description'])}">
  <meta property="og:title" content="{E(g['title'])}">
  <meta property="og:description" content="{E(g['description'])}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Driveser">
  <link rel="canonical" href="{url}">
{alternates(g['path'])}  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{HOME}assets/{ui['share']}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <title>{E(title)} — Driveser</title>
  <link rel="icon" href="{up}assets/driveser.png" type="image/png">
  <link rel="stylesheet" href="{up}assets/site.css">
{script}  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
  <a class="skip" href="#main">{E(ui['skip'])}</a>
  <header class="masthead">
    <div class="wrap masthead-inner">
      <a class="brand" href="{home}" aria-label="{E(ui['brand'])}"><img src="{up}assets/driveser.png" width="36" height="36" alt="">Driveser</a>
      <nav aria-label="{E(ui['nav'])}"><a href="{home}#demo">{E(ui['demo'])}</a><a href="{up}{ui['adapters']}"{current}>{E(ui['adapter_link'])}</a><a href="{home}#pro">{E(ui['pricing'])}</a>{other}{menu}</nav>
      <a class="button button-outline nav-action" href="{home}#demo">{E(ui['try_demo'])}</a>
    </div>
  </header>
  <main id="main">
    <section class="guide-hero{' code-hero' if 'code' in g else ''}">
      <div class="wrap">
        <p class="eyebrow"><span class="signal" aria-hidden="true"></span> {E(g['eyebrow'])}</p>
        <h1>{E(g['title'])}</h1>
        <p class="lead">{E(g['lead'])}</p>
      </div>
    </section>
{body}
  </main>
  <footer class="footer">
    <div class="wrap footer-inner">
      <a class="brand" href="{home}" aria-label="{E(ui['brand'])}"><img src="{up}assets/driveser.png" width="32" height="32" alt="">Driveser</a>
      <nav aria-label="{E(ui['footer_nav'])}"><a href="{up}{ui['adapters']}">{E(ui['adapter_link'])}</a>{links}<a href="https://natasam.github.io/driveser/privacy/">{E(ui['privacy'])}</a></nav>
    </div>
  </footer>
</body>
</html>
"""

paths = ["", "de/"]
for g, body in [(g, adapter_body) for g in ADAPTER_PAGES] + [(g, code_body) for g in code_pages()] + [(g, guide_body) for g in GUIDES]:
    d = os.path.join("dist", g["path"]); os.makedirs(d, exist_ok=True)
    content = body(g) if body is guide_body else body(g, faq_html, PLAY)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(g, content)); paths.append(g["path"])
open("dist/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{HOME}{p}</loc><lastmod>{UPDATED}</lastmod></url>\n" for p in paths) + "</urlset>\n")
open("dist/robots.txt", "w").write(f"User-agent: *\nDisallow:\n\nSitemap: {HOME}sitemap.xml\n")
print("built", len(paths) - 2, "pages")
