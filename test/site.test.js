import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { avatar } from "coquena-avatars";
import face from "coquena-avatars/face";
import { transformSync } from "esbuild";
import { colors, fromHash, toHash } from "../site/share.js";
import { animals, text } from "../site/text.js";

test("every animal has its Spanish and English name", () => {
  assert.deepEqual(Object.keys(animals), Object.keys(face));
  for (const [animal, [es, en]] of Object.entries(animals)) {
    assert.ok(face[animal].svg.includes(`aria-label="${es}"`), animal);
    assert.ok(en, animal);
  }
});

test("both languages have the same texts", () => {
  assert.deepEqual(Object.keys(text.es), Object.keys(text.en));
  for (const color of colors) assert.ok(text.es[color]);
});

const names = ["Ana", `"quotes" 'and' \`ticks\``, "line\nbreak\u2028", "</script><b>&amp;{x}", "Ñandú 🦙", "\\"];

test("links keep the choices", () => {
  for (const name of names) {
    for (const choices of [{ name, color: "red", style: "full" }, { name, color: "", style: "face" }]) {
      assert.deepEqual(fromHash(toHash(choices)), choices);
    }
  }
});

test("damaged links keep what is valid", () => {
  assert.deepEqual(fromHash("#name=Ana&color=pink&style=constructor"), { name: "Ana", color: "", style: "full" });
  assert.deepEqual(fromHash("#%E0%A4%A&&=="), { name: "", color: "", style: "full" });
  assert.deepEqual(fromHash(""), { name: "", color: "", style: "full" });
});

const run = (code) => execFileSync(process.execPath, ["--input-type=module", "-e", code], { encoding: "utf8" });

test("the code samples on the page work", () => {
  const page = readFileSync(new URL("../site/index.html", import.meta.url), "utf8");
  const sample = (id) => page.match(new RegExp(`<code id="${id}">([^]*?)</code>`))[1].replaceAll("&lt;", "<");
  const expected = avatar("user-123", { variant: face, color: "original" });
  assert.equal(run(`${sample("js")}\nprocess.stdout.write(svg);`), expected);

  assert.equal(run(`${sample("imports")}\nprocess.stdout.write(String(Object.keys(mine).length));`), "37");

  const jsx = sample("react").replace("\n<Avatar", "\nconst element = <Avatar");
  const { code } = transformSync(jsx, { loader: "jsx", jsx: "automatic" });
  const src = run(`${code}\nprocess.stdout.write(element.type(element.props).props.src);`);
  assert.equal(decodeURIComponent(src.replace("data:image/svg+xml,", "")), expected);
});
