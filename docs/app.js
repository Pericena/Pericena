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

// Menu inferior (celular)
const sheet = $("#sheet");
const more = $("#more");
more.addEventListener("click", () => { sheet.showModal(); more.setAttribute("aria-expanded", "true"); });
sheet.addEventListener("close", () => more.setAttribute("aria-expanded", "false"));
sheet.addEventListener("click", (e) => { if (e.target === sheet || e.target.closest("a")) sheet.close(); });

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
      $$(".desk a, .tabbar a").forEach((a) => a.classList.toggle("active", a.hash === "#" + e.target.id));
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

// Galeria: filtros y paginacion
const gallery = $("#gallery");
const pager = $("#pager");
const cards = $$(".project");
const phone = matchMedia("(max-width: 700px)");
let filter = "all";
let page = 1;

function render() {
  const size = phone.matches ? 4 : 6;
  const match = cards.filter((c) => filter === "all" || c.dataset.cats.split(" ").includes(filter));
  const pages = Math.max(1, Math.ceil(match.length / size));
  page = Math.min(page, pages);
  const visible = match.slice((page - 1) * size, page * size);
  cards.forEach((c) => { c.hidden = !visible.includes(c); });
  pager.replaceChildren();
  if (pages < 2) return;
  const add = (html, target, label) => {
    const b = document.createElement("button");
    b.type = "button";
    b.innerHTML = html;
    b.setAttribute("aria-label", label);
    b.disabled = target < 1 || target > pages;
    if (label === "Página " + page) b.setAttribute("aria-current", "page");
    b.addEventListener("click", () => {
      page = target;
      render();
      $(".filters").scrollIntoView({ block: "start" });
    });
    pager.append(b);
  };
  add('<i class="bx bx-chevron-left"></i>', page - 1, "Anterior");
  for (let n = 1; n <= pages; n++) add(String(n), n, "Página " + n);
  add('<i class="bx bx-chevron-right"></i>', page + 1, "Siguiente");
}
$$("[data-filter]").forEach((button) => button.addEventListener("click", () => {
  filter = button.dataset.filter;
  page = 1;
  $$("[data-filter]").forEach((b) => b.setAttribute("aria-pressed", b === button));
  render();
}));
phone.addEventListener("change", render);
render();

// Carruseles: flechas y contador
$$(".carousel").forEach((box) => {
  const track = box.querySelector(".track");
  const prev = box.querySelector("[data-prev]");
  const next = box.querySelector("[data-next]");
  const counter = box.querySelector(".counter");
  // Las certificaciones se agrupan en paginas de 3 (celular) o 6
  const certs = track.querySelector(".certs");
  if (certs) {
    const items = [...certs.children];
    const group = () => {
      const size = phone.matches ? 3 : 6;
      track.replaceChildren();
      for (let i = 0; i < items.length; i += size) {
        const list = document.createElement("ul");
        list.className = "certs";
        list.append(...items.slice(i, i + size));
        track.append(list);
      }
    };
    phone.addEventListener("change", () => { group(); update(); });
    group();
  }
  function update() {
    const max = track.scrollWidth - track.clientWidth;
    const step = track.firstElementChild.getBoundingClientRect().width + 10;
    const perView = Math.max(1, Math.round((track.clientWidth + 10) / step));
    const total = Math.max(1, Math.ceil(track.children.length / perView));
    const current = track.scrollLeft >= max - 4 ? total : Math.min(total, Math.round(track.scrollLeft / (step * perView)) + 1);
    counter.textContent = `${current} / ${total}`;
    prev.disabled = track.scrollLeft < 4;
    next.disabled = track.scrollLeft > max - 4;
  }
  const move = (direction) => track.scrollBy({ left: direction * (track.clientWidth + 10) });
  prev.addEventListener("click", () => move(-1));
  next.addEventListener("click", () => move(1));
  track.addEventListener("scroll", update, { passive: true });
  new ResizeObserver(update).observe(track);
});

// Grafico de commits: ver todos
$("[data-expand]").addEventListener("click", (e) => {
  const open = e.currentTarget.closest(".chart").classList.toggle("all-rows");
  e.currentTarget.setAttribute("aria-expanded", open);
});

// Detalle de proyecto
$$("[data-open]").forEach((b) => b.addEventListener("click", () => document.getElementById(b.dataset.open).showModal()));
$$("dialog:not(#sheet)").forEach((d) => d.addEventListener("click", (e) => {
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
