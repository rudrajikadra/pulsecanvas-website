/* Labels the site's links for Umami (loaded only when an Umami Website ID is set in site.json).
   - Every App Store link → "App Store click" with "placement" (nav, hero, in-article, hub, blog, tool,
     end-cta, footer, page-cta) and "page". All links share one App Store campaign token
     (ct=website), so App Store Connect shows website traffic as one campaign; the per-link
     breakdown lives here.
   - Waitlist buttons carry their own data-umami-event ("Waitlist signup", by placement).
   - Social profile links → "Social click". Outbound source links in articles → "Source click".
   Umami's own tracker sends these; nothing here stores anything or identifies a visitor. */
(function () {
  "use strict";
  function placement(a) {
    if (a.closest(".nav")) return "nav";
    if (a.closest("footer")) return "footer";
    if (a.closest(".end-cta")) return "end-cta";
    if (a.closest(".hero")) return "hero";
    if (a.closest("article,.prose")) return "in-article";
    return "page-cta";
  }
  function label() {
    document.querySelectorAll('a[href*="apps.apple.com"]').forEach(function (a) {
      a.setAttribute("data-umami-event", "App Store click");
      a.setAttribute("data-umami-event-placement", placement(a));
      a.setAttribute("data-umami-event-page", location.pathname);
    });
    document.querySelectorAll('a[href*="testflight.apple.com"]').forEach(function (a) {
      a.setAttribute("data-umami-event", "TestFlight click");
      a.setAttribute("data-umami-event-page", location.pathname);
    });
    document.querySelectorAll('a[rel~="me"]').forEach(function (a) {
      a.setAttribute("data-umami-event", "Social click");
      a.setAttribute("data-umami-event-network", a.hostname.replace(/^www\./, ""));
    });
    document.querySelectorAll('.sources a').forEach(function (a) {
      a.setAttribute("data-umami-event", "Source click");
      a.setAttribute("data-umami-event-host", a.hostname.replace(/^www\./, ""));
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", label); else label();
})();
