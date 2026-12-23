"""Texts and layout of the adapter guide, in English and German. Built by build_guides.py.

Shop links: put the full partner link for an adapter into its `shop` entry, per language. While an entry is empty the
page shows no link and no advertising notice. As soon as one is filled, every link is marked "Ad" / "Anzeige" right next
to it (German law wants the word at the link itself) and Amazon's partner sentence appears above the list."""
import html

E = html.escape

ADAPTERS = [
  dict(name="Veepeak BLE", tested=True, shop=dict(en="https://www.amazon.de/dp/B073XKQQQW?tag=driveser-21", de="https://www.amazon.de/dp/B073XKQQQW?tag=driveser-21"),
    en=dict(status="Used in our own test drives", connection="Bluetooth LE",
      note="The adapter we use ourselves, on a petrol BMW X4. Connect inside the app; don't pair it in the iPhone's Bluetooth settings."),
    de=dict(status="Bei unseren Testfahrten im Einsatz", connection="Bluetooth LE",
      note="Unser eigener Adapter, an einem BMW X4 mit Benzinmotor. Verbinde ihn in der App und nicht in den Bluetooth-Einstellungen des iPhones.")),
  dict(name="OBDLink CX", tested=False, shop=dict(en="https://www.amazon.de/dp/B08NFLL3NT?tag=driveser-21", de="https://www.amazon.de/dp/B08NFLL3NT?tag=driveser-21"),
    en=dict(status="Not tested by us", connection="Bluetooth LE",
      note="The maker lists iPhone and Android support and a low-power mode. It costs clearly more than a basic adapter."),
    de=dict(status="Von uns nicht getestet", connection="Bluetooth LE",
      note="Laut Hersteller für iPhone und Android, mit Stromsparmodus. Deutlich teurer als ein einfacher Adapter.")),
  dict(name="Vgate vLinker MC+", tested=False, shop=dict(en="https://www.amazon.de/dp/B088LW211V?tag=driveser-21", de="https://www.amazon.de/dp/B088LW211V?tag=driveser-21"),
    en=dict(status="Not tested by us", connection="Bluetooth LE (4.0 version)",
      note="The maker lists iPhone and Android support and the full ELM327 command set. It is sold in several versions, so check that yours says Bluetooth 4.0 or BLE."),
    de=dict(status="Von uns nicht getestet", connection="Bluetooth LE (Version 4.0)",
      note="Laut Hersteller für iPhone und Android, mit vollem ELM327-Befehlssatz. Es gibt mehrere Versionen: Achte auf Bluetooth 4.0 oder BLE.")),
  dict(name="Veepeak OBDCheck BLE+", tested=False, shop=dict(en="https://www.amazon.de/dp/B076XVQMVS?tag=driveser-21", de="https://www.amazon.de/dp/B076XVQMVS?tag=driveser-21"),
    en=dict(status="Not tested by us", connection="Bluetooth LE on iPhone, classic Bluetooth on Android",
      note="The bigger sibling of the adapter we use. The maker lists Bluetooth LE for iPhone and classic Bluetooth for Android. On an iPhone, connect inside the app."),
    de=dict(status="Von uns nicht getestet", connection="Bluetooth LE am iPhone, klassisches Bluetooth an Android",
      note="Das größere Modell unseres eigenen Adapters. Laut Hersteller Bluetooth LE für das iPhone und klassisches Bluetooth für Android. Am iPhone in der App verbinden.")),
  dict(name="Vgate iCar Pro Bluetooth 4.0", tested=False, shop=dict(en="https://www.amazon.de/dp/B071D8SYXN?tag=driveser-21", de="https://www.amazon.de/dp/B071D8SYXN?tag=driveser-21"),
    en=dict(status="Not tested by us", connection="Bluetooth LE (4.0 version)",
      note="A small, lower-priced adapter. The maker lists iPhone and Android support. There is also a Wi-Fi and an older Bluetooth version, so check that yours says Bluetooth 4.0 or BLE."),
    de=dict(status="Von uns nicht getestet", connection="Bluetooth LE (Version 4.0)",
      note="Ein kleiner, günstigerer Adapter. Laut Hersteller für iPhone und Android. Es gibt auch eine WLAN- und eine ältere Bluetooth-Version: Achte auf Bluetooth 4.0 oder BLE.")),
  dict(name="Vgate vLinker FD+", tested=False, shop=dict(en="https://www.amazon.de/dp/B08H8JHWP2?tag=driveser-21", de="https://www.amazon.de/dp/B08H8JHWP2?tag=driveser-21"),
    en=dict(status="Not tested by us", connection="Bluetooth LE (4.0 version)",
      note="The maker lists iPhone, Android and Windows support. It is built with Ford and Mazda owners in mind, and works as a normal OBD2 adapter on other cars."),
    de=dict(status="Von uns nicht getestet", connection="Bluetooth LE (Version 4.0)",
      note="Laut Hersteller für iPhone, Android und Windows. Gedacht vor allem für Ford und Mazda, an anderen Autos ein normaler OBD2-Adapter.")),
  dict(name="Veepeak Mini Bluetooth", tested=False, shop=dict(en="https://www.amazon.de/dp/B011NSX27A?tag=driveser-21", de="https://www.amazon.de/dp/B011NSX27A?tag=driveser-21"),
    en=dict(status="Not tested by us · Android only", connection="Classic Bluetooth",
      note="A low-priced adapter for Android phones. The maker says it does not work with iPhones. Pair it with the PIN when Android asks, usually 1234."),
    de=dict(status="Von uns nicht getestet · nur Android", connection="Klassisches Bluetooth",
      note="Ein günstiger Adapter für Android-Handys. Laut Hersteller nicht für das iPhone. Bei der Kopplung die PIN eingeben, meist 1234.")),
]

