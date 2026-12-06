// Light / dark mode for the website (06/12/2026). Loaded in <head> before the styles, so the page never
// flashes the wrong colours. Starts from the device setting; the ☀/☾ button stores the visitor's own choice.
// App pictures come as <picture> with a "-light" twin: its <source> follows the device setting by default,
// and is forced on or off here when the visitor has picked a mode.
(function () {
  var KEY = "fc_site_theme", root = document.documentElement;
  var mq = window.matchMedia ? matchMedia("(prefers-color-scheme: light)") : { matches: false };
  var mine = null;
  try { mine = localStorage.getItem(KEY); } catch (e) {}
  if (mine !== "light" && mine !== "dark") mine = null;
  function now() { return mine || (mq.matches ? "light" : "dark"); }
  function media() { return mine === "light" ? "all" : mine === "dark" ? "not all" : "(prefers-color-scheme: light)"; }
  function fix(s) { if (s.media !== media()) s.media = media(); }
  function fixAll() { var s = document.querySelectorAll("source[data-lt]"); for (var i = 0; i < s.length; i++) fix(s[i]); }
  var LBL = { en: ["Light mode", "Dark mode"], de: ["Heller Modus", "Dunkler Modus"], fr: ["Mode clair", "Mode sombre"], it: ["Modalità chiara", "Modalità scura"] };
  function label() {
    var b = document.getElementById("theme-btn"); if (!b) return;
    var l = LBL[root.lang] || LBL.en, t = now() === "light" ? l[1] : l[0];
    b.setAttribute("aria-label", t); b.title = t;
  }
  var BAR = { light: "#e8eaee", dark: null };   // phone browser bar follows the mode
  function bar() {
    var m = document.querySelector('meta[name="theme-color"]'); if (!m) return;
    if (BAR.dark === null) BAR.dark = m.getAttribute("content");
    m.setAttribute("content", now() === "light" ? BAR.light : BAR.dark);
  }
  function apply() {
    root.setAttribute("data-theme", now()); bar();
    fixAll(); label();
    try { document.dispatchEvent(new CustomEvent("fc-theme", { detail: now() })); } catch (e) {}
  }
  root.setAttribute("data-theme", now());
  // a chosen mode must reach each picture before it starts loading
  if (mine && window.MutationObserver) {
    var mo = new MutationObserver(function (list) {
      for (var i = 0; i < list.length; i++) for (var j = 0; j < list[i].addedNodes.length; j++) {
        var n = list[i].addedNodes[j];
        if (n.nodeType === 1 && n.tagName === "SOURCE" && n.hasAttribute("data-lt")) fix(n);
      }
    });
    mo.observe(root, { childList: true, subtree: true });
    document.addEventListener("DOMContentLoaded", function () { mo.disconnect(); });
  }
  function onDevice() { if (!mine) apply(); }
  if (mq.addEventListener) mq.addEventListener("change", onDevice); else if (mq.addListener) mq.addListener(onDevice);
  document.addEventListener("DOMContentLoaded", function () {
    fixAll(); label(); bar();
    var b = document.getElementById("theme-btn");
    if (b) b.addEventListener("click", function () {
      mine = now() === "light" ? "dark" : "light";
      try { localStorage.setItem(KEY, mine); } catch (e) {}
      apply();
    });
  });
})();
