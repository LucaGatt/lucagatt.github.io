(() => {
  "use strict";
  const root = document.documentElement;
  const themeButton = document.querySelector("[data-theme-toggle]");
  const modes = ["system", "light", "dark"];
  let theme = "system";
  try {
    const saved = localStorage.getItem("luca-gatt-theme");
    if (modes.includes(saved)) theme = saved;
  } catch (error) {
    console.warn("Theme preferences cannot be read in this browser.", error);
  }
  function applyTheme() {
    if (theme === "system") delete root.dataset.theme;
    else root.dataset.theme = theme;
    if (themeButton) {
      themeButton.textContent = `Theme: ${theme}`;
      themeButton.setAttribute("aria-label", `Theme: ${theme}. Switch to ${modes[(modes.indexOf(theme) + 1) % modes.length]} theme`);
    }
  }
  applyTheme();
  if (themeButton) {
    themeButton.hidden = false;
    themeButton.addEventListener("click", () => {
      theme = modes[(modes.indexOf(theme) + 1) % modes.length];
      applyTheme();
      try {
        if (theme === "system") localStorage.removeItem("luca-gatt-theme");
        else localStorage.setItem("luca-gatt-theme", theme);
      } catch (error) {
        console.warn("Theme preference cannot be saved; it applies to this page only.", error);
      }
    });
  }
  document.querySelectorAll("[data-filter-list]").forEach((list) => {
    const form = document.querySelector(`[data-filter-for="${list.id}"]`);
    if (!form) return;
    const search = form.querySelector('input[type="search"]');
    const category = form.querySelector("select");
    const count = document.getElementById(`${list.id}-count`);
    const empty = document.getElementById(`${list.id}-empty`);
    const cards = [...list.querySelectorAll("[data-category]")];
    function filter() {
      const query = search.value.trim().toLocaleLowerCase("en-GB");
      let visible = 0;
      cards.forEach((card) => {
        const matches = (!query || card.textContent.toLocaleLowerCase("en-GB").includes(query))
          && (!category.value || card.dataset.category === category.value);
        card.hidden = !matches;
        if (matches) visible += 1;
      });
      count.textContent = `${visible} of ${cards.length} ${list.dataset.filterList} shown`;
      empty.hidden = visible !== 0;
    }
    form.hidden = false;
    count.hidden = false;
    form.addEventListener("submit", (event) => event.preventDefault());
    search.addEventListener("input", filter);
    category.addEventListener("change", filter);
    form.addEventListener("reset", () => setTimeout(filter, 0));
    filter();
  });
  const more = document.querySelector(".site-nav details");
  if (more) {
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && more.open) {
        more.open = false;
        more.querySelector("summary").focus();
      }
    });
    document.addEventListener("click", (event) => {
      if (!more.contains(event.target)) more.open = false;
    });
  }
})();