ADAPTER_PAGES = [
  dict(path="adapter-guide/", lang="en", up="../", script=True, eyebrow="Adapter guide",
    title="Which OBD2 adapter works with your phone?", title_tag="OBD2 adapter for iPhone and Android: which one fits",
    description="iPhone needs a Bluetooth LE or Wi-Fi OBD2 adapter, Android also takes classic Bluetooth. See which ELM327 adapters fit, what to avoid and how to connect.",
    lead="For an iPhone, choose an ELM327-compatible adapter with Bluetooth LE. The same adapter works on Android. Classic Bluetooth adapters, the ones that ask for a PIN, only work with Android.",
    check=dict(heading="Match your phone", phone="Phone", connection="Adapter connection", choose="Select a connection", wifi="Wi-Fi",
      classic="Classic Bluetooth (often uses a PIN)", locked="Adapter locked to its maker’s app", unknown="I’m not sure",
      start="Choose a connection type to see what Driveser supports.",
      note="Driveser checks that it recognizes your own adapter before it offers Pro."),
    matrix=dict(heading="Connection types", head=["Connection", "iPhone", "Android"], yes="Supported", no="Unsupported",
      rows=["Bluetooth LE", "Wi-Fi", "Classic Bluetooth", "Locked to maker’s app"],
      note="Your car must support OBD2. Available codes, sensors and vehicle systems depend on what the car reports."),
    list_heading="Adapters to look at",
    list_intro="Most of these use Bluetooth LE and fit iPhone and Android; the last one is for Android only. We only say “used” about an adapter we have connected to a real car. For the others we go by the maker’s own specifications.",
    disclosure="As an Amazon Associate I earn from qualifying purchases. If you buy through a link marked “Ad”, Driveser gets a commission and you pay the same price.",
    buy="View on Amazon", ad="Ad",
    lists=[
      ("Check before you buy", "ul", ["“ELM327-compatible” is in the description. Driveser and most other OBD2 apps need it.",
        "For an iPhone: “Bluetooth LE”, “BLE”, “Bluetooth 4.0” or higher, or Wi-Fi. If the seller only names Android and Windows, leave it.",
        "Bluetooth LE is easier than Wi-Fi. A Wi-Fi adapter takes over the phone’s Wi-Fi connection while you use it.",
        "Very cheap copies that report “ELM327 v2.1” often miss commands. Driveser works around what it can and tells you what it couldn’t read."]),
      ("What doesn’t work with Driveser", "ul", ["Adapters locked to their maker’s own app, such as BlueDriver, FIXD, Carly and OBDeleven.",
        "Classic Bluetooth adapters on an iPhone. They work on Android.",
        "USB and other cable adapters."]),
      ("How to connect", "ol", ["Plug the adapter into the OBD2 port, usually under the dashboard on the driver’s side.",
        "Switch the ignition on. The engine can stay off.",
        "Bluetooth LE: open Driveser and pick the adapter there. Classic Bluetooth on Android: enter the PIN when asked, usually 1234. Wi-Fi: join the adapter’s network in the phone’s settings first.",
        "Driveser tests the adapter and shows whether it works fully or with workarounds."]),
      ("If it won’t connect", "ul", ["Close every other OBD2 app, also on other phones. Most adapters talk to one app at a time.",
        "Check the ignition, and push the adapter all the way in. If its light stays off, the port may have no power.",
        "Allow Bluetooth for Driveser. On Android 11 and older, location must be on as well, because Android needs it to search for Bluetooth devices.",
        "On an iPhone, remove a Bluetooth LE adapter from the Bluetooth settings if you paired it there, then connect in the app."]),
    ],
    faq=[
      ("Why do I need an adapter? Can’t the app use CarPlay or Android Auto?", "CarPlay and Android Auto put phone apps on the car’s screen. They don’t give apps the car’s fault codes. Android Auto can share a few basics such as speed, fuel level and mileage, if the car provides them. The fault codes are stored in the car’s control units, for example the engine computer, and the standard way to read them is the OBD2 port. The adapter plugs in there, asks the car for the codes and sends the answers to your phone by Bluetooth or Wi-Fi."),
      ("Which OBD2 adapter works with an iPhone?", "One that is ELM327-compatible and connects by Bluetooth LE (also called BLE or Bluetooth 4.0 and higher) or Wi-Fi. Classic Bluetooth adapters that pair with a PIN don’t work with Driveser on an iPhone."),
      ("Can I use the same adapter on Android and iPhone?", "Yes, if it uses Bluetooth LE or Wi-Fi. Driveser supports both on both phones."),
      ("Can I leave the adapter plugged in?", "It draws a little power from the car battery. Unplug it if the car stands for several days, unless the maker says it has a sleep mode."),
      ("Does a more expensive adapter read more?", "For standard fault codes and live data, a good basic adapter is usually enough. Better adapters are faster and handle long answers more reliably, which matters for maker-specific data and electric-car batteries."),
      ("Can the adapter or Driveser change something in my car?", "Driveser only reads. It never clears codes or changes settings. Other apps may write to the car with the same adapter."),
    ], faq_title="Questions and answers", cta="Get Driveser on Google Play", demo="See a sample scan", home="../"),
  dict(path="de/obd2-adapter/", lang="de", up="../../", script=True, eyebrow="Adapter-Ratgeber",
    title="Welcher OBD2-Adapter passt zu deinem Handy?", title_tag="OBD2-Adapter für iPhone und Android: welcher passt",
    description="Das iPhone braucht einen OBD2-Adapter mit Bluetooth LE oder WLAN, Android kann auch klassisches Bluetooth. Welche ELM327-Adapter passen und wie du sie verbindest.",
    lead="Fürs iPhone nimmst du einen ELM327-kompatiblen Adapter mit Bluetooth LE. Derselbe Adapter läuft auch mit Android. Klassische Bluetooth-Adapter, die nach einer PIN fragen, gehen nur mit Android.",
    check=dict(heading="Passt er zu deinem Handy?", phone="Handy", connection="Verbindung des Adapters", choose="Verbindung auswählen", wifi="WLAN",
      classic="Klassisches Bluetooth (oft mit PIN)", locked="Adapter nur für die App des Herstellers", unknown="Ich bin nicht sicher",
      start="Wähle eine Verbindung, um zu sehen, was Driveser unterstützt.",
      note="Driveser prüft zuerst, ob es deinen Adapter erkennt, und bietet dir erst dann Pro an."),
    matrix=dict(heading="Verbindungsarten", head=["Verbindung", "iPhone", "Android"], yes="Geht", no="Geht nicht",
      rows=["Bluetooth LE", "WLAN", "Klassisches Bluetooth", "Nur für Hersteller-App"],
      note="Dein Auto muss OBD2 unterstützen. Welche Codes, Sensoren und Systeme du siehst, hängt davon ab, was das Auto meldet."),
    list_heading="Adapter zur Auswahl",
    list_intro="Die meisten nutzen Bluetooth LE und passen zu iPhone und Android, der letzte nur zu Android. „Im Einsatz“ schreiben wir nur, wenn wir den Adapter selbst an einem echten Auto benutzt haben. Bei den anderen verlassen wir uns auf die Angaben des Herstellers.",
    disclosure="Als Amazon-Partner verdiene ich an qualifizierten Verkäufen. Kaufst du über einen Link mit dem Hinweis „Anzeige“, bekommt Driveser eine Provision. Für dich bleibt der Preis gleich.",
    buy="Bei Amazon ansehen", ad="Anzeige",
    lists=[
      ("Darauf solltest du beim Kauf achten", "ul", ["In der Beschreibung steht „ELM327-kompatibel“. Das brauchen Driveser und die meisten anderen OBD2-Apps.",
        "Fürs iPhone: „Bluetooth LE“, „BLE“, „Bluetooth 4.0“ oder höher, oder WLAN. Nennt der Verkäufer nur Android und Windows, lass ihn liegen.",
        "Bluetooth LE ist bequemer als WLAN. Ein WLAN-Adapter belegt die WLAN-Verbindung des Handys, solange du ihn benutzt.",
        "Sehr billigen Kopien, die sich als „ELM327 v2.1“ melden, fehlen oft Befehle. Driveser umgeht das, soweit es geht, und sagt dir, was es nicht lesen konnte."]),
      ("Was mit Driveser nicht funktioniert", "ul", ["Adapter, die nur mit der App ihres Herstellers laufen, etwa BlueDriver, FIXD, Carly und OBDeleven.",
        "Klassische Bluetooth-Adapter am iPhone. Mit Android gehen sie.",
        "USB- und andere Kabeladapter."]),
      ("So verbindest du den Adapter", "ol", ["Steck den Adapter in die OBD2-Buchse. Sie sitzt meist unter dem Armaturenbrett auf der Fahrerseite.",
        "Schalte die Zündung ein. Der Motor kann aus bleiben.",
        "Bluetooth LE: Driveser öffnen und den Adapter dort auswählen. Klassisches Bluetooth mit Android: PIN eingeben, meist 1234. WLAN: zuerst in den Handy-Einstellungen mit dem Netz des Adapters verbinden.",
        "Driveser testet den Adapter und zeigt, ob er voll oder mit Einschränkungen funktioniert."]),
      ("Wenn die Verbindung nicht klappt", "ul", ["Schließ alle anderen OBD2-Apps, auch auf anderen Handys. Die meisten Adapter sprechen nur mit einer App gleichzeitig.",
        "Prüf die Zündung und steck den Adapter ganz hinein. Bleibt sein Licht aus, hat die Buchse vielleicht keinen Strom.",
        "Erlaube Driveser den Zugriff auf Bluetooth. Bis Android 11 muss auch der Standort an sein, weil Android ihn für die Bluetooth-Suche verlangt.",
        "Hast du einen Bluetooth-LE-Adapter in den Bluetooth-Einstellungen des iPhones gekoppelt, entferne ihn dort und verbinde ihn in der App."]),
    ],
    faq=[
      ("Warum brauche ich einen Adapter? Geht das nicht über CarPlay oder Android Auto?", "CarPlay und Android Auto bringen Handy-Apps auf den Bildschirm im Auto. Die Fehlercodes des Autos geben sie nicht an Apps weiter. Android Auto kann ein paar Grunddaten wie Geschwindigkeit, Tankfüllung und Kilometerstand teilen, wenn das Auto sie liefert. Die Fehlercodes liegen in den Steuergeräten, zum Beispiel im Motorsteuergerät, und der übliche Weg dorthin ist die OBD2-Buchse. Dort steckt der Adapter, fragt die Codes ab und schickt die Antworten per Bluetooth oder WLAN an dein Handy."),
      ("Welcher OBD2-Adapter funktioniert mit dem iPhone?", "Ein ELM327-kompatibler Adapter mit Bluetooth LE (auch BLE oder Bluetooth 4.0 und höher genannt) oder WLAN. Klassische Bluetooth-Adapter mit PIN funktionieren mit Driveser am iPhone nicht."),
      ("Kann ich denselben Adapter mit Android und iPhone nutzen?", "Ja, wenn er Bluetooth LE oder WLAN hat. Driveser unterstützt beides auf beiden Handys."),
      ("Kann der Adapter im Auto stecken bleiben?", "Er zieht etwas Strom aus der Autobatterie. Zieh ihn ab, wenn das Auto mehrere Tage steht, außer der Hersteller nennt einen Ruhemodus."),
      ("Liest ein teurerer Adapter mehr aus?", "Für genormte Fehlercodes und Live-Daten reicht meist ein guter einfacher Adapter. Bessere Adapter sind schneller und übertragen lange Antworten zuverlässiger. Das hilft bei herstellerspezifischen Daten und bei Batterien von Elektroautos."),
      ("Kann der Adapter oder Driveser etwas am Auto verändern?", "Driveser liest nur. Es löscht keine Codes und ändert keine Einstellungen. Andere Apps können mit demselben Adapter auch ins Auto schreiben."),
    ], faq_title="Fragen und Antworten", cta="Driveser bei Google Play holen", demo="Beispiel-Scan ansehen", home="../"),
]


