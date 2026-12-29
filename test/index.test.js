import assert from "node:assert/strict";
import { test } from "node:test";
import { avatar } from "coquena-avatars";
import face from "coquena-avatars/face";
import llama from "coquena-avatars/face/llama";
import full from "coquena-avatars/full";
import lowpoly from "coquena-avatars/lowpoly";
import small from "coquena-avatars/small";

const styles = { full, small, face, lowpoly };

test("every style has the same 40 animals in 8 colors", () => {
  for (const style of Object.values(styles)) {
    assert.deepEqual(Object.keys(style), Object.keys(face));
    assert.equal(Object.keys(style).length, 40);
    for (const animal of Object.values(style)) {
      assert.equal(new Set(Object.values(animal)).size, 8);
      for (const svg of Object.values(animal)) assert.match(svg, /^<svg [^]*<\/svg>$/);
    }
  }
});

test("seeds keep their avatar across releases and styles", () => {
  // If this fails, existing users' avatars change.
  for (const style of Object.values(styles)) {
    assert.equal(avatar("user-123", { style }), style["cardenal"].yellow);
  }
  assert.equal(avatar(7, { style: face }), avatar("7", { style: face }));
});

test("sequential seeds reach every avatar", () => {
  const seen = new Set();
  for (let i = 0; i < 5000; i++) seen.add(avatar(`user-${i}`, { style: face }));
  assert.equal(seen.size, 320);
});

test("a style can be a few chosen animals", () => {
  assert.ok(Object.values(llama).includes(avatar("user-123", { style: { llama } })));
});

test("gradient ids never collide between different avatars", () => {
  const owner = new Map();
  for (const svg of Object.values(styles).flatMap((s) => Object.values(s).flatMap(Object.values))) {
    for (const [, id] of svg.matchAll(/ id="([^"]+)"/g)) {
      assert.ok(!owner.has(id), `${id} is used by two avatars`);
      owner.set(id, svg);
    }
  }
});
