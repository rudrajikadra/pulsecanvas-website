/* The waitlist call to action. Without this script the email form shows straight away and posts
   to Kit as a normal form. With it, "Remind me" opens the email box in place, and the signup is sent
   in the background so the visitor stays on the page. Nothing is stored in the browser. */
(function () {
  "use strict";
  if (window.__pcWaitlist) return;
  window.__pcWaitlist = true;
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function setUp(box) {
    var remind = box.querySelector(".remind"), form = box.querySelector("form"),
        input = form.querySelector('input[type="email"]'), msg = form.querySelector(".waitlist-msg"),
        done = box.querySelector(".waitlist-done"), send = form.querySelector('button[type="submit"]');
    if (!remind) return;
    form.hidden = true;
    remind.hidden = false;
    function open(fromLink) {
      if (!done.hidden) return;
      remind.hidden = true;
      remind.setAttribute("aria-expanded", "true");
      form.hidden = false;
      input.focus({ preventScroll: fromLink === true });
    }
    openers.push(open);
    remind.addEventListener("click", function () { open(); });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = input.value.trim();
      if (!EMAIL.test(v)) { msg.textContent = "Please check your email address."; input.focus(); return; }
      msg.textContent = "";
      send.disabled = true;
      fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
        .then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); })
        .then(function (j) {
          if (j && j.status && j.status !== "success") return Promise.reject(j.status);
          form.hidden = true;
          done.hidden = false;
        })
        .catch(function () {
          send.disabled = false;
          form.submit();   // fall back to Kit's own confirmation page
        });
    });
  }
  var openers = [];
  function init() {
    document.querySelectorAll(".waitlist-offer").forEach(setUp);
    // The header's "Coming" pill leads here and opens the email box.
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest('a[href$="#waitlist"]');
      if (a && openers.length && (a.pathname === location.pathname)) openers[0](true);
    });
    if (location.hash === "#waitlist" && openers.length) openers[0](true);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
