import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { fileURLToPath } from "node:url";
import { gzipSync } from "node:zlib";
import { build } from "esbuild";

const root = fileURLToPath(new URL("../", import.meta.url));
const readme = readFileSync(new URL("../README.md", import.meta.url), "utf8");
const groups = JSON.parse(readFileSync(new URL("../assets/groups.json", import.meta.url), "utf8"));
const camelCase = (name) => name.replace(/-(.)/g, (_, letter) => letter.toUpperCase());

async function bundle(imports, variant) {
  const contents = `import { avatar } from "coquena-avatars"; ${imports} console.log(avatar("Ana", { variant: ${variant} }));`;
  const options = { bundle: true, minify: true, format: "esm", charset: "utf8", write: false };
  const { outputFiles } = await build({ stdin: { contents, resolveDir: root }, ...options });
  return outputFiles[0].text;
}
const byName = (style, names) => bundle(`import { ${names} } from "coquena-avatars/${style}";`, `{ ${names} }`);
const animalsIn = (code) => new Set([...code.matchAll(/aria-label="([^"]+)"/g)].map((match) => match[1])).size;

test("a bundle holds only the imported animals", async () => {
  assert.equal(animalsIn(await bundle('import llama from "coquena-avatars/face/llama";', "{ llama }")), 1);
  assert.equal(animalsIn(await byName("face", ["llama", "puma"])), 2);
  assert.equal(animalsIn(await bundle('import birds from "coquena-avatars/face/birds";', "birds")), groups.birds.length);
  assert.equal(animalsIn(await bundle('import face from "coquena-avatars/face";', "face")), 107);
});

// A mix of large and small drawings, for the rows with a number of animals.
const mix =
  "llama puma condor yaguarete carpincho tucan hornero pinguino orca mulita zorroGris flamenco guanaco coati tortuga nandu tapir pudu chinchilla lechuza".split(" ");

test("the sizes in the README are true", async () => {
  const rows = [...readme.matchAll(/^\| (\d+) (animals?|mammals|birds|others) \| ([\d.]+) kB \| ([\d.]+) kB \| ([\d.]+) kB \|$/gm)];
  assert.equal(rows.length, 8);
  for (const [, count, kind, ...sizes] of rows) {
    for (const [i, style] of ["face", "small", "full"].entries()) {
      const set = groups[kind] ? `${style}/${kind}` : style;
      const whole = kind in groups || count === "107";
      const code = whole ? await bundle(`import set from "coquena-avatars/${set}";`, "set") : await byName(style, mix.slice(0, count));
      assert.equal(animalsIn(code), Number(count));
      const size = gzipSync(code).length / 1000;
      assert.ok(Math.abs(size / sizes[i] - 1) < 0.05, `README: ${count} ${kind}, ${style} is ${sizes[i]} kB, but measures ${size.toFixed(1)} kB`);
    }
  }
});

test("the README lists the import name of every animal", () => {
  for (const [group, names] of Object.entries(groups)) {
    const list = readme.match(new RegExp(`^\\*\\*\`${group}\` \\((\\d+)\\):\\*\\* (.*)$`, "m"));
    assert.equal(Number(list[1]), names.length);
    assert.deepEqual([...list[2].matchAll(/`(\w+)`/g)].map((match) => match[1]), names.map(camelCase));
  }
});
