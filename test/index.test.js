import assert from "node:assert/strict";
import { test } from "node:test";
import { avatar } from "coquena-avatars";
import face, * as faceExports from "coquena-avatars/face";
import birds from "coquena-avatars/face/birds";
import gatoAndino from "coquena-avatars/face/gato-andino";
import llama from "coquena-avatars/face/llama";
import full from "coquena-avatars/full";
import small from "coquena-avatars/small";

const styles = { full, small, face };
const colors = ["red", "green", "purple", "orange", "cyan", "gray", "yellow", "blue", "original"];
const draw = (animal, color) => avatar("any", { variant: { animal }, color });

test("every style has the same 107 animals in 9 colors", () => {
  for (const style of Object.values(styles)) {
    assert.deepEqual(Object.keys(style), Object.keys(face));
    assert.equal(Object.keys(style).length, 107);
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
    assert.equal(avatar("user-123", { variant: style }), draw(style["oso-melero"], "cyan"));
  }
  assert.equal(avatar(7, { variant: face }), avatar("7", { variant: face }));
});

const nameOf = (svg) => svg.match(/aria-label="([^"]+)"/)[1];
const seeds = Array.from({ length: 5000 }, (_, i) => `user-${i}`);
const { puma, ...withoutPuma } = face;

test("adding or removing an animal only moves the seeds of that animal", () => {
  let moved = 0;
  for (const seed of seeds) {
    const all = avatar(seed, { variant: face });
    if (nameOf(all) === "Puma") moved++;
    else assert.equal(avatar(seed, { variant: withoutPuma }), all);
  }
  assert.ok(moved > 0 && moved < seeds.length * 0.04, `${moved} seeds moved`);
});

test("the order and labels of a set do not matter", () => {
  const relabeled = Object.fromEntries(Object.values(face).reverse().map((animal, i) => [`label${i}`, animal]));
  for (const seed of seeds.slice(0, 500)) {
    assert.equal(avatar(seed, { variant: relabeled }), avatar(seed, { variant: face }));
  }
});

test("the color does not depend on the set", () => {
  const background = (svg) => svg.match(/<circle [^>]*fill="([^"]+)"/)[1];
  for (const seed of seeds.slice(0, 500)) {
    assert.equal(background(avatar(seed, { variant: { llama, puma } })), background(avatar(seed, { variant: face })));
  }
});

test("animals are shared out evenly", () => {
  const counts = {};
  for (let i = 0; i < 20000; i++) {
    const name = nameOf(avatar(`user-${i}`, { variant: face }));
    counts[name] = (counts[name] ?? 0) + 1;
  }
  const share = 20000 / 107;
  assert.equal(Object.keys(counts).length, 107);
  for (const [name, count] of Object.entries(counts)) {
    assert.ok(count > share * 0.75 && count < share * 1.25, `${name}: ${count}`);
  }
});

test("sequential seeds reach every avatar in the 8 paper colors, never the original", () => {
  const seen = new Set();
  for (let i = 0; i < 10000; i++) seen.add(avatar(`user-${i}`, { variant: face }));
  assert.equal(seen.size, 856);
  for (const animal of Object.values(face)) assert.ok(!seen.has(draw(animal, "original")));
});

test("a style can be a few chosen animals", () => {
  for (let i = 0; i < 50; i++) assert.match(avatar(i, { variant: { llama } }), /aria-label="Llama"/);
});

test("color changes the color, not the animal", () => {
  assert.equal(avatar("user-123", { variant: face, color: "red" }), draw(face["oso-melero"], "red"));
  assert.equal(avatar("user-123", { variant: face, color: "original" }), draw(face["oso-melero"], "original"));
});

test("every animal can be imported by its name in camel case", () => {
  const { default: all, ...named } = faceExports;
  assert.equal(named.gatoAndino, gatoAndino);
  assert.equal(named.llama, llama);
  assert.deepEqual(new Set(Object.values(named)), new Set(Object.values(all)));
  assert.equal(Object.keys(named).length, 107);
});

test("the groups hold every animal once", async () => {
  for (const [name, style] of Object.entries(styles)) {
    const groups = await Promise.all(["mammals", "birds", "others"].map((group) => import(`coquena-avatars/${name}/${group}`)));
    const members = groups.flatMap((group) => Object.entries(group.default));
    assert.equal(members.length, 107);
    assert.deepEqual(Object.fromEntries(members), style);
  }
  const names = Object.values(birds).map((bird) => nameOf(draw(bird)));
  for (let i = 0; i < 200; i++) assert.ok(names.includes(nameOf(avatar(i, { variant: birds }))));
});

test("a variant that is not a set of animals is rejected", () => {
  for (const variant of ["face", "", undefined, null, {}, llama, faceExports]) {
    assert.throws(() => avatar("user-123", { variant }), /import face from "coquena-avatars\/face"/);
  }
  assert.throws(() => avatar("user-123"), /import face from "coquena-avatars\/face"/);
});

test("unknown colors are rejected", () => {
  for (const color of ["rde", "constructor", ""]) {
    assert.throws(() => avatar("user-123", { variant: face, color }), (error) => {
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
