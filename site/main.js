import full from "../dist/full.js";
import { avatar } from "../src/index.js";
import { colors, fromHash, toHash } from "./share.js";
import { animals, text } from "./text.js";

const $ = (id) => document.getElementById(id);
const sets = { full };
const load = { small: () => import("../dist/small.js"), face: () => import("../dist/face.js") };
const EXAMPLE = "user-123"; // shown while the name box is empty

const state = { name: "", color: "", style: "full" };
const list = { color: "original", style: "full" }; // the animals tab has its own choices
let lang = navigator.language.toLowerCase().startsWith("es") ? "es" : "en";
let shown; // the avatar on screen: { svg, animal, color }

const calm = matchMedia("(prefers-reduced-motion: reduce)");

const say = (key) => text[lang][key];
const uri = (svg) => `data:image/svg+xml,${encodeURIComponent(svg)}`;
const choices = () => ({ ...state, name: state.name || EXAMPLE });

function title(animal) {
  const [es, en] = animals[animal];
  if (lang === "es") return es;
  const same = es.localeCompare(en, "en", { sensitivity: "base" }) === 0; // equal but for accents
  return same ? en : `${en} (${es})`;
}

let hide;
function notify(message) {
  $("status").textContent = message;
  clearTimeout(hide);
  hide = setTimeout(() => ($("status").textContent = ""), 5000);
}

// The page wears the avatar's color only while the avatar is open.
function paintPage() {
  document.documentElement.dataset.color = $("you").hidden ? "original" : shown.color;
}

function showAvatar() {
  const { name, color, style } = choices();
  const svg = avatar(name, { variant: sets[style], color: color || undefined });
  const changed = shown && shown.svg !== svg;
  const label = svg.match(/aria-label="([^"]+)"/)[1];
  shown = {
    svg,
    animal: Object.keys(animals).find((key) => animals[key][0] === label),
    color: color || colors.find((c) => avatar(name, { variant: sets[style], color: c }) === svg),
  };
  paintPage();
  $("avatar").src = uri(svg);
  if (changed && !calm.matches) {
    $("avatar").animate([{ transform: "scale(.92) rotate(-3deg)" }, { transform: "none" }], {
      duration: 500,
      easing: "cubic-bezier(.3,1.6,.5,1)",
    });
  }
  $("avatar").alt = `${title(shown.animal)}, ${say(shown.color).toLowerCase()}`;
  $("animal").textContent = title(shown.animal);
  $("example").hidden = state.name !== "";
  $("link").hidden = true;
}

const drawOne = (animal) => avatar("", { variant: { animal: sets[list.style][animal] }, color: list.color });

function showAll() {
  $("grid").replaceChildren(
    ...Object.keys(animals).map((animal) => {
      const button = document.createElement("button");
      const image = new Image(120, 120);
      image.src = uri(drawOne(animal));
      image.alt = "";
      button.append(image, title(animal));
      button.onclick = () => {
        $("large").src = image.src;
        $("large").alt = title(animal);
        $("largeName").textContent = title(animal);
        $("dialog").showModal();
      };
      const item = document.createElement("li");
      item.append(button);
      return item;
    }),
  );
}

function showText() {
  document.documentElement.lang = lang;
  document.title = `${say("title")} · coquena-avatars`;
  for (const element of document.querySelectorAll("[data-t]")) {
    element.textContent = say(element.dataset.t).replace("{n}", Object.keys(animals).length);
  }
  for (const element of document.querySelectorAll("[data-label]")) {
    element.setAttribute("aria-label", say(element.dataset.label));
  }
}

function showControls() {
  $("name").value = state.name;
  for (const input of document.querySelectorAll("input[type=radio]")) {
    const chosen = { color: state.color, style: state.style, "list-color": list.color, "list-style": list.style, lang };
    input.checked = input.value === chosen[input.name];
  }
}

function showEverything() {
  showText();
  showControls();
  showAvatar();
  showAll();
}

async function setStyle(view, style, show) {
  view.wanted = style;
  try {
    sets[style] ??= (await load[style]()).default;
  } catch {
    showControls();
    notify(say("failed"));
    return;
  }
  if (view.wanted !== style) return; // another style was chosen while this one loaded
  view.style = style;
  show();
}

