#!/usr/bin/env python3
"""Guide pages for driveser.eu: one question per page, for search engines and AI assistants.
Run from the repo root:  python3 tools/build_guides.py   (writes dist/…/index.html, sitemap.xml, robots.txt)"""
import html, json, os

HOME = "https://driveser.eu/"
PLAY = "https://play.google.com/store/apps/details?id=app.driveser&utm_source=website&utm_medium=owned&utm_campaign=driveser_guides"

GUIDES = [
  dict(path="guides/read-fault-codes-with-phone/", lang="en", up="../../", eyebrow="Guide",
    title="How to read your car's fault codes with your phone",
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
    ], cta="Get Driveser on Google Play", faq_title="Questions and answers", back="Driveser home"),
  dict(path="guides/used-car-obd-check/", lang="en", up="../../", eyebrow="Guide",
    title="Used-car check with OBD: what the car can tell you before you buy",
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
    ], cta="Get Driveser on Google Play", faq_title="Questions and answers", back="Driveser home"),
  dict(path="de/fehlercodes-auslesen-mit-dem-handy/", lang="de", up="../../", eyebrow="Ratgeber",
    title="Fehlercodes am Auto mit dem Handy auslesen: so geht es",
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
      ("Ersetzt das die Werkstatt?", "Nein. Du erfährst, was das Auto meldet, und kannst mit Fakten in die Werkstatt gehen. Leuchtet eine Warnlampe, lass das Auto prüfen."),
    ], cta="Driveser bei Google Play holen", faq_title="Fragen und Antworten", back="Driveser Startseite"),
]

E = html.escape

def page(g):
    url = HOME + g["path"]; up = g["up"]
    schema = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}]
    sections = "\n".join(f'        <h2>{E(h)}</h2>\n        <ol>\n' + "\n".join(f"          <li>{E(s)}</li>" for s in steps) + "\n        </ol>" for h, steps in g["sections"])
    faq = "\n".join(f"        <h3>{E(q)}</h3>\n        <p>{E(a)}</p>" for q, a in g["faq"])
    return f"""<!doctype html>
<html lang="{g['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0b1017">
  <meta name="description" content="{E(g['description'])}">
  <meta property="og:title" content="{E(g['title'])} — Driveser">
  <meta property="og:description" content="{E(g['description'])}">
  <meta property="og:type" content="article">
  <link rel="canonical" href="{url}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{HOME}assets/driveser.png">
  <title>{E(g['title'])} — Driveser</title>
  <link rel="icon" href="{up}assets/driveser.png" type="image/png">
  <link rel="stylesheet" href="{up}assets/site.css">
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="masthead">
    <div class="wrap masthead-inner">
      <a class="brand" href="{up}" aria-label="Driveser home"><img src="{up}assets/driveser.png" width="36" height="36" alt="">Driveser</a>
      <nav aria-label="Main navigation"><a href="{up}#demo">Demo</a><a href="{up}adapter-guide/">Compatibility</a><a href="{up}#pro">Pricing</a></nav>
      <a class="button button-outline nav-action" href="{up}#demo">Try the demo</a>
    </div>
  </header>
  <main id="main">
    <section class="guide-hero">
      <div class="wrap">
        <p class="eyebrow"><span class="signal" aria-hidden="true"></span> {E(g['eyebrow'])}</p>
        <h1>{E(g['title'])}</h1>
        <p class="lead">{E(g['lead'])}</p>
      </div>
    </section>
    <div class="wrap guide-article">
{sections}
        <h2>{E(g['faq_title'])}</h2>
{faq}
        <p class="guide-cta"><a class="button button-primary" href="{E(PLAY)}">{E(g['cta'])}</a></p>
    </div>
  </main>
  <footer class="footer">
    <div class="wrap footer-inner">
      <a class="brand" href="{up}" aria-label="Driveser home"><img src="{up}assets/driveser.png" width="32" height="32" alt="">Driveser</a>
      <nav aria-label="Footer navigation"><a href="{up}">{E(g['back'])}</a><a href="{up}adapter-guide/">Compatibility</a></nav>
    </div>
  </footer>
</body>
</html>
"""

urls = [HOME, HOME + "adapter-guide/"]
for g in GUIDES:
    d = os.path.join("dist", g["path"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(g)); urls.append(HOME + g["path"])
open("dist/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
open("dist/robots.txt", "w").write(f"User-agent: *\nDisallow:\n\nSitemap: {HOME}sitemap.xml\n")
print("built", len(GUIDES), "guides")
