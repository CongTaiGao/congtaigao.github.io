(() => {
  const key = "portfolio-theme";
  const root = document.documentElement;
  const systemTheme = window.matchMedia("(prefers-color-scheme: dark)");
  let preference;

  try {
    preference = window.localStorage.getItem(key);
  } catch {
    // Theme switching still works when storage is disabled.
  }

  if (preference === "light" || preference === "dark") {
    root.dataset.theme = preference;
  }

  document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("theme-switch");
    if (!button) return;

    const themeLabel = button.querySelector(".theme-label");
    const currentTheme = () => root.dataset.theme ?? (systemTheme.matches ? "dark" : "light");
    const otherTheme = () => currentTheme() === "dark" ? "light" : "dark";
    const updateButton = () => {
      const next = otherTheme();
      themeLabel.textContent = next === "dark" ? "Dark" : "Light";
      button.setAttribute("aria-label", `Switch to ${next} theme`);
    };

    button.addEventListener("click", () => {
      const next = otherTheme();
      root.dataset.theme = next;
      try {
        window.localStorage.setItem(key, next);
      } catch {
        // The current page keeps the chosen theme.
      }
      updateButton();
    });

    systemTheme.addEventListener("change", updateButton);
    updateButton();
    button.hidden = false;
  });
})();
