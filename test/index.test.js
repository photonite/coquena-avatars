import assert from "node:assert/strict";
import { test } from "node:test";
import { avatar } from "coquena-avatars";
import face from "coquena-avatars/face";
import llama from "coquena-avatars/face/llama";
import full from "coquena-avatars/full";
import small from "coquena-avatars/small";

const styles = { full, small, face };
const colors = ["red", "green", "purple", "orange", "cyan", "gray", "yellow", "blue"];
const draw = (animal, color) => avatar("any", { style: { animal }, color });

test("every style has the same 58 animals in 8 colors", () => {
  for (const style of Object.values(styles)) {
    assert.deepEqual(Object.keys(style), Object.keys(face));
    assert.equal(Object.keys(style).length, 58);
    for (const animal of Object.values(style)) {
      const svgs = colors.map((color) => draw(animal, color));
      assert.equal(new Set(svgs).size, 8);
      for (const svg of svgs) assert.match(svg, /^<svg [^$]*<\/svg>$/); // no unfilled $ slots
    }
  }
});

test("seeds keep their avatar across releases and styles", () => {
  // If this fails, existing users' avatars change.
  for (const style of Object.values(styles)) {
    assert.equal(avatar("user-123", { style }), draw(style["llama"], "green"));
  }
  assert.equal(avatar(7, { style: face }), avatar("7", { style: face }));
});

test("sequential seeds reach every avatar", () => {
  const seen = new Set();
  for (let i = 0; i < 5000; i++) seen.add(avatar(`user-${i}`, { style: face }));
  assert.equal(seen.size, 464);
});

test("a style can be a few chosen animals", () => {
  for (let i = 0; i < 50; i++) assert.match(avatar(i, { style: { llama } }), /aria-label="Llama"/);
});

test("color changes the color, not the animal", () => {
  assert.equal(avatar("user-123", { style: face, color: "red" }), draw(face["llama"], "red"));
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
