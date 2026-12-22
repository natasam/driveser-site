"""Texts and layout of the fault-code pages, in English and German. Built by build_guides.py.

Each code: name, short answer, driving advice, causes (likeliest first), first checks, what to ask the workshop, related
codes. Add a code only with its own useful text; pages that only repeat a definition do more harm than good in search."""
import html

E = html.escape

CODES = {
"P0420": dict(related=["P0171", "P0300"],
  en=dict(name="Catalytic converter below its expected efficiency (bank 1)",
    short="The car compares the oxygen sensors before and after the catalytic converter. P0420 means the readings suggest that the converter cleans the exhaust less well than it should.",
    drive="Usually yes, for a short time, if the car runs normally and the light is steady. Have it checked soon: a misfire or oil in the exhaust can damage the converter further. If the light flashes, ease off and get the car to a workshop.",
    causes=["A worn or damaged catalytic converter", "A leak in the exhaust near the oxygen sensors", "A faulty oxygen sensor or damaged wiring", "Misfires, a wrong fuel mixture or burning oil that has harmed the converter"],
    checks=["Read all codes. Fix misfire or mixture codes such as P0300 or P0171 first.", "Listen for an exhaust leak, best on a cold start.", "Compare both oxygen sensors in the live data, if your car shows them."],
    ask="Did you test for exhaust leaks and check the oxygen sensors before recommending a new converter?",
    extra=("Do I need a new catalytic converter for P0420?", "Not always. The converter is the most common cause, but an exhaust leak or a faulty sensor can set the same code. Ask for a diagnosis before you pay for a new one.")),
  de=dict(name="Katalysator reinigt schlechter als erwartet (Bank 1)",
    short="Das Auto vergleicht die Lambdasonden vor und nach dem Katalysator. P0420 heißt: Die Werte deuten darauf hin, dass der Katalysator die Abgase schlechter reinigt, als er sollte.",
    drive="Meist ja, für kurze Zeit, wenn das Auto normal läuft und die Leuchte dauerhaft leuchtet. Lass es bald prüfen: Zündaussetzer oder Öl im Abgas können den Katalysator weiter schädigen. Blinkt die Leuchte, nimm Gas weg und bring das Auto in die Werkstatt.",
    causes=["Verschlissener oder beschädigter Katalysator", "Undichte Stelle im Auspuff in der Nähe der Lambdasonden", "Defekte Lambdasonde oder beschädigtes Kabel", "Zündaussetzer, falsches Gemisch oder verbranntes Öl, das dem Katalysator geschadet hat"],
    checks=["Lies alle Codes aus. Codes für Zündaussetzer oder Gemisch wie P0300 oder P0171 zuerst beheben.", "Achte auf Geräusche einer undichten Auspuffanlage, am besten beim Kaltstart.", "Vergleiche beide Lambdasonden in den Live-Daten, falls dein Auto sie anzeigt."],
    ask="Haben Sie den Auspuff auf Lecks und die Lambdasonden geprüft, bevor Sie einen neuen Katalysator empfehlen?",
    extra=("Brauche ich bei P0420 einen neuen Katalysator?", "Nicht immer. Der Katalysator ist die häufigste Ursache, aber auch ein Leck im Auspuff oder eine defekte Sonde kann den Code auslösen. Lass die Ursache klären, bevor du einen neuen bezahlst."))),
"P0171": dict(related=["P0101", "P0300", "P0420"],
  en=dict(name="Fuel mixture too lean (bank 1)",
    short="The engine gets too much air or too little fuel on bank 1, the side with cylinder 1. The car has added extra fuel to compensate and has reached its limit.",
    drive="Usually yes, for a short time, if the engine runs smoothly. Don't leave it for long: a lean mixture can cause misfires. If the engine stumbles, loses power or the light flashes, drive only as far as you must.",
    causes=["Air leaking in after the air-flow sensor, for example through a cracked hose or a gasket", "A dirty or faulty air-flow sensor", "Low fuel pressure from a weak pump or a blocked filter", "Dirty fuel injectors"],
    checks=["Look at the intake hoses for cracks and loose clamps.", "Listen for hissing with the engine idling.", "Look at the fuel trims in the live data. Clearly positive values mean the car is adding fuel."],
    ask="Did you check for intake leaks and measure the fuel pressure?",
    extra=("What is the difference between P0171 and P0174?", "Both mean a lean mixture. P0171 is for bank 1, P0174 for bank 2, the second group of cylinders. If both appear together, look for a cause that affects the whole engine, such as the air-flow sensor or the fuel pressure.")),
  de=dict(name="Gemisch zu mager (Bank 1)",
    short="Der Motor bekommt auf Bank 1, der Seite mit Zylinder 1, zu viel Luft oder zu wenig Kraftstoff. Das Auto hat mehr Kraftstoff eingespritzt, um das auszugleichen, und ist am Limit.",
    drive="Meist ja, für kurze Zeit, wenn der Motor rund läuft. Warte aber nicht lange, denn ein mageres Gemisch kann Zündaussetzer verursachen. Ruckelt der Motor, fehlt Leistung oder blinkt die Leuchte, fahr nur so weit wie nötig.",
    causes=["Falschluft hinter dem Luftmassenmesser, etwa durch einen rissigen Schlauch oder eine Dichtung", "Verschmutzter oder defekter Luftmassenmesser", "Zu wenig Kraftstoffdruck durch eine schwache Pumpe oder einen verstopften Filter", "Verschmutzte Einspritzdüsen"],
    checks=["Sieh dir die Ansaugschläuche an: Risse, lose Schellen?", "Achte im Leerlauf auf ein Zischen.", "Sieh dir die Gemischkorrektur in den Live-Daten an. Deutlich positive Werte heißen, dass das Auto Kraftstoff zugibt."],
    ask="Haben Sie nach Falschluft gesucht und den Kraftstoffdruck gemessen?",
    extra=("Was ist der Unterschied zwischen P0171 und P0174?", "Beide stehen für ein mageres Gemisch. P0171 betrifft Bank 1, P0174 die zweite Zylinderbank. Treten beide zusammen auf, suche nach einer Ursache für den ganzen Motor, etwa am Luftmassenmesser oder beim Kraftstoffdruck."))),
"P0300": dict(related=["P0171", "P0340", "P0420"],
  en=dict(name="Misfires in several cylinders",
    short="Some cylinders didn't burn their fuel properly, and the car can't pin it on one cylinder. If it can, you see a code from P0301 to P0312 instead, where the last digits are the cylinder number.",
    drive="Only as far as you must. Unburned fuel can overheat and destroy the catalytic converter. If the light flashes or the engine shakes badly, ease off and get the car to a workshop as soon as you can.",
    causes=["Worn spark plugs or a failing ignition coil (petrol engines)", "Air leaking into the intake", "Low fuel pressure or dirty injectors", "Bad fuel, or low compression in the engine"],
    checks=["Note when it shakes: cold, at idle or under load. That helps the workshop most.", "Check when the spark plugs were last changed.", "See whether P0171 or another code came with it, because that often points to the cause."],
    ask="Which cylinders show misfire counts, and what did you test on them?",
    extra=("Why does the check engine light flash?", "A flashing light usually means misfires that can damage the catalytic converter right now. Ease off the accelerator, avoid high revs and follow the car's manual.")),
  de=dict(name="Zündaussetzer in mehreren Zylindern",
    short="In einigen Zylindern ist der Kraftstoff nicht richtig verbrannt, und das Auto kann es keinem einzelnen Zylinder zuordnen. Sonst siehst du einen Code von P0301 bis P0312. Die letzten Ziffern sind dann die Nummer des Zylinders.",
    drive="Nur so weit wie nötig. Unverbrannter Kraftstoff kann den Katalysator überhitzen und zerstören. Blinkt die Leuchte oder schüttelt sich der Motor stark, nimm Gas weg und bring das Auto so bald wie möglich in die Werkstatt.",
    causes=["Verschlissene Zündkerzen oder eine defekte Zündspule (Benziner)", "Falschluft im Ansaugtrakt", "Zu wenig Kraftstoffdruck oder verschmutzte Einspritzdüsen", "Schlechter Kraftstoff oder zu wenig Kompression im Motor"],
    checks=["Merk dir, wann der Motor ruckelt: kalt, im Leerlauf oder unter Last. Das hilft der Werkstatt am meisten.", "Sieh nach, wann die Zündkerzen zuletzt gewechselt wurden.", "Prüfe, ob P0171 oder ein anderer Code dabei ist. Er führt oft zur Ursache."],
    ask="Welche Zylinder zeigen Aussetzer, und was haben Sie dort geprüft?",
    extra=("Warum blinkt die Motorkontrollleuchte?", "Blinken heißt meist: Zündaussetzer, die dem Katalysator gerade schaden können. Nimm Gas weg, vermeide hohe Drehzahlen und halte dich an die Betriebsanleitung."))),
"P0299": dict(related=["P0101", "P0401", "P2463"],
  en=dict(name="Turbo pressure too low",
    short="The turbo or supercharger built up less pressure than the engine computer asked for. You often notice it as missing power.",
    drive="Drive gently to a workshop if the car runs normally otherwise. Stop if you hear new grinding or whistling from the turbo, see heavy smoke or the oil warning comes on, because a failing turbo can damage the engine.",
    causes=["A split or loose hose between turbo and engine", "A sticking turbo control (wastegate or adjustable vanes) or its vacuum line", "A faulty boost pressure sensor", "A worn turbo, sometimes after low oil pressure"],
    checks=["Check the oil level.", "Look at the large air hoses for splits, oil traces and loose clamps.", "Look for other codes, such as air-flow or exhaust recirculation codes."],
    ask="Can you compare requested and measured boost pressure, and test the hoses for leaks before replacing the turbo?",
    extra=("Does P0299 mean my turbo is broken?", "No. A split hose, a vacuum leak or a sensor can cause the same code and costs far less. Have those checked first.")),
  de=dict(name="Ladedruck zu niedrig",
    short="Der Turbolader oder Kompressor hat weniger Druck aufgebaut, als das Motorsteuergerät verlangt hat. Oft merkst du es an fehlender Leistung.",
    drive="Fahr vorsichtig in die Werkstatt, wenn das Auto sonst normal läuft. Halte an, wenn der Turbo neu schleift oder pfeift, viel Rauch kommt oder die Ölwarnung angeht. Ein defekter Turbo kann den Motor beschädigen.",
    causes=["Gerissener oder loser Schlauch zwischen Turbo und Motor", "Schwergängige Ladedruckregelung (Wastegate oder verstellbare Schaufeln) oder ihre Unterdruckleitung", "Defekter Ladedrucksensor", "Verschlissener Turbo, manchmal nach zu wenig Öldruck"],
    checks=["Prüfe den Ölstand.", "Sieh dir die großen Luftschläuche an: Risse, Ölspuren, lose Schellen?", "Achte auf weitere Codes, etwa zum Luftmassenmesser oder zur Abgasrückführung."],
    ask="Können Sie Soll- und Ist-Ladedruck vergleichen und die Schläuche auf Lecks prüfen, bevor der Turbo getauscht wird?",
    extra=("Ist bei P0299 der Turbo kaputt?", "Nicht unbedingt. Ein gerissener Schlauch, ein Leck im Unterdruck oder ein Sensor kann denselben Code auslösen und kostet viel weniger. Lass das zuerst prüfen."))),
"P0401": dict(related=["P0101", "P0299", "P2463"],
  en=dict(name="Exhaust gas recirculation: flow too low",
    short="The EGR system sends some exhaust back into the engine to lower emissions. P0401 means less exhaust flows back than expected, often because soot has narrowed the path.",
    drive="Usually yes, gently, if the car runs normally. Book a workshop soon. If the engine knocks, loses clear power or goes into limp mode, drive only as far as you must.",
    causes=["Soot or carbon in the EGR valve or its channels", "An EGR valve that sticks or has failed", "A vacuum hose, control valve or cable with a fault", "A sensor that measures the flow wrongly"],
    checks=["Look for other codes that came with it.", "Think about how the car is used. Many short trips let soot build up faster.", "Look for loose plugs or hoses around the valve, with the engine off and cold."],
    ask="Is the valve faulty, or are the valve and its channels only blocked with soot and can be cleaned?",
    extra=("Can the EGR valve be cleaned?", "Often, if soot is the only problem. A valve with an electrical or mechanical fault has to be replaced. Ask the workshop to test it first.")),
  de=dict(name="Abgasrückführung (AGR): Durchfluss zu gering",
    short="Die Abgasrückführung leitet einen Teil der Abgase zurück in den Motor, damit weniger Schadstoffe entstehen. P0401 heißt: Es fließt weniger zurück als erwartet, oft weil Ruß den Weg verengt hat.",
    drive="Meist ja, mit wenig Gas, wenn das Auto normal läuft. Mach bald einen Werkstatttermin. Klopft der Motor, fehlt deutlich Leistung oder geht er in den Notlauf, fahr nur so weit wie nötig.",
    causes=["Ruß im AGR-Ventil oder in den Kanälen", "AGR-Ventil klemmt oder ist defekt", "Fehler an Unterdruckschlauch, Steuerventil oder Kabel", "Sensor misst den Durchfluss falsch"],
    checks=["Achte auf weitere Codes, die dazu gespeichert sind.", "Überlege, wie du das Auto nutzt. Bei vielen Kurzstrecken sammelt sich Ruß schneller an.", "Sieh bei kaltem, ausgeschaltetem Motor nach losen Steckern oder Schläuchen am Ventil."],
    ask="Ist das Ventil defekt, oder sind Ventil und Kanäle nur verrußt und lassen sich reinigen?",
    extra=("Kann man das AGR-Ventil reinigen?", "Oft ja, wenn nur Ruß das Problem ist. Ein Ventil mit elektrischem oder mechanischem Defekt muss ersetzt werden. Lass es zuerst prüfen."))),
"P2463": dict(related=["P0299", "P0401"],
  en=dict(name="Too much soot in the diesel particulate filter",
    short="The diesel particulate filter (DPF) holds more soot than the car can accept. Normally the filter burns the soot off by itself. Here that didn't happen often enough or didn't finish.",
    drive="Act quickly. Your manual says whether a longer drive at steady speed can still clean the filter. If the car is in limp mode or several lights are on, go straight to a workshop. The fuller the filter gets, the fewer ways are left to save it.",
    causes=["Many short trips, so the filter never gets hot enough to clean itself", "Another fault that blocks the cleaning, such as an exhaust temperature sensor", "A faulty pressure sensor or its hoses", "A turbo or EGR problem that makes extra soot"],
    checks=["Read all codes. Another fault is often the reason the filter can't clean itself.", "Check the oil level. If it has risen, diesel may have got into the oil, so have it checked before you drive on.", "Look at the filter readings and the distance between cleanings, if your diesel reports them."],
    ask="What stopped the filter from cleaning itself, and is a workshop cleaning still possible?",
    extra=("Will a motorway drive clean the filter?", "It can, while the filter is only partly full and the car still allows cleaning. Once P2463 is stored, some cars block it and need a workshop. Follow the manual.")),
  de=dict(name="Zu viel Ruß im Dieselpartikelfilter",
    short="Im Dieselpartikelfilter (DPF) steckt mehr Ruß, als das Auto zulässt. Normalerweise brennt der Filter den Ruß selbst frei. Hier ist das zu selten passiert oder nicht fertig geworden.",
    drive="Handle schnell. In der Betriebsanleitung steht, ob eine längere Fahrt mit gleichmäßigem Tempo den Filter noch reinigen kann. Im Notlauf oder bei mehreren Warnleuchten fahr direkt in die Werkstatt. Je voller der Filter wird, desto weniger Möglichkeiten bleiben, ihn zu retten.",
    causes=["Viele Kurzstrecken, sodass der Filter nie heiß genug wird, um sich zu reinigen", "Ein anderer Fehler blockiert die Reinigung, etwa ein Abgastemperatursensor", "Defekter Drucksensor oder seine Schläuche", "Problem an Turbo oder Abgasrückführung, durch das mehr Ruß entsteht"],
    checks=["Lies alle Codes aus. Oft verhindert ein anderer Fehler die Reinigung.", "Prüfe den Ölstand. Ist er gestiegen, kann Diesel im Öl sein. Lass das prüfen, bevor du weiterfährst.", "Sieh dir die Filterwerte und die Strecke zwischen den Reinigungen an, falls dein Diesel sie meldet."],
    ask="Was hat die Reinigung des Filters verhindert, und kann die Werkstatt ihn noch freibrennen oder reinigen?",
    extra=("Hilft eine Fahrt auf der Autobahn?", "Sie kann helfen, solange der Filter nur teilweise voll ist und das Auto die Reinigung noch zulässt. Ist P2463 gespeichert, sperren manche Autos sie, und nur die Werkstatt kann helfen. Halte dich an die Betriebsanleitung."))),
"P0128": dict(related=["P0171"],
  en=dict(name="Engine doesn't reach its normal temperature",
    short="The coolant stayed colder than the car expected after the start. The usual reason is a thermostat that is stuck open.",
    drive="Usually yes. The engine uses more fuel and wears faster when it stays cold, and the heating may be weak, so have it fixed in the next weeks. Stop at once if the temperature climbs too high.",
    causes=["A thermostat stuck open", "Too little coolant", "A faulty coolant temperature sensor or its cable"],
    checks=["Check the coolant level, only with a cold engine.", "Watch the coolant temperature in the live data. Most engines settle at roughly 80 to 105 °C after a while.", "Notice whether the heating stays lukewarm."],
    ask="Did you confirm the temperature with a second measurement before replacing the thermostat?",
    extra=("Can cold weather cause P0128?", "Cold weather can bring it out sooner, but a healthy thermostat should still let the engine warm up. If the code comes back, have the thermostat checked.")),
  de=dict(name="Motor wird nicht richtig warm",
    short="Das Kühlmittel blieb nach dem Start kälter, als das Auto erwartet hat. Der übliche Grund ist ein Thermostat, das offen klemmt.",
    drive="Meist ja. Ein kalter Motor braucht mehr Kraftstoff und verschleißt schneller, und die Heizung kann schwach sein. Lass es in den nächsten Wochen reparieren. Halte sofort an, wenn die Temperatur zu hoch steigt.",
    causes=["Thermostat klemmt offen", "Zu wenig Kühlmittel", "Defekter Kühlmitteltemperatursensor oder sein Kabel"],
    checks=["Prüfe den Kühlmittelstand, nur bei kaltem Motor.", "Beobachte die Kühlmitteltemperatur in den Live-Daten. Die meisten Motoren pendeln sich nach einer Weile bei etwa 80 bis 105 °C ein.", "Achte darauf, ob die Heizung nur lauwarm wird."],
    ask="Haben Sie die Temperatur mit einer zweiten Messung bestätigt, bevor das Thermostat getauscht wird?",
    extra=("Kann Kälte P0128 auslösen?", "Kaltes Wetter kann den Fehler früher zeigen, aber mit einem gesunden Thermostat sollte der Motor trotzdem warm werden. Kommt der Code wieder, lass das Thermostat prüfen."))),
"P0455": dict(related=["P0171"],
  en=dict(name="Large leak in the fuel vapour system",
    short="Petrol cars catch fuel vapour from the tank and burn it in the engine (the EVAP system). P0455 means the car found a large leak in it. Often the fuel cap is loose.",
    drive="Usually yes, because it doesn't affect how the car drives. If you smell petrol or see a leak under the car, don't drive and have it checked at once.",
    causes=["A loose, damaged or missing fuel cap", "A cracked or loose vapour hose", "A vent or purge valve that doesn't close", "A damaged charcoal canister"],
    checks=["Tighten the fuel cap until it clicks, and look at its rubber seal.", "Drive normally for some days. The car repeats its own test, and the light can go out by itself if the cap was the cause.", "If the code comes back, a workshop can find the leak with a smoke test."],
    ask="Can you find the leak with a smoke test before replacing parts?",
    extra=("How long until the light goes out after tightening the cap?", "It depends on the car. The car has to pass its own test on several drives, which can take days or longer.")),
  de=dict(name="Großes Leck in der Tankentlüftung",
    short="Benziner fangen Kraftstoffdämpfe aus dem Tank auf und verbrennen sie im Motor (EVAP-System). P0455 heißt: Das Auto hat dort ein großes Leck erkannt. Oft sitzt nur der Tankdeckel nicht fest.",
    drive="Meist ja, denn das Fahrverhalten ändert sich nicht. Riecht es nach Benzin oder tropft etwas unter dem Auto, fahr nicht und lass es sofort prüfen.",
    causes=["Loser, beschädigter oder fehlender Tankdeckel", "Rissiger oder loser Schlauch der Tankentlüftung", "Entlüftungsventil, das nicht schließt", "Beschädigter Aktivkohlefilter"],
    checks=["Dreh den Tankdeckel zu, bis er klickt, und sieh dir die Gummidichtung an.", "Fahr einige Tage normal weiter. Das Auto wiederholt seinen Selbsttest, und die Leuchte kann von selbst ausgehen, wenn es am Deckel lag.", "Kommt der Code wieder, findet die Werkstatt das Leck mit einem Rauchtest."],
    ask="Können Sie das Leck mit einem Rauchtest suchen, bevor Teile getauscht werden?",
    extra=("Wann geht die Leuchte aus, wenn der Tankdeckel wieder fest ist?", "Das hängt vom Auto ab. Es muss seinen Selbsttest auf mehreren Fahrten bestehen, und das kann Tage oder länger dauern."))),
"P0101": dict(related=["P0171", "P0299", "P0401"],
  en=dict(name="Air-flow sensor reading doesn't fit",
    short="The air-flow sensor measures how much air enters the engine. P0101 means its value doesn't match what the car expects from engine speed and load.",
    drive="Usually yes, for a short time, if the engine runs smoothly. If it stalls, smokes or loses power, drive only as far as you must.",
    causes=["Dirt or oil on the air-flow sensor, sometimes from an oiled sports filter", "A cracked or loose intake hose", "A blocked air filter", "A faulty sensor, plug or cable"],
    checks=["Check the air filter and whether its housing is closed properly.", "Look at the hose between the filter and the engine for cracks.", "Read all codes. P0171 at the same time often points to an air leak."],
    ask="Did you check for intake leaks and look at the sensor's live value before replacing it?",
    extra=("Can I clean the air-flow sensor myself?", "Often, with a spray made for air-flow sensors and the ignition off. Never touch the fine wire or use brake cleaner. If the code comes back, have the sensor and the hoses checked.")),
  de=dict(name="Luftmassenmesser: Wert passt nicht",
    short="Der Luftmassenmesser misst, wie viel Luft in den Motor strömt. P0101 heißt: Sein Wert passt nicht zu dem, was das Auto bei dieser Drehzahl und Last erwartet.",
    drive="Meist ja, für kurze Zeit, wenn der Motor rund läuft. Geht er aus, raucht er oder fehlt Leistung, fahr nur so weit wie nötig.",
    causes=["Schmutz oder Öl auf dem Luftmassenmesser, manchmal durch einen geölten Sportluftfilter", "Rissiger oder loser Ansaugschlauch", "Verstopfter Luftfilter", "Defekter Sensor, Stecker oder Kabel"],
    checks=["Prüfe den Luftfilter und ob sein Gehäuse richtig geschlossen ist.", "Sieh dir den Schlauch zwischen Filter und Motor auf Risse an.", "Lies alle Codes aus. P0171 zur gleichen Zeit deutet oft auf Falschluft hin."],
    ask="Haben Sie nach Falschluft gesucht und den Live-Wert des Sensors angesehen, bevor er getauscht wird?",
    extra=("Kann ich den Luftmassenmesser selbst reinigen?", "Oft ja, mit einem Spray speziell für Luftmassenmesser und bei ausgeschalteter Zündung. Berühre nie den feinen Draht und nimm keinen Bremsenreiniger. Kommt der Code wieder, lass Sensor und Schläuche prüfen."))),
"P0340": dict(related=["P0300"],
  en=dict(name="Camshaft position sensor: signal problem",
    short="The camshaft sensor tells the engine computer when to inject fuel and fire the spark plugs. P0340 means its signal is missing or doesn't make sense.",
    drive="Better not, except to reach a workshop. The engine can stall while you drive or refuse to start again.",
    causes=["A faulty camshaft position sensor", "A loose plug, or a damaged or oily cable", "A stretched timing chain or a belt that has jumped (less common)"],
    checks=["Note whether the car starts badly, stalls or runs roughly.", "With the engine off, look at whether the sensor's plug is tight and free of oil.", "Look for crankshaft or timing codes such as P0335 or P0016. Together they can point to the timing chain or belt."],
    ask="Did you test the cable and the timing before replacing the sensor?",
    extra=("Will a new sensor fix P0340?", "Often, but not always. A damaged cable or a timing problem sets the same code, so have both checked first.")),
  de=dict(name="Nockenwellensensor: Problem mit dem Signal",
    short="Der Nockenwellensensor sagt dem Motorsteuergerät, wann es einspritzen und zünden soll. P0340 heißt: Das Signal fehlt oder ergibt keinen Sinn.",
    drive="Besser nicht, außer bis zur Werkstatt. Der Motor kann während der Fahrt ausgehen oder nicht mehr anspringen.",
    causes=["Defekter Nockenwellensensor", "Loser Stecker oder beschädigtes oder veröltes Kabel", "Gelängte Steuerkette oder übersprungener Zahnriemen (seltener)"],
    checks=["Merk dir, ob das Auto schlecht anspringt, ausgeht oder unrund läuft.", "Sieh bei ausgeschaltetem Motor nach, ob der Stecker am Sensor fest sitzt und frei von Öl ist.", "Achte auf Codes zu Kurbelwelle oder Steuerzeiten wie P0335 oder P0016. Zusammen können sie auf Steuerkette oder Zahnriemen hinweisen."],
    ask="Haben Sie das Kabel und die Steuerzeiten geprüft, bevor der Sensor getauscht wird?",
    extra=("Behebt ein neuer Sensor den Fehler P0340?", "Oft, aber nicht immer. Ein beschädigtes Kabel oder falsche Steuerzeiten lösen denselben Code aus. Lass beides zuerst prüfen."))),
}

