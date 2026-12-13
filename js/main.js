const menuToggle = document.getElementById("menuToggle");
const navigation = document.getElementById("nav");

menuToggle.addEventListener("click", () => {
  const isOpen = navigation.classList.toggle("open");
  menuToggle.setAttribute("aria-expanded", String(isOpen));
  menuToggle.innerHTML = isOpen
    ? 'Sulge <span aria-hidden="true">−</span>'
    : 'Menüü <span aria-hidden="true">+</span>';
});

navigation.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    navigation.classList.remove("open");
    menuToggle.setAttribute("aria-expanded", "false");
    menuToggle.innerHTML = 'Menüü <span aria-hidden="true">+</span>';
  });
});

document.getElementById("year").textContent = new Date().getFullYear();

const fallbackProjects = [
  { id: "emajoe-suursoo", title: "Emajõe-Suursoo keskus", location_label: "Kavastu · Tartumaa", latitude: 58.382138, longitude: 27.105761 },
  { id: "koduaed-viimsi", title: "Koduaia projekt Viimsi vallas", location_label: "Viimsi · Harjumaa (piirkondlik marker)", latitude: 59.50502, longitude: 24.84807 },
  { id: "tiidu-talu", title: "Rõuge vald · Tiidu talu", location_label: "Tiidu küla · Võrumaa (piirkondlik marker)", latitude: 57.7211, longitude: 26.9379 },
  { id: "vasalemma-ait", title: "Vasalemma ait haljastusprojekt", location_label: "Vasalemma · Harjumaa (piirkondlik marker)", latitude: 59.2375, longitude: 24.29333 },
];

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (character) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  })[character]);
}

function renderHomeProjects(projects) {
  const list = document.getElementById("homeProjectList");
  if (!list) return;

  list.innerHTML = projects.map((project, index) => `
    <article class="project-row">
      <span class="project-index">${String(index + 1).padStart(2, "0")}</span>
      <span class="project-title">${escapeHtml(project.title)}</span>
      <span class="project-location">${escapeHtml(project.location_label)}</span>
    </article>
  `).join("");
}

async function loadProjects() {
  try {
    const response = await fetch("/api/projects", { headers: { Accept: "application/json" } });
    if (!response.ok) throw new Error("Project API is unavailable");
    const data = await response.json();
    return Array.isArray(data.projects) ? data.projects : fallbackProjects;
  } catch {
    return fallbackProjects;
  }
}

loadProjects().then((projects) => {
  renderHomeProjects(projects);
});
