(() => {
  "use strict";

  const config = window.Studios216AnalyticsConfig || {};
  const consent = config.consent || {};
  const providers = config.providers || {};
  const events = config.events || {};
  // The educational assessment stores private responses in the DOM and browser.
  // Session replay must never run on either assessment route (regardless of consent).
  const pagePath = window.location.pathname.replace(/\/index\.html$/, "/").replace(/\/$/, "");
  const privateAssessment = pagePath === "/es/herramientas/visualizacion-datos" ||
    pagePath === "/tools/data-visualization/checklist";
  const storageKey = consent.storage_key || "studios216.analytics.consent.v1";
  const allowed = new Set([...(events.ga4 || []), ...(events.meta_pixel || []), ...(events.clarity || [])]);
  let providerLoadStarted = false;
  const visibleImpressions = new Set();
  let impressionObserver = null;

  const lang = (document.documentElement.lang || "en").toLowerCase().startsWith("es") ? "es" : "en";
  const copy = {
    en: {
      title: "Analytics choices",
      body: "GA4 and Microsoft Clarity run in limited cookieless mode by default. Accept analytics to allow analytics storage and enable Meta Pixel for commercial measurement.",
      accept: "Accept analytics",
      reject: "Reject non-essential",
      privacy: "Privacy",
      choices: "Privacy choices"
    },
    es: {
      title: "Preferencias de analítica",
      body: "GA4 y Microsoft Clarity funcionan por defecto en modo limitado sin cookies. Acepta la analítica para permitir almacenamiento analítico y habilitar Meta Pixel para medición comercial.",
      accept: "Aceptar analítica",
      reject: "Rechazar no esenciales",
      privacy: "Privacidad",
      choices: "Preferencias de privacidad"
    }
  }[lang];
  if (privateAssessment) copy.body = lang === "es"
    ? "GA4 funciona en modo limitado sin cookies. La grabación de sesiones de Microsoft Clarity está desactivada en esta evaluación. Aceptar habilita almacenamiento analítico y Meta Pixel para medición comercial."
    : "GA4 runs in limited cookieless mode. Microsoft Clarity session recording is disabled on this assessment. Accept to allow analytics storage and Meta Pixel for commercial measurement.";

  function readChoice() {
    try {
      const value = localStorage.getItem(storageKey);
      return value === "accepted" || value === "rejected" ? value : null;
    } catch (_) {
      return null;
    }
  }

  function writeChoice(value) {
    try { localStorage.setItem(storageKey, value); } catch (_) {}
  }

  function injectScript(src, attributes = {}) {
    return new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.async = true;
      script.src = src;
      Object.entries(attributes).forEach(([key, value]) => script.setAttribute(key, value));
      script.onload = resolve;
      script.onerror = reject;
      document.head.appendChild(script);
    });
  }

  function initConsentMode() {
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function(){ window.dataLayer.push(arguments); };
    window.gtag("consent", "default", {
      analytics_storage: "denied",
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied"
    });
  }

  function applyGoogleConsent(choice) {
    window.gtag("consent", "update", {
      analytics_storage: choice === "accepted" ? "granted" : "denied",
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied"
    });
  }

  function loadGA4(choice) {
    const ga = providers.ga4 || {};
    if (!ga.enabled || !ga.measurement_id) return;
    applyGoogleConsent(choice);
    // Queue configuration before any interaction, including while the provider is loading.
    window.gtag("js", new Date());
    window.gtag("config", ga.measurement_id);
    injectScript("https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(ga.measurement_id))
      .catch(() => {});
  }

  function loadMetaPixel() {
    const meta = providers.meta_pixel || {};
    if (!meta.enabled || !meta.pixel_id || window.fbq) return;
    !function(f,b,e,v,n,t,s){
      if(f.fbq)return;
      n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};
      if(!f._fbq)f._fbq=n;
      n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];
      t=b.createElement(e);t.async=!0;t.src=v;
      s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s);
    }(window,document,"script","https://connect.facebook.net/en_US/fbevents.js");
    window.fbq("init", meta.pixel_id);
    window.fbq("track", "PageView");
  }

  function applyClarityConsent(choice) {
    if (privateAssessment || typeof window.clarity !== "function") return;
    window.clarity("consentv2", {
      ad_Storage: "denied",
      analytics_Storage: choice === "accepted" ? "granted" : "denied"
    });
  }

  function loadClarity(choice) {
    if (privateAssessment) return;
    const clarityConfig = providers.clarity || {};
    if (!clarityConfig.enabled || !clarityConfig.project_id || window.__studios216ClarityLoaded) {
      applyClarityConsent(choice);
      return;
    }
    window.__studios216ClarityLoaded = true;
    (function(c,l,a,r,i,t,y){
      c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
      t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
      y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", clarityConfig.project_id);
    applyClarityConsent(choice);
  }

  function loadMeasurementProviders(choice) {
    if (providerLoadStarted) {
      applyGoogleConsent(choice);
      applyClarityConsent(choice);
      return;
    }
    providerLoadStarted = true;
    loadGA4(choice);
    loadClarity(choice);
  }

  function sanitizedParams(params) {
    // Closed custom event schema. Never include arbitrary query strings, fragments or input values.
    const out = { page_language: lang };
    const page = document.querySelector('link[rel="canonical"]')?.getAttribute("href");
    try {
      const canonical = new URL(page || window.location.pathname, window.location.origin);
      if (/^\/[a-zA-Z0-9_./-]*$/.test(canonical.pathname)) out.page_path = canonical.pathname;
    } catch (_) {}
    for (const key of ["product_id", "placement"]) {
      const value = params?.[key];
      if (typeof value === "string" && /^[a-zA-Z0-9_-]{1,100}$/.test(value)) out[key] = value;
    }
    if (typeof params?.product_name === "string") out.product_name = params.product_name.slice(0, 100);
    if (typeof params?.destination === "string" && params.destination) {
      try {
        const url = new URL(params.destination, "https://studios216.com");
        if (url.protocol === "https:" && !url.username && !url.password) {
          out.destination = params.destination.startsWith("/") && !params.destination.startsWith("//")
            ? url.pathname : url.origin + url.pathname;
        }
      } catch (_) {}
    }
    return out;
  }

  function track(name, params = {}) {
    if (!allowed.has(name) || readChoice() !== "accepted") return false;
    const payload = sanitizedParams(params);

    if ((events.ga4 || []).includes(name) && typeof window.gtag === "function") {
      window.gtag("event", name, payload);
    }
    if ((events.meta_pixel || []).includes(name) && typeof window.fbq === "function") {
      window.fbq("trackCustom", name, payload);
    }
    if (!privateAssessment && (events.clarity || []).includes(name) && typeof window.clarity === "function") {
      window.clarity("event", name);
    }
    return true;
  }

  function setConsent(value) {
    if (value !== "accepted" && value !== "rejected") return;
    const previous = readChoice();
    writeChoice(value);
    dismissBanner();

    loadMeasurementProviders(value);

    if (value === "accepted") {
      loadMetaPixel();
      flushVisibleImpressions();
      showChoicesButton();
      return;
    }

    // Revoke the loaded advertising tag before navigation, not just on the next page.
    if (typeof window.fbq === "function") window.fbq("consent", "revoke");
    showChoicesButton();
    if (previous === "accepted") window.location.reload();
  }

  function dismissBanner() {
    document.getElementById("studios216-consent")?.remove();
  }

  function button(label, className, handler) {
    const el = document.createElement("button");
    el.type = "button";
    el.className = className;
    el.textContent = label;
    el.addEventListener("click", handler);
    return el;
  }

  function showBanner() {
    if (document.getElementById("studios216-consent")) return;
    document.getElementById("studios216-privacy-choices")?.remove();

    const box = document.createElement("section");
    box.id = "studios216-consent";
    box.className = "s216-consent";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-live", "polite");
    box.setAttribute("aria-label", copy.title);

    const text = document.createElement("div");
    text.className = "s216-consent__text";
    const title = document.createElement("strong");
    title.textContent = copy.title;
    const body = document.createElement("p");
    body.textContent = copy.body;
    text.append(title, body);

    const actions = document.createElement("div");
    actions.className = "s216-consent__actions";
    actions.append(
      button(copy.accept, "s216-consent__button s216-consent__button--primary", () => setConsent("accepted")),
      button(copy.reject, "s216-consent__button", () => setConsent("rejected"))
    );
    const privacy = document.createElement("a");
    privacy.className = "s216-consent__link";
    privacy.href = consent.policy_url || "/privacy.html";
    privacy.textContent = copy.privacy;
    actions.appendChild(privacy);

    box.append(text, actions);
    document.body.appendChild(box);
  }

  function showChoicesButton() {
    if (document.getElementById("studios216-privacy-choices")) return;
    const el = button(copy.choices, "s216-privacy-choices", showBanner);
    el.id = "studios216-privacy-choices";
    document.body.appendChild(el);
  }

  function productParams(el) {
    return {
      product_id: el.dataset.productId || "",
      product_name: el.dataset.productName || "",
      placement: el.dataset.analyticsPlacement || "",
      destination: el.dataset.analyticsDestination || el.getAttribute("href") || ""
    };
  }

  function flushVisibleImpressions() {
    for (const el of visibleImpressions) {
      if (track(el.dataset.analyticsImpression || "product_impression", productParams(el))) {
        impressionObserver?.unobserve(el);
        visibleImpressions.delete(el);
      }
    }
  }

  function bindDeclarativeEvents() {
    document.addEventListener("click", (event) => {
      const target = event.target.closest("[data-analytics-event]");
      if (!target) return;
      track(target.dataset.analyticsEvent || "", productParams(target));
    });

    const targets = [...document.querySelectorAll("[data-analytics-impression]")];
    if (!targets.length || !("IntersectionObserver" in window)) return;
    impressionObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting && entry.intersectionRatio >= 0.5) visibleImpressions.add(entry.target);
        else visibleImpressions.delete(entry.target);
      });
      flushVisibleImpressions();
    }, { threshold: 0.5 });
    targets.forEach((el) => impressionObserver.observe(el));
  }

  initConsentMode();

  window.Studios216Analytics = {
    track,
    getConsent: readChoice,
    setConsent
  };

  function start() {
    let choice = readChoice();
    if (!consent.required && !choice) {
      choice = "accepted";
      writeChoice(choice);
    }

    loadMeasurementProviders(choice || "rejected");

    if (choice === "accepted") {
      loadMetaPixel();
      showChoicesButton();
    } else if (choice === "rejected") {
      showChoicesButton();
    } else {
      showBanner();
    }
    bindDeclarativeEvents();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start, { once: true });
  } else {
    start();
  }
})();