TEXT = {
  "en": dict(root="codes/", up="../../", index_up="../", eyebrow="Fault code", title="{code}: {name}", tag="{code}: meaning, causes, can I keep driving?",
    description="{code} means: {name}. Likely causes, whether you can keep driving, and what to check before you pay for parts.",
    drive="Can I keep driving with {code}?", causes="Likely causes", causes_note="The likeliest come first. Which one it is depends on your car.",
    checks="What you can check first", ask="What to ask the workshop", related="Related codes", all="All fault codes explained",
    mean_q="What does {code} mean?", causes_q="What causes {code}?",
    note="This page describes the standard meaning of the code. It doesn't replace a diagnosis of your car.",
    scan="Driveser reads the code from your car, shows it in plain language and makes a PDF for the workshop. You need an ELM327-compatible adapter.",
    adapter="Which adapter fits your phone?", adapter_path="adapter-guide/", cta="Get Driveser on Google Play", faq_title="Questions and answers",
    index_title="OBD2 fault codes explained", index_tag="OBD2 fault codes explained: meaning, causes, what to do", index_eyebrow="Fault codes",
    index_description="Common OBD2 fault codes in plain language: what they mean, whether you can keep driving, likely causes and what to check first.",
    index_lead="A fault code tells you what the car noticed, not which part is broken. Pick your code to see likely causes and what to check first.",
    index_faq=[("Where do I find my fault code?", "The dashboard only shows the warning light. To see the code you need an OBD2 adapter in the car's OBD2 port and an app such as Driveser."),
      ("Should I just clear the code?", "Clearing it hides the symptom, not the fault, and it deletes information the workshop can use. Driveser therefore only reads codes."),
      ("Can I keep driving with the light on?", "If it is steady and the car runs normally, you can usually drive on carefully and have it checked soon. If it flashes, ease off and go to a workshop as soon as you can. A red warning light means stop.")]),
  "de": dict(root="de/fehlercodes/", up="../../../", index_up="../../", eyebrow="Fehlercode", title="{code}: {name}", tag="{code}: Bedeutung, Ursachen, weiterfahren?",
    description="{code} bedeutet: {name}. Ursachen, ob du weiterfahren kannst und was du zuerst prüfen solltest.",
    drive="Kann ich mit {code} weiterfahren?", causes="Mögliche Ursachen", causes_note="Die wahrscheinlichsten stehen oben. Welche zutrifft, hängt von deinem Auto ab.",
    checks="Das kannst du zuerst prüfen", ask="Das kannst du die Werkstatt fragen", related="Verwandte Codes", all="Alle erklärten Fehlercodes",
    mean_q="Was bedeutet {code}?", causes_q="Was sind die Ursachen von {code}?",
    note="Diese Seite beschreibt die genormte Bedeutung des Codes. Sie ersetzt keine Diagnose an deinem Auto.",
    scan="Driveser liest den Code aus deinem Auto aus, erklärt ihn und macht einen PDF-Bericht auf Deutsch für die Werkstatt. Die App selbst ist zurzeit auf Englisch. Du brauchst einen ELM327-kompatiblen Adapter.",
    adapter="Welcher Adapter passt zu deinem Handy?", adapter_path="de/obd2-adapter/", cta="Driveser bei Google Play holen", faq_title="Fragen und Antworten",
    index_title="OBD2-Fehlercodes einfach erklärt", index_tag="OBD2-Fehlercodes: Bedeutung, Ursachen, was tun", index_eyebrow="Fehlercodes",
    index_description="Häufige OBD2-Fehlercodes einfach erklärt: was sie bedeuten, ob du weiterfahren kannst, mögliche Ursachen und was du zuerst prüfen solltest.",
    index_lead="Ein Fehlercode sagt dir, was das Auto bemerkt hat, nicht welches Teil kaputt ist. Wähl deinen Code und sieh mögliche Ursachen und erste Prüfungen.",
    index_faq=[("Wo finde ich meinen Fehlercode?", "Im Cockpit siehst du nur die Warnleuchte. Für den Code brauchst du einen OBD2-Adapter in der OBD2-Buchse und eine App wie Driveser."),
      ("Soll ich den Code einfach löschen?", "Löschen versteckt das Symptom, nicht den Fehler, und es löscht Daten, die der Werkstatt helfen. Driveser liest Codes deshalb nur aus."),
      ("Kann ich mit leuchtender Motorkontrollleuchte weiterfahren?", "Leuchtet sie dauerhaft und läuft das Auto normal, kannst du meist vorsichtig weiterfahren und es bald prüfen lassen. Blinkt sie, nimm Gas weg und fahr so bald wie möglich in die Werkstatt. Eine rote Warnleuchte heißt anhalten.")]),
}


