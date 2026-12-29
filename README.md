# 🦙 coquena-avatars

Origami SVG avatars of 40 animals native to Argentina, in 4 styles and 8 colors. No dependencies.

![The 40 animals in the face style](assets/preview-face.png)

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

As an image source:

```js
img.src = `data:image/svg+xml,${encodeURIComponent(avatar("user-123", { style: face }))}`;
```

## Styles

Each style is a separate import, so you only bundle the ones you use.

| Import | Style | Best for | Size, gzipped |
|---|---|---|---|
| `coquena-avatars/face` | faces (8 animals keep the whole body) | 20-28px | about 40 kB |
| `coquena-avatars/small` | simplified origami | up to 48px | about 55 kB |
| `coquena-avatars/full` | full origami | above 48px | about 300 kB |
| `coquena-avatars/lowpoly` | low poly | large sizes | about 475 kB |

`full` and `lowpoly` are over 4 MB before compression. Use them on the server, or import only the animals you need.

## Single animals

```js
import llama from "coquena-avatars/face/llama";
import puma from "coquena-avatars/face/puma";

llama.red; // one SVG string
avatar("user-123", { style: { llama, puma } }); // choose only from these
```

Colors: `red`, `green`, `purple`, `orange`, `cyan`, `gray`, `yellow`, `blue`.

Adding, removing or reordering the animals in a set changes which avatar each seed gets.

## The name

Coquena is the guardian of the animals in Andean folklore, protector of the vicuñas and guanacos. In the Puna of Salta and Jujuy this is a living belief, and the name is used here with respect for the people who hold it.

## Develop

`npm test` builds `dist/` from `assets/` and runs the tests.

## License

- **Code:** [MIT](LICENSE).
- **Artwork** (the avatars in `assets/`, also when bundled into `dist/`): [CC BY 4.0](LICENSE-ARTWORK), © 2026 Alaa Saleh. If you show the avatars, give credit somewhere reasonable, such as an about or credits page:

> Avatars: [coquena-avatars](https://www.npmjs.com/package/coquena-avatars) by Alaa Saleh, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
