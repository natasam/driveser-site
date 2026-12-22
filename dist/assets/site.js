const demoTabs = document.querySelector("[data-demo-tabs]");
if (demoTabs) {
  const tabs = Array.from(demoTabs.querySelectorAll("a"));
  const panels = Array.from(document.querySelectorAll("[data-demo-panel]"));
  const screen = document.querySelector("#demo-screen");
  function showPanel(activeIndex) {
    tabs.forEach((tab, index) => {
      const active = index === activeIndex;
      tab.setAttribute("aria-selected", String(active));
      tab.tabIndex = active ? 0 : -1;
      panels[index].hidden = !active;
    });
    screen.src = panels[activeIndex].dataset.image;
    screen.alt = panels[activeIndex].dataset.alt;
  }

  demoTabs.setAttribute("role", "tablist");
  tabs.forEach((tab, index) => {
    tab.setAttribute("role", "tab");
    tab.setAttribute("aria-controls", panels[index].id);
    panels[index].setAttribute("role", "tabpanel");
    panels[index].tabIndex = 0;
    tab.addEventListener("click", event => {
      event.preventDefault();
      showPanel(index);
    });
    tab.addEventListener("keydown", event => {
      const navigation = {
        ArrowLeft: (index + tabs.length - 1) % tabs.length,
        ArrowRight: (index + 1) % tabs.length,
        Home: 0,
        End: tabs.length - 1
      };
      if (!Object.hasOwn(navigation, event.key)) return;
      event.preventDefault();
      const next = navigation[event.key];
      showPanel(next);
      tabs[next].focus();
    });
  });
  screen.addEventListener("load", () => {
    screen.classList.remove("changing");
    requestAnimationFrame(() => requestAnimationFrame(() => screen.classList.add("changing")));
  });
  function showLinkedPanel() {
    const linkedIndex = tabs.findIndex(tab => tab.hash === window.location.hash);
    if (linkedIndex >= 0) showPanel(linkedIndex);
  }
  showPanel(0);
  showLinkedPanel();
  window.addEventListener("hashchange", showLinkedPanel);
}

const adapterCheck = document.querySelector("[data-adapter-check]");
if (adapterCheck) {
  const { platform, adapter } = adapterCheck.elements;
  const result = adapterCheck.querySelector("[role='status']");
  const messages = {
    en: {
      "": "Choose a connection type to see what Driveser supports.",
      ble: "Bluetooth Low Energy (BLE) is supported on iPhone and Android for ELM327-compatible adapters.",
      wifi: "Wi-Fi is supported on iPhone and Android for ELM327-compatible adapters. Join the adapter’s Wi-Fi network first.",
      classicAndroid: "Android supports classic Bluetooth with ELM327-compatible adapters.",
      classicIphone: "For iPhone, choose a Bluetooth LE or Wi-Fi ELM327-compatible adapter. Driveser supports classic Bluetooth on Android.",
      locked: "An adapter locked to its maker’s app is incompatible with Driveser.",
      unknown: "Check for Bluetooth LE, Wi-Fi, or classic Bluetooth in your adapter’s specifications. Look for ELM327 compatibility."
    },
    de: {
      "": "Wähle eine Verbindung, um zu sehen, was Driveser unterstützt.",
      ble: "Bluetooth Low Energy (BLE) geht mit iPhone und Android, wenn der Adapter ELM327-kompatibel ist.",
      wifi: "WLAN geht mit iPhone und Android, wenn der Adapter ELM327-kompatibel ist. Verbinde das Handy zuerst mit dem WLAN des Adapters.",
      classicAndroid: "Klassisches Bluetooth geht mit Android, wenn der Adapter ELM327-kompatibel ist.",
      classicIphone: "Fürs iPhone brauchst du einen ELM327-kompatiblen Adapter mit Bluetooth LE oder WLAN. Klassisches Bluetooth unterstützt Driveser nur mit Android.",
      locked: "Ein Adapter, der nur mit der App seines Herstellers läuft, funktioniert nicht mit Driveser.",
      unknown: "Schau in den technischen Daten des Adapters nach Bluetooth LE, WLAN oder klassischem Bluetooth, und ob er ELM327-kompatibel ist."
    }
  }[document.documentElement.lang];

  function updateCompatibility() {
    const connection = adapter.value !== "classic" ? adapter.value
      : platform.value === "android" ? "classicAndroid" : "classicIphone";
    result.textContent = messages[connection];
  }

  adapterCheck.hidden = false;
  adapterCheck.addEventListener("submit", event => event.preventDefault());
  adapterCheck.addEventListener("change", updateCompatibility);
  updateCompatibility();
}
