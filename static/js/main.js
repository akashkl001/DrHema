document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector("[data-nav-toggle]");
  const links = document.querySelector("[data-nav-links]");

  if (toggle && links) {
    toggle.addEventListener("click", () => {
      const isOpen = links.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(isOpen));
    });
  }

  const alerts = document.querySelectorAll("[data-messages] .alert");
  alerts.forEach((alert) => {
    setTimeout(() => {
      alert.classList.add("is-hiding");
    }, 5000);
  });
});
document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector("[data-slots]");
  const date = form?.querySelector("[name=appointment_date]");
  const time = form?.querySelector("[name=appointment_time]");
  if (!date) return;
  const note = document.getElementById("slot-message");
  const load = async () => {
    if (!date.value) return;
    const r = await fetch(`${form.dataset.slots}?date=${date.value}`);
    const slots = r.ok ? (await r.json()).available_slots : [];
    time.replaceChildren(...slots.map(s => new Option(s, s)));
    note.textContent = slots.length ? "" : "No free slots on this date. Choose another.";
  };
  date.addEventListener("change", load); load();
});

document.querySelectorAll(".hour").forEach((b) => b.addEventListener("click", () => {
  document.querySelectorAll(".hour").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
  document.getElementById("tip").textContent = b.dataset.tip;
}));
