/* ===== Time Complexity course: theme, menu, solutions, "done" checkboxes, toc highlight ===== */
(function () {
  "use strict";
  const H = document.documentElement;
  const store = { get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
                  set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  document.addEventListener("DOMContentLoaded", () => {
    const tb = document.getElementById("themeBtn");
    if (tb) tb.onclick = () => { H.dataset.theme = H.dataset.theme === "dark" ? "light" : "dark"; store.set("tc-theme", H.dataset.theme); };
    const mb = document.getElementById("menuBtn");
    if (mb) mb.onclick = () => document.body.classList.toggle("menu");
    document.querySelectorAll(".side a").forEach(a => a.addEventListener("click", () => document.body.classList.remove("menu")));

    // open / close every solution on the page
    const sb = document.getElementById("solBtn");
    const sols = document.querySelectorAll("details.sol");
    if (sb) {
      if (!sols.length) sb.style.display = "none";
      sb.onclick = () => {
        const open = !Array.from(sols).every(d => d.open);
        sols.forEach(d => d.open = open);
        sb.textContent = open ? "ปิดเฉลยทั้งหมด" : "เปิดเฉลยทั้งหมด";
      };
    }
    // "ทำแล้ว" checkboxes, remembered per page in localStorage
    const page = location.pathname.split("/").pop() || "index.html";
    document.querySelectorAll("input[data-done]").forEach(cb => {
      const key = "tc-done:" + page + ":" + cb.dataset.done;
      const q = cb.closest(".q");
      cb.checked = store.get(key, "") === "1";
      q.classList.toggle("isdone", cb.checked);
      cb.onchange = () => { store.set(key, cb.checked ? "1" : ""); q.classList.toggle("isdone", cb.checked); };
    });
    // highlight the section being read in the sidebar toc
    const links = Array.from(document.querySelectorAll(".side .toc a"));
    const heads = links.map(a => document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1)))).filter(Boolean);
    if (heads.length) {
      const onScroll = () => {
        let cur = 0;
        heads.forEach((h, i) => { if (h.getBoundingClientRect().top < 120) cur = i; });
        links.forEach((a, i) => a.classList.toggle("here", i === cur));
      };
      document.addEventListener("scroll", onScroll, { passive: true });
      onScroll();
    }
  });
})();
