"use strict";
const root = document.documentElement;
const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const store = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch { /* modo privado */ } },
};

// Idioma: preferencia guardada o idioma del navegador
function setLang(lang) {
  root.dataset.lang = root.lang = lang;
  store.set("lang", lang);
}
setLang(store.get("lang") || (navigator.language.startsWith("es") ? "es" : "en"));
$("#lang").addEventListener("click", () => setLang(root.dataset.lang === "es" ? "en" : "es"));

// Tema claro / oscuro
if (store.get("theme")) root.dataset.theme = store.get("theme");
$("#theme").addEventListener("click", () => {
  const dark = root.dataset.theme
    ? root.dataset.theme === "dark"
    : matchMedia("(prefers-color-scheme: dark)").matches;
  root.dataset.theme = dark ? "light" : "dark";
  store.set("theme", root.dataset.theme);
});

// Menu movil
const menu = $("#menu");
const burger = $("#burger");
function toggleMenu(open) {
  menu.classList.toggle("open", open);
  burger.setAttribute("aria-expanded", open);
  burger.firstElementChild.className = open ? "bx bx-x" : "bx bx-menu";
}
burger.addEventListener("click", () => toggleMenu(!menu.classList.contains("open")));
menu.addEventListener("click", (e) => { if (e.target.closest("a")) toggleMenu(false); });

// Aparicion al hacer scroll y contadores
function count(el) {
  const end = Number(el.dataset.count);
  if (still) return;
  const start = performance.now();
  (function step(now) {
    const p = Math.min((now - start) / 1200, 1);
    el.textContent = Math.round(end * p);
    if (p < 1) requestAnimationFrame(step);
  })(start);
}
if ("IntersectionObserver" in window) {
  root.classList.add("js");
  const seen = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach((e) => {
      e.target.classList.add("visible");
      e.target.querySelectorAll("[data-count]").forEach(count);
      seen.unobserve(e.target);
    });
  }, { threshold: 0.08 });
  $$(".reveal").forEach((el) => seen.observe(el));

  // Seccion activa en el menu
  const spy = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach((e) => {
      $$("#menu a").forEach((a) => a.classList.toggle("active", a.hash === "#" + e.target.id));
    });
  }, { rootMargin: "-45% 0px -50% 0px" });
  $$("main section[id]").forEach((s) => spy.observe(s));
}

// Barra de progreso y boton subir
const bar = $(".progress");
const up = $(".to-top");
addEventListener("scroll", () => {
  const max = root.scrollHeight - innerHeight;
  bar.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
  up.classList.toggle("show", scrollY > 600);
}, { passive: true });

// Filtros de la galeria
$$("[data-filter]").forEach((button) => button.addEventListener("click", () => {
  const filter = button.dataset.filter;
  $$("[data-filter]").forEach((b) => b.setAttribute("aria-pressed", b === button));
  $$(".project").forEach((card) => {
    const show = filter === "all" || card.dataset.cats.split(" ").includes(filter);
    card.classList.toggle("hidden", !show);
    card.classList.remove("pop");
    if (show) { void card.offsetWidth; card.classList.add("visible", "pop"); }
  });
}));

// Detalle de proyecto
$$("[data-open]").forEach((b) => b.addEventListener("click", () => document.getElementById(b.dataset.open).showModal()));
$$("dialog").forEach((d) => d.addEventListener("click", (e) => {
  if (e.target === d || e.target.closest("[data-close]")) d.close();
}));

// Texto que se escribe solo en la portada
const role = $(".role");
if (!still) {
  let word = 0, size = 0, erasing = false;
  (function type() {
    const words = role.getAttribute("data-roles-" + root.dataset.lang).split("|");
    const text = words[word % words.length];
    size = Math.min(size + (erasing ? -1 : 1), text.length);
    role.textContent = text.slice(0, size);
    let wait = erasing ? 30 : 65;
    if (!erasing && size === text.length) { erasing = true; wait = 1800; }
    else if (erasing && size <= 0) { erasing = false; word++; size = 0; wait = 300; }
    setTimeout(type, wait);
  })();
}
