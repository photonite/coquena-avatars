import assert from "node:assert/strict";
import { test } from "node:test";
import { avatar } from "coquena-avatars";
import face from "coquena-avatars/face";
import llama from "coquena-avatars/face/llama";
import full from "coquena-avatars/full";
import small from "coquena-avatars/small";

const styles = { full, small, face };
const colors = ["red", "green", "purple", "orange", "cyan", "gray", "yellow", "blue", "original"];
const draw = (animal, color) => avatar("any", { style: { animal }, color });

test("every style has the same 58 animals in 9 colors", () => {
  for (const style of Object.values(styles)) {
    assert.deepEqual(Object.keys(style), Object.keys(face));
    assert.equal(Object.keys(style).length, 58);
    for (const [name, animal] of Object.entries(style)) {
      assert.equal(animal.name, name);
      const svgs = colors.map((color) => draw(animal, color));
      assert.equal(new Set(svgs).size, 9);
      for (const svg of svgs) assert.match(svg, /^<svg [^$]*<\/svg>$/); // no unfilled $ slots
    }
  }
});

test("seeds keep their avatar across releases and styles", () => {
  // If this fails, existing users' avatars change.
  for (const style of Object.values(styles)) {
    assert.equal(avatar("user-123", { style }), draw(style["tatu-carreta"], "cyan"));
  }
  assert.equal(avatar(7, { style: face }), avatar("7", { style: face }));
});

const nameOf = (svg) => svg.match(/aria-label="([^"]+)"/)[1];
const seeds = Array.from({ length: 5000 }, (_, i) => `user-${i}`);
const { puma, ...withoutPuma } = face;

test("adding or removing an animal only moves the seeds of that animal", () => {
  let moved = 0;
  for (const seed of seeds) {
    const all = avatar(seed, { style: face });
    if (nameOf(all) === "Puma") moved++;
    else assert.equal(avatar(seed, { style: withoutPuma }), all);
  }
  assert.ok(moved > 0 && moved < seeds.length * 0.04, `${moved} seeds moved`);
});

test("the order and labels of a set do not matter", () => {
  const relabeled = Object.fromEntries(Object.values(face).reverse().map((animal, i) => [`label${i}`, animal]));
  for (const seed of seeds.slice(0, 500)) {
    assert.equal(avatar(seed, { style: relabeled }), avatar(seed, { style: face }));
  }
});

test("the color does not depend on the set", () => {
  const background = (svg) => svg.match(/<circle [^>]*fill="([^"]+)"/)[1];
  for (const seed of seeds.slice(0, 500)) {
    assert.equal(background(avatar(seed, { style: { llama, puma } })), background(avatar(seed, { style: face })));
  }
});

test("animals are shared out evenly", () => {
  const counts = {};
  for (let i = 0; i < 20000; i++) {
    const name = nameOf(avatar(`user-${i}`, { style: face }));
    counts[name] = (counts[name] ?? 0) + 1;
  }
  const share = 20000 / 58;
  assert.equal(Object.keys(counts).length, 58);
  for (const [name, count] of Object.entries(counts)) {
    assert.ok(count > share * 0.75 && count < share * 1.25, `${name}: ${count}`);
  }
});

test("sequential seeds reach every avatar in the 8 paper colors, never the original", () => {
  const seen = new Set();
  for (let i = 0; i < 5000; i++) seen.add(avatar(`user-${i}`, { style: face }));
  assert.equal(seen.size, 464);
  for (const animal of Object.values(face)) assert.ok(!seen.has(draw(animal, "original")));
});

test("a style can be a few chosen animals", () => {
  for (let i = 0; i < 50; i++) assert.match(avatar(i, { style: { llama } }), /aria-label="Llama"/);
});

test("color changes the color, not the animal", () => {
  assert.equal(avatar("user-123", { style: face, color: "red" }), draw(face["tatu-carreta"], "red"));
  assert.equal(avatar("user-123", { style: face, color: "original" }), draw(face["tatu-carreta"], "original"));
});

test("unknown colors are rejected", () => {
  for (const color of ["rde", "constructor", ""]) {
    assert.throws(() => avatar("user-123", { style: face, color }), (error) => {
      assert.ok(error.message.includes(`"${color}"`));
      for (const valid of colors) assert.ok(error.message.includes(valid));
      return true;
    });
  }
});

test("gradient ids never collide between different avatars", () => {
  const owner = new Map();
  const animals = Object.values(styles).flatMap(Object.values);
  for (const svg of animals.flatMap((animal) => colors.map((color) => draw(animal, color)))) {
    for (const [, id] of svg.matchAll(/ id="([^"]+)"/g)) {
      assert.ok(!owner.has(id), `${id} is used by two avatars`);
      owner.set(id, svg);
    }
  }
});
