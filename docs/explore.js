"use strict";
const $ = id => document.getElementById(id);
let german = new URLSearchParams(location.search).get("lang") === "de";
let model = "spin", prediction = "", spin = "0.50", drive = "forward";
const tr = (en, de) => german ? de : en;
const format = x => german ? String(x).replace(".", ",") : String(x);

// Decorative transition from moulded chocolate squares to spin symbols.
for (const symbol of "###↑###↓##↑↓#↑↓↑") {
  const tile = document.createElement("i");
  tile.className = symbol === "#" ? "square" : symbol === "↑" ? "magnet" : "magnet down";
  if (symbol !== "#") tile.textContent = symbol;
  document.querySelector(".lattice").append(tile);
}

function draw() {
  if (!prediction) return;
  const classical = model === "spin";
  const x = classical ? traces.sweeps : traces.time;
  const y = classical ? traces.energy[spin] : traces[drive];
  const w = Math.max(240, Math.floor($("plot").getBoundingClientRect().width));
  const h = Math.min(380, Math.max(230, w * 0.39));
  const left = 37, right = w - 24, bottom = h - 36;
  const X = v => left + (right-left)*(classical ? (Math.log10(v)+1)/5 : v/8);
  const Y = v => bottom - (bottom-14)*(classical ? v/6.4 : (v+22)/25);
  const ticks = classical ? [0.1,1,10,100,1000,10000] : [0,2,4,6,8];
  const levels = classical ? [0,2,4,6] : [-20,-15,-10,-5,0];
  const metric = classical ? tr("Energy excess per spin (10⁻³ J)", "Energieabweichung pro Spin (10⁻³ J)")
                           : tr("Population change (percentage points)", "Besetzungsänderung (Prozentpunkte)");
  const axis = classical ? tr("Sweeps after switch · logarithmic", "Sweeps nach dem Umschalten · logarithmisch")
                         : tr("Time × decay rate", "Zeit × Zerfallsrate");
  $("metric").textContent = metric;
  $("axis").textContent = axis;
  const peak = (classical ? Math.max(...y) : Math.min(...y)).toFixed(3);
  const svg = $("plot");
  svg.setAttribute("viewBox", "0 0 "+w+" "+h);
  svg.setAttribute("aria-label", metric + " · " + axis + " · " +
    (classical ? tr("rises then returns, maximum ", "steigt und kehrt zurück, Maximum ")
               : tr("falls then oscillates, minimum ", "fällt und schwingt, Minimum ")) + format(peak));
  svg.innerHTML = levels.map(a =>
    `<path d="M${left} ${Y(a)}H${right}" stroke="${a===0?"#755e53":"#ded1bc"}"/>
     <text text-anchor="end" x="${left-7}" y="${Y(a)+5}">${a}</text>`).join("") +
    ticks.map(a => `<text text-anchor="middle" x="${X(a)}" y="${h-10}">${format(a)}</text>`).join("") +
    `<polyline stroke="${classical?"#075c55":"#a43d19"}" fill="none" stroke-width="3.5"
     stroke-linejoin="round" points="${x.map((a,i)=>X(a)+","+Y(y[i])).join(" ")}"/>`;
}

function show() {
  const classical = model === "spin";
  $("vote").hidden = !!prediction;
  $("answer").hidden = !prediction;
  $("feedback").hidden = !classical;
  $("feedback").textContent = prediction === "rise"
    ? tr("Yes. The energy rises before returning.", "Ja. Die Energie steigt und kehrt dann zurück.")
    : tr("The spin energy rises first, then returns.", "Die Energie im Spinmodell steigt zunächst und kehrt dann zurück.");
  for (const id of ["spin","qubit"]) {
    $(id).setAttribute("aria-pressed", String(id === model));
    $(id+"Text").hidden = id !== model;
  }
  $("settingLabel").textContent = classical ? tr("Waiting temperature","Wartetemperatur") : tr("Final drive","Letzter Antrieb");
  const opts = classical ? Object.keys(traces.energy).map(k=>[k,format(k)+" Tc"]) :
    [["forward",tr("Forward (+1)","Vorwärts (+1)")],["reverse",tr("Reversed (−1)","Umgekehrt (−1)")]];
  $("setting").replaceChildren(...opts.map(([key,label])=>new Option(label,key)));
  $("setting").value = classical ? spin : drive;
  draw();
}

function translate() {
  document.documentElement.lang = tr("en","de");
  document.title = tr("Kovacs Memory · Does chocolate remember?", "Kovacs Memory · Kann sich Schokolade erinnern?");
  $("lang").textContent = tr("Deutsch","English");
  $("lang").lang = tr("de","en");
  document.querySelectorAll("[data-de]").forEach(node=>{
    node.dataset.en ??= node.textContent;
    node.textContent = tr(node.dataset.en, node.dataset.de);
  });
  document.querySelectorAll("[data-card],[data-guide]").forEach(node=>{
    const file = node.hasAttribute("data-card") ? tr("en","de") : tr("README","leitfaden");
    node.href = "https://github.com/uwarring82/kovacs-memory/blob/main/outreach/chocolate/"+file+".md";
  });
  document.querySelectorAll("[data-essay]").forEach(node=>node.href = "essay.html" + (german ? "?lang=de" : ""));
  show();
}

$("lang").onclick = () => {
  german = !german;
  history.replaceState(null,"",location.pathname + (german ? "?lang=de" : "") + location.hash);
  translate();
};
document.querySelectorAll("[data-answer]").forEach(b=>b.onclick=()=>{
  prediction = b.dataset.answer;
  show();
  $("feedback").focus();
});
$("reset").onclick=()=>{
  prediction = ""; spin = "0.50"; drive = "forward"; model = "spin";
  show();
  $("vote").querySelector("button").focus();
};
for (const id of ["spin","qubit"]) $(id).onclick=()=>{model = id; show();};
$("setting").onchange = e => {
  if (model === "spin") spin = e.target.value;
  else drive = e.target.value;
  draw();
};
window.addEventListener("resize",draw);
translate();