def adapter_card(adapter, g):
    text = adapter[g["lang"]]; link = adapter["shop"][g["lang"]]
    status = "adapter-status adapter-tested" if adapter["tested"] else "adapter-status"
    shop = f"""
            <p class="adapter-shop"><a class="button button-outline" href="{E(link)}" rel="sponsored nofollow noopener">{E(g['buy'])}</a> <strong>{E(g['ad'])}</strong></p>""" if link else ""
    return f"""          <li>
            <h3>{E(adapter['name'])}</h3>
            <p class="{status}">{E(text['status'])}</p>
            <p>{E(text['connection'])} · iPhone · Android</p>
            <p>{E(text['note'])}</p>{shop}
          </li>"""


def adapter_body(g, faq_html, play):
    c = g["check"]; m = g["matrix"]
    supported = [(True, True), (True, True), (False, True), (False, False)]
    rows = "\n".join(f'            <tr><th scope="row">{E(name)}</th>' + "".join(f"<td>{E(m['yes'] if ok else m['no'])}</td>" for ok in phones) + "</tr>"
                     for name, phones in zip(m["rows"], supported))
    options = "\n".join(f'            <option value="{v}">{E(t)}</option>' for v, t in [("", c["choose"]), ("ble", "Bluetooth Low Energy (BLE)"),
                        ("wifi", c["wifi"]), ("classic", c["classic"]), ("locked", c["locked"]), ("unknown", c["unknown"])])
    cards = "\n".join(adapter_card(a, g) for a in ADAPTERS)
    has_links = any(a["shop"][g["lang"]] for a in ADAPTERS)
    disclosure = f'\n        <p class="adapter-disclosure"><strong>{E(g["ad"])}:</strong> {E(g["disclosure"])}</p>' if has_links else ""
    lists = "\n".join(f"        <h2>{E(h)}</h2>\n        <{tag}>\n" + "\n".join(f"          <li>{E(i)}</li>" for i in items) + f"\n        </{tag}>"
                      for h, tag, items in g["lists"])
    return f"""    <div class="wrap guide-body">
      <section aria-labelledby="checker-heading" class="guide-checker">
        <h2 id="checker-heading">{E(c['heading'])}</h2>
        <form data-adapter-check hidden>
          <label for="platform">{E(c['phone'])}</label>
          <select id="platform" name="platform">
            <option value="iphone">iPhone</option>
            <option value="android">Android</option>
          </select>
          <label for="adapter">{E(c['connection'])}</label>
          <select id="adapter" name="adapter">
{options}
          </select>
          <p class="guide-result" role="status" aria-live="polite">{E(c['start'])}</p>
        </form>
        <p class="guide-footnote">{E(c['note'])}</p>
      </section>
      <section aria-labelledby="connections-heading">
        <h2 id="connections-heading">{E(m['heading'])}</h2>
        <table class="matrix">
          <thead><tr>{"".join(f'<th scope="col">{E(h)}</th>' for h in m['head'])}</tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
        <p class="guide-footnote">{E(m['note'])}</p>
      </section>
    </div>
    <div class="wrap guide-article adapter-article">
        <h2>{E(g['list_heading'])}</h2>
        <p>{E(g['list_intro'])}</p>{disclosure}
        <ul class="adapter-list" role="list">
{cards}
        </ul>
{lists}
        <h2>{E(g['faq_title'])}</h2>
{faq_html(g['faq'])}
        <p class="guide-cta actions"><a class="button button-primary" href="{E(play)}">{E(g['cta'])}</a><a class="button button-outline" href="{g['home']}#demo">{E(g['demo'])}</a></p>
    </div>"""
