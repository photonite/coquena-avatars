// Turns assets/ into dist/<style>.js (all animals), dist/<style>/<group>.js and dist/<style>/<animal>.js (one animal).
// An animal is { name, svg, colors }: svg has $0; $1; ... for colours and $c; for the colour name, colors has 6 hex digits per slot.
import { mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";

const root = new URL("../", import.meta.url);
const styles = { full: "svg", small: "svg-small", face: "svg-face" };
const colors = ["red", "green", "purple", "orange", "cyan", "gray", "yellow", "blue", "original"];

const groups = JSON.parse(readFileSync(new URL("assets/groups.json", root), "utf8"));
const camelCase = (name) => name.replace(/-(.)/g, (_, letter) => letter.toUpperCase());

function pack(animal, source) {
  const svg = readFileSync(new URL(`${animal}.svg`, source), "utf8").trim();
  const palettes = JSON.parse(readFileSync(new URL(`colors/${animal}.json`, source), "utf8"));
  const used = svg.match(/#[0-9a-f]{6}/g);
  const values = colors.map((c) => palettes[c].split(" "));
  const drawn = colors.find((c) => palettes[c] === used.join(" "));
  if (!drawn || values.some((v) => v.length !== used.length)) {
    throw new Error(`${source.pathname}colors/${animal}.json does not match ${animal}.svg`);
  }

  // Parts that share a value in every color share a slot.
  const slots = new Map();
  let i = 0;
  const template = svg
    .replaceAll(`${animal}-${drawn}-`, `${animal}-$c;-`)
    .replace(/#[0-9a-f]{6}/g, () => {
      const key = values.map((v) => v[i].slice(1)).join();
      i++;
      if (!slots.has(key)) slots.set(key, slots.size);
      return `$${slots.get(key)};`;
    });
  const rows = [...slots.keys()].map((key) => key.split(","));
  return { name: animal, svg: template, colors: Object.fromEntries(colors.map((c, n) => [c, rows.map((row) => row[n]).join("")])) };
}

// A module and its types, whose default export holds the given animals by name.
function writeSet(name, animals, folder, types, names = ["", ""]) {
  const imports = animals.map((a, i) => `import a${i} from "${folder}${a}.js";\n`).join("");
  const entries = animals.map((a, i) => `  "${a}": a${i},\n`).join("");
  const keys = animals.map((a) => `  | "${a}"\n`).join("");
  writeFileSync(new URL(`dist/${name}.js`, root), `${names[0]}${imports}export default {\n${entries}};\n`);
  writeFileSync(
    new URL(`dist/${name}.d.ts`, root),
    `import type { Animal } from "${types}";\n${names[1]}declare const animals: Record<\n${keys}, Animal>;\nexport default animals;\n`,
  );
}

rmSync(new URL("dist", root), { recursive: true, force: true });
for (const [style, folder] of Object.entries(styles)) {
  const source = new URL(`assets/${folder}/`, root);
  const out = new URL(`dist/${style}/`, root);
  mkdirSync(out, { recursive: true });
  const animals = readdirSync(source).filter((f) => f.endsWith(".svg")).map((f) => f.slice(0, -4)).sort();

  for (const animal of animals) {
    writeFileSync(new URL(`${animal}.js`, out), `export default ${JSON.stringify(pack(animal, source))};\n`);
    writeFileSync(
      new URL(`${animal}.d.ts`, out),
      `declare const animal: import("../../src/index.js").Animal;\nexport default animal;\n`,
    );
  }

  const grouped = Object.values(groups).flat().sort();
  if (grouped.join() !== animals.join() || Object.keys(groups).some((group) => animals.includes(group))) {
    throw new Error(`assets/groups.json must list each animal of assets/${folder}/ exactly once, under a name no animal has`);
  }

  for (const [group, members] of Object.entries(groups)) writeSet(`${style}/${group}`, members, "./", "../../src/index.js");
  // Named exports let bundlers drop the animals an app doesn't import.
  writeSet(style, animals, `./${style}/`, "../src/index.js", [
    animals.map((a) => `export { default as ${camelCase(a)} } from "./${style}/${a}.js";\n`).join(""),
    animals.map((a) => `export const ${camelCase(a)}: Animal;\n`).join(""),
  ]);
}
