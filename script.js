/* =========================================================================
   Spencer Leveque, CPA, MBA — site interactions
   Vanilla JS, no dependencies. Loaded on every page.
   ========================================================================= */

/* Contact email is defined once here so it is easy to change in one place. */
const CONTACT_EMAIL = "spencer.leveque@outlook.com";

/* Mark that JS is active so CSS can safely enable the reveal animation.
   Set immediately (not on DOMContentLoaded) to avoid a flash of hidden content. */
document.documentElement.classList.add("js");

document.addEventListener("DOMContentLoaded", () => {
  initMobileNav();
  initFaq();
  initContactForm();
  initReveal();
  stampYear();
});

/* ---------- Mobile navigation toggle ---------- */
function initMobileNav() {
  const nav = document.querySelector(".nav");
  const toggle = document.querySelector(".nav-toggle");
  if (!nav || !toggle) return;

  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });

  // Close the menu after tapping a link (mobile).
  nav.querySelectorAll(".nav-links a").forEach((a) =>
    a.addEventListener("click", () => nav.classList.remove("open"))
  );
}

/* ---------- FAQ accordion ---------- */
function initFaq() {
  document.querySelectorAll(".faq-item").forEach((item) => {
    const q = item.querySelector(".faq-q");
    const a = item.querySelector(".faq-a");
    if (!q || !a) return;

    q.addEventListener("click", () => {
      const isOpen = item.classList.toggle("open");
      q.setAttribute("aria-expanded", isOpen ? "true" : "false");
      a.style.maxHeight = isOpen ? a.scrollHeight + "px" : null;
    });
  });
}

/* ---------- Contact form ---------- *
 * The site is fully static (no server), so the form composes a pre-filled
 * email in the visitor's mail app via a mailto: link. Swap this for a form
 * service (Formspree, Netlify Forms, etc.) if you want submissions to land in
 * an inbox/CRM automatically — see MARKETING-PLAN.md.
 */
function initContactForm() {
  const form = document.getElementById("contact-form");
  if (!form) return;

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const data = new FormData(form);
    const name = (data.get("name") || "").toString().trim();
    const email = (data.get("email") || "").toString().trim();
    const service = (data.get("service") || "").toString().trim();
    const message = (data.get("message") || "").toString().trim();

    const subject = `New enquiry${service ? " — " + service : ""}${name ? " (" + name + ")" : ""}`;
    const bodyLines = [
      `Name: ${name}`,
      `Email: ${email}`,
      service ? `Service of interest: ${service}` : "",
      "",
      message,
    ].filter(Boolean);

    const href =
      `mailto:${CONTACT_EMAIL}` +
      `?subject=${encodeURIComponent(subject)}` +
      `&body=${encodeURIComponent(bodyLines.join("\n"))}`;

    window.location.href = href;

    const status = document.getElementById("form-status");
    if (status) {
      status.textContent =
        "Opening your email app… if nothing happens, email " + CONTACT_EMAIL + " directly.";
    }
  });
}

/* ---------- Lightweight scroll-reveal ---------- */
function initReveal() {
  const els = document.querySelectorAll("[data-reveal]");
  if (!els.length || !("IntersectionObserver" in window)) {
    els.forEach((el) => el.classList.add("revealed"));
    return;
  }
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("revealed");
          io.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );
  els.forEach((el) => io.observe(el));
}

/* ---------- Footer year ---------- */
function stampYear() {
  document.querySelectorAll("[data-year]").forEach((el) => {
    el.textContent = new Date().getFullYear();
  });
}
