const demoTabs = document.querySelector("[data-demo-tabs]");
if (demoTabs) {
  const tabs = Array.from(demoTabs.querySelectorAll("a"));
  const panels = Array.from(document.querySelectorAll("[data-demo-panel]"));
  const screen = document.querySelector("#demo-screen");
  const screenshots = {
    "scan-view": ["assets/19_codes.png", "Driveser demo scan showing emissions self-checks and fault-code history"],
    "ask-view": ["assets/17_search_answered.png", "Ask Driveser answering a demo question about 12-volt battery readings"],
    "report-view": ["assets/10_report.png", "Driveser preview of a sample German-language workshop report"]
  };

  function showPanel(activeIndex) {
    tabs.forEach((tab, index) => {
      const active = index === activeIndex;
      tab.setAttribute("aria-selected", String(active));
      tab.tabIndex = active ? 0 : -1;
      panels[index].hidden = !active;
    });
    const [image, description] = screenshots[panels[activeIndex].id];
    screen.src = image;
    screen.alt = description;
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
  const connectionMessages = {
    "": "Choose a connection type to see what Driveser supports.",
    ble: "Bluetooth Low Energy (BLE) is supported on iPhone and Android for ELM327-compatible adapters.",
    wifi: "Wi-Fi is supported on iPhone and Android for ELM327-compatible adapters. Join the adapter’s Wi-Fi network first.",
    locked: "An adapter locked to its maker’s app is incompatible with Driveser.",
    unknown: "Check for Bluetooth LE, Wi-Fi, or classic Bluetooth in your adapter’s specifications. Look for ELM327 compatibility."
  };

  function updateCompatibility() {
    if (adapter.value === "classic") {
      result.textContent = platform.value === "android"
        ? "Android supports classic Bluetooth with ELM327-compatible adapters."
        : "For iPhone, choose a Bluetooth LE or Wi-Fi ELM327-compatible adapter. Driveser supports classic Bluetooth on Android.";
      return;
    }
    result.textContent = connectionMessages[adapter.value];
  }

  adapterCheck.hidden = false;
  adapterCheck.addEventListener("submit", event => event.preventDefault());
  adapterCheck.addEventListener("change", updateCompatibility);
  updateCompatibility();
}
