# Design

## Context

`avatar(seed, { style })` returns an SVG string, where `style` is an imported set of animals. The package is ESM with no dependencies, hand-written `.d.ts` files and no compile step for `src/`. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**
- A thin wrapper over `avatar()`, with no second way of choosing an avatar.
- No JSX build step.

**Non-Goals:**
- Loading styles on demand. Apps can use `React.lazy` or dynamic `import()`.
- Ref forwarding on React 18. On React 19, `ref` already works as an ordinary prop.

## Decisions

**The animal set is the `animals` prop, not `style`.** In React, `style` means CSS. `<Avatar seed="user-123" animals={face} />` leaves `style` free, and also reads well for `animals={{ llama, puma }}`. Alternative: reuse `style` to match `avatar()`. Rejected, because it would block inline CSS and confuse React users.

**Render an `<img>` with a data URI, not inline SVG.** An image needs no `dangerouslySetInnerHTML`, keeps gradient ids out of the page, and gives sizing, `alt` and lazy loading for free. Alternative: inline SVG in a `<span>`. It would avoid the CSP limit below and allow CSS into the drawing, but the artwork isn't meant to be restyled.

**`alt` defaults to an empty string.** Avatars usually sit beside the person's name, so announcing "Llama" is noise. Callers pass `alt` when the avatar stands alone.

**`size` sets both `width` and `height`, default 40.** The SVGs have no fixed size, so an `<img>` without one would render at an unpredictable size.

**A separate `coquena-avatars/react` entry using `createElement`.** This keeps React out of the core and needs no JSX compile step. The component uses no hooks, so it also works as a server component.

**Optional peer dependency `react >=18`.** Marked optional in `peerDependenciesMeta`, so npm doesn't install React for everyone else.

## Risks / Trade-offs

- [A strict Content Security Policy blocks data URIs] → The README says `img-src` must allow `data:`.
- [`full` and `lowpoly` data URIs make large server-rendered HTML, repeated per avatar] → The README examples use `face`.
- [Dev dependencies add a lockfile and `node_modules`] → Only for development; neither is published.