def _faq(code, c, t):
    return [(t["mean_q"].format(code=code), c["short"]), (t["drive"].format(code=code), c["drive"]),
            (t["causes_q"].format(code=code), "; ".join(c["causes"]) + "."), c["extra"]]


def code_pages():
    pages = []
    for lang, t in TEXT.items():
        pages.append(dict(path=t["root"], lang=lang, up=t["index_up"], eyebrow=t["index_eyebrow"], title=t["index_title"],
                          title_tag=t["index_tag"], description=t["index_description"], lead=t["index_lead"], faq=t["index_faq"]))
        for code, entry in CODES.items():
            c = entry[lang]
            pages.append(dict(path=f"{t['root']}{code.lower()}/", lang=lang, up=t["up"], eyebrow=t["eyebrow"], code=code,
                              title=t["title"].format(code=code, name=c["name"]), title_tag=t["tag"].format(code=code),
                              description=t["description"].format(code=code, name=c["name"]), lead=c["short"],
                              faq=_faq(code, c, t), parent=(t["root"], t["index_title"])))
    return pages


def code_translations():
    en, de = TEXT["en"]["root"], TEXT["de"]["root"]
    return [{"en": en, "de": de}] + [{"en": f"{en}{c.lower()}/", "de": f"{de}{c.lower()}/"} for c in CODES]


