import assert from "node:assert/strict";
import { test } from "node:test";
import { avatar } from "coquena-avatars";
import face from "coquena-avatars/face";
import llama from "coquena-avatars/face/llama";
import { Avatar } from "coquena-avatars/react";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const render = (props) => renderToStaticMarkup(createElement(Avatar, { seed: "user-123", variant: face, ...props }));
const svg = (html) => decodeURIComponent(html.match(/ src="data:image\/svg\+xml,([^"]*)"/)[1].replaceAll("&#x27;", "'"));

test("shows the avatar that avatar() returns", () => {
  assert.equal(svg(render()), avatar("user-123", { variant: face }));
  assert.match(svg(render({ variant: { llama } })), /aria-label="Llama"/);
});

test("color is optional", () => {
  assert.equal(svg(render({ color: "red" })), avatar("user-123", { variant: face, color: "red" }));
  assert.doesNotMatch(render({ color: "red" }), / color=/);
});

test("size is square, 40 by default", () => {
  assert.match(render(), / width="40" height="40"/);
  assert.match(render({ size: 64 }), / width="64" height="64"/);
});

test("decorative unless alt is given", () => {
  assert.match(render(), / alt=""/);
  assert.match(render({ alt: "Ana" }), / alt="Ana"/);
});

test("passes image attributes, but keeps the avatar", () => {
  const html = render({ className: "round", style: { color: "red" }, src: "x.png", srcSet: "x.png 2x" });
  assert.match(html, / class="round"/);
  assert.match(html, / style="color:red"/);
  assert.equal(svg(html), avatar("user-123", { variant: face }));
  assert.doesNotMatch(html, /x\.png/);

  const onClick = () => {};
  assert.equal(Avatar({ seed: 1, variant: face, onClick }).props.onClick, onClick);
});

test("server rendering is repeatable", () => {
  assert.equal(render(), render());
});
