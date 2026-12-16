"use strict";
// Language toggle for the essay: two complete texts, one visible at a time.
let german = new URLSearchParams(location.search).get("lang") === "de";
const button = document.getElementById("lang");

function translate() {
  const lang = german ? "de" : "en";
  document.documentElement.lang = lang;
  document.title = german
    ? "Kovacs Memory · Was die Gegenwart verschweigt"
    : "Kovacs Memory · What the present leaves out";
  button.textContent = german ? "English" : "Deutsch";
  button.lang = german ? "en" : "de";
  document.querySelectorAll("[data-text]").forEach(node => node.hidden = node.dataset.text !== lang);
  document.querySelectorAll("[data-de]").forEach(node => {
    node.dataset.en ??= node.textContent;
    node.textContent = german ? node.dataset.de : node.dataset.en;
  });
  document.querySelectorAll("[data-home]").forEach(node =>
    node.href = "./" + (german ? "?lang=de" : "") + node.dataset.home);
}

button.onclick = () => {
  german = !german;
  history.replaceState(null, "", location.pathname + (german ? "?lang=de" : "") + location.hash);
  translate();
};
translate();
