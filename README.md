# 🦙 coquena-avatars

Origami SVG avatars of 58 animals of Argentina, in 3 styles and 8 colors, plus their natural colors. No dependencies, with an optional React component.

**[Try them with your name](https://photonite.github.io/coquena-avatars/)**

![The 58 animals in the face style](assets/preview-face.png)

## Use

```sh
npm install coquena-avatars
```

```js
import { avatar } from "coquena-avatars";
import face from "coquena-avatars/face";

element.innerHTML = avatar("user-123", { style: face });
```

`avatar` returns an SVG string. The same seed always gives the same animal and color, in every style. The SVG has no fixed size, so set the size on its container.

To choose the color yourself, pass `color`. The animal stays the same:

```js
avatar("user-123", { style: face, color: "red" });
```

Colors: `red`, `green`, `purple`, `orange`, `cyan`, `gray`, `yellow`, `blue`, and `original`, which shows the animal in its natural colors. Any other value throws an error. The seed only picks among the first 8, so you get `original` only by asking for it.

![The 58 animals in their natural colors](assets/preview-original.png)

As an image source:

```js
img.src = `data:image/svg+xml,${encodeURIComponent(avatar("user-123", { style: face }))}`;
```

## React

```jsx
import { Avatar } from "coquena-avatars/react";
import face from "coquena-avatars/face";

<Avatar seed="user-123" animals={face} size={40} />
```

`Avatar` renders an `<img>` and works in server components. It needs React 18 or later. `size` is in pixels, 40 by default. `color` is optional, as in `avatar`. Other `<img>` props, such as `className`, `style` and `loading`, are passed on.

The image has an empty `alt`, because avatars usually sit next to a name. If the avatar stands alone, pass one: `alt="Ana"`.

If your site sets a Content Security Policy, `img-src` must allow `data:`.

## Styles

Each style is a separate import, so you only bundle the ones you use.

| Import | Style | Best for | Size, gzipped |
|---|---|---|---|
| `coquena-avatars/face` | faces (13 animals keep the whole body) | 20-28px | about 43 kB |
| `coquena-avatars/small` | simplified origami | up to 48px | about 57 kB |
| `coquena-avatars/full` | full origami | above 48px | about 195 kB |

To make a bundle smaller, import only the animals you need.

## Single animals

```js
import llama from "coquena-avatars/face/llama";
import puma from "coquena-avatars/face/puma";

avatar("user-123", { style: { llama, puma } }); // choose only from these
avatar("user-123", { style: { llama }, color: "red" }); // always a red llama
```

Adding an animal to a set changes only the seeds that get the new animal, about 2% with all 58. Removing one changes only the seeds that had it. The order doesn't matter.

## The name

Coquena is the guardian of the animals in Andean folklore, protector of the vicuñas and guanacos. In the Puna of Salta and Jujuy this is a living belief, and the name is used here with respect for the people who hold it.

## Develop

`npm test` builds `dist/` from `assets/` and runs the tests. `npm run site` builds the [gallery page](https://photonite.github.io/coquena-avatars/) into `site/dist/`.

## License

- **Code:** [MIT](LICENSE).
- **Artwork** (the avatars in `assets/`, also when bundled into `dist/`): [CC BY 4.0](LICENSE-ARTWORK), © 2026 Alaa Saleh. If you show the avatars, give credit somewhere reasonable, such as an about or credits page:

> Avatars: [coquena-avatars](https://www.npmjs.com/package/coquena-avatars) by Alaa Saleh, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