function openLink() {
  const { style, ...rest } = fromHash(location.hash);
  $("name").value = rest.name;
  Object.assign(state, rest, { name: $("name").value }); // as the box shows it, without line breaks
  showEverything();
  if (style !== state.style) setStyle(state, style, showAvatar).then(showControls);
}

async function copy(value, fallback) {
  try {
    await navigator.clipboard.writeText(value);
    notify(say("copied"));
  } catch {
    fallback();
    notify(say("selectIt"));
  }
}

function download(blob, extension) {
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = `${shown.animal}-${shown.color}.${extension}`;
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 10000);
}

async function png() {
  const image = new Image();
  // Firefox only draws an SVG on a canvas when it has a size.
  image.src = uri(shown.svg.replace("<svg ", '<svg width="512" height="512" '));
  await image.decode();
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = 512;
  canvas.getContext("2d").drawImage(image, 0, 0, 512, 512);
  return new Promise((resolve, reject) => canvas.toBlob((blob) => (blob ? resolve(blob) : reject()), "image/png"));
}

$("name").oninput = (event) => {
  state.name = event.target.value;
  showAvatar();
};
document.addEventListener("change", ({ target }) => {
  if (target.name === "color") {
    state.color = target.value;
    showAvatar();
  } else if (target.name === "style") {
    setStyle(state, target.value, showAvatar);
  } else if (target.name === "list-color") {
    list.color = target.value;
    showAll();
  } else if (target.name === "list-style") {
    setStyle(list, target.value, showAll);
  } else if (target.name === "lang") {
    lang = target.value;
    showText();
    showAvatar();
    showAll();
  }
});
$("svg").onclick = () => download(new Blob([shown.svg], { type: "image/svg+xml" }), "svg");
$("png").onclick = () => png().then((blob) => download(blob, "png"), () => notify(say("failed")));
$("share").onclick = () => {
  const link = location.href.split("#")[0] + toHash(choices());
  copy(link, () => {
    $("link").hidden = false;
    $("link").value = link;
    $("link").select();
  });
};
const copyCode = (code) => copy(code.textContent, () => getSelection().selectAllChildren(code));
for (const button of document.querySelectorAll("[data-copy]")) button.onclick = () => copyCode($(button.dataset.copy));
$("copyCode").onclick = () => copyCode(document.querySelector(".code [role=tabpanel]:not([hidden]) pre code"));

function openTab(chosen) {
  for (const tab of chosen.parentElement.children) {
    tab.ariaSelected = String(tab === chosen);
    tab.tabIndex = tab === chosen ? 0 : -1;
    $(tab.getAttribute("aria-controls")).hidden = tab !== chosen;
  }
  paintPage();
}
for (const tab of document.querySelectorAll("[role=tab]")) {
  tab.onclick = () => openTab(tab);
  tab.onkeydown = ({ key }) => {
    if (key !== "ArrowRight" && key !== "ArrowLeft") return;
    const next =
      key === "ArrowRight"
        ? (tab.nextElementSibling ?? tab.parentElement.firstElementChild)
        : (tab.previousElementSibling ?? tab.parentElement.lastElementChild);
    openTab(next);
    next.focus();
  };
}

// A click on the backdrop lands on the dialog itself, outside its box.
$("dialog").onclick = ({ target, clientX, clientY }) => {
  const box = $("dialog").getBoundingClientRect();
  const inside = clientX >= box.left && clientX <= box.right && clientY >= box.top && clientY <= box.bottom;
  if (target === $("dialog") && !inside) $("dialog").close();
};

// The animals tab gets its own copy of the color and style controls, without "from the name".
const controls = $("choose").cloneNode(true);
controls.removeAttribute("id");
controls.querySelector("[value='']").parentElement.remove();
for (const input of controls.querySelectorAll("input")) input.name = `list-${input.name}`;
$("allNote").after(controls);

addEventListener("hashchange", () => {
  openTab($("tab-you"));
  openLink();
});
openLink();