def code_body(g, faq_html, play):
    t = TEXT[g["lang"]]; code = g.get("code")
    cta = f"""        <p class="code-scan">{E(t['scan'])} <a href="{g['up']}{t['adapter_path']}">{E(t['adapter'])}</a></p>
        <p class="guide-cta"><a class="button button-primary" href="{E(play)}">{E(t['cta'])}</a></p>"""
    link = lambda c, up: f'          <li><a href="{up}{c.lower()}/"><strong>{c}</strong> {E(CODES[c][g["lang"]]["name"])}</a></li>'
    if not code:
        items = "\n".join(link(c, "") for c in CODES)
        return f"""    <div class="wrap guide-article">
        <ul class="code-list" role="list">
{items}
        </ul>
        <h2>{E(t['faq_title'])}</h2>
{faq_html(g['faq'])}
{cta}
    </div>"""
    c = CODES[code][g["lang"]]
    ul = lambda items: "\n".join(f"          <li>{E(i)}</li>" for i in items)
    related = "\n".join(link(r, "../") for r in CODES[code]["related"])
    # The page text already answers the first three questions; only the last one is shown as a question.
    return f"""    <div class="wrap guide-article">
        <h2>{E(t['drive'].format(code=code))}</h2>
        <p>{E(c['drive'])}</p>
        <h2>{E(t['causes'])}</h2>
        <p>{E(t['causes_note'])}</p>
        <ol>
{ul(c['causes'])}
        </ol>
        <h2>{E(t['checks'])}</h2>
        <ul>
{ul(c['checks'])}
        </ul>
        <h2>{E(t['ask'])}</h2>
        <p>{E(c['ask'])}</p>
        <h2>{E(c['extra'][0])}</h2>
        <p>{E(c['extra'][1])}</p>
        <h2>{E(t['related'])}</h2>
        <ul class="code-list" role="list">
{related}
          <li><a href="../">{E(t['all'])}</a></li>
        </ul>
        <p class="guide-footnote">{E(t['note'])}</p>
{cta}
    </div>"""
