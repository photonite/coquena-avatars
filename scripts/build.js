// Turns assets/ into dist/<style>.js (all animals) and dist/<style>/<animal>.js (one animal, 8 colors).
import { mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";

const root = new URL("../", import.meta.url);
const styles = { full: "svg", small: "svg-small", face: "svg-face", lowpoly: "svg-lowpoly" };
const colors = ["red", "green", "purple", "orange", "cyan", "gray", "yellow", "blue"];

rmSync(new URL("dist", root), { recursive: true, force: true });
for (const [style, folder] of Object.entries(styles)) {
  const source = new URL(`assets/${folder}/`, root);
  const out = new URL(`dist/${style}/`, root);
  mkdirSync(out, { recursive: true });
  const animals = readdirSync(source).filter((f) => f.endsWith(".svg")).map((f) => f.slice(0, -4)).sort();

  for (const animal of animals) {
    const svgs = Object.fromEntries(
      colors.map((c) => [c, readFileSync(new URL(`papers/${animal}-${c}.svg`, source), "utf8").trim()]),
    );
    writeFileSync(new URL(`${animal}.js`, out), `export default ${JSON.stringify(svgs)};\n`);
    writeFileSync(
      new URL(`${animal}.d.ts`, out),
      `declare const animal: import("../../src/index.js").Animal;\nexport default animal;\n`,
    );
  }

  const imports = animals.map((a, i) => `import a${i} from "./${style}/${a}.js";\n`).join("");
  const entries = animals.map((a, i) => `  "${a}": a${i},\n`).join("");
  writeFileSync(new URL(`../${style}.js`, out), `${imports}export default {\n${entries}};\n`);
  writeFileSync(
    new URL(`../${style}.d.ts`, out),
    `declare const style: Record<\n${animals.map((a) => `  | "${a}"\n`).join("")}, import("../src/index.js").Animal>;\nexport default style;\n`,
  );
}
