# 🦙 coquena-avatars

Origami SVG avatars of 107 animals of Argentina. The same user always gets the same animal.

**[Try it with your name](https://photonite.github.io/coquena-avatars/)**

![The 107 animals in their natural colors](assets/preview-original.png)

- **Small:** import only the animals you want, from 1.9 kB.
- **No dependencies,** no requests: avatars are made in your app, and no user data leaves it.
- **3 styles,** 8 paper colors and the animals' natural colors.
- **Works anywhere:** browsers, Node.js, server rendering, with TypeScript types and an optional React component.

## Quick start

```sh
npm install coquena-avatars
```

With React:

```jsx
import { Avatar } from "coquena-avatars/react";
import face from "coquena-avatars/face";

<Avatar seed="user-123" variant={face} />
```

With plain JavaScript, `avatar` returns an SVG string:

```js
import { avatar } from "coquena-avatars";
import face from "coquena-avatars/face";

const svg = avatar("user-123", { variant: face });
```

`seed` is any text or number that identifies the user, such as an id.

## Choose a style

Each style has the same animals and is a separate import.

| Import | Looks like | Best at |
|---|---|---|
| `coquena-avatars/face` | <img src="assets/svg-face/llama.svg" width="96" alt=""> <img src="assets/svg-face/yaguarete.svg" width="96" alt=""> <img src="assets/svg-face/aguila-harpia.svg" width="96" alt=""> | 20 to 28 px |
| `coquena-avatars/small` | <img src="assets/svg-small/llama.svg" width="96" alt=""> <img src="assets/svg-small/yaguarete.svg" width="96" alt=""> <img src="assets/svg-small/aguila-harpia.svg" width="96" alt=""> | up to 48 px |
| `coquena-avatars/full` | <img src="assets/svg/llama.svg" width="96" alt=""> <img src="assets/svg/yaguarete.svg" width="96" alt=""> <img src="assets/svg/aguila-harpia.svg" width="96" alt=""> | above 48 px |

In the face style, 22 animals that are hard to tell by their face keep the whole body.

## Choose the animals

`variant` takes any set of animals. Your bundle only holds the ones you import.

```js
// All 107
import face from "coquena-avatars/face";
avatar("user-123", { variant: face });

// The ones you pick
import { llama, puma, gatoAndino } from "coquena-avatars/face";
avatar("user-123", { variant: { llama, puma, gatoAndino } });

// A group: mammals, birds or others (reptiles, frogs and fish)
import birds from "coquena-avatars/face/birds";
avatar("user-123", { variant: birds });

// A group and more
avatar("user-123", { variant: { ...birds, llama } });
```

Each animal also has its own file, for tools that don't remove unused code: `import llama from "coquena-avatars/face/llama"`.

**Choose your set before you launch.** The seed picks among the animals you pass, so another set gives some users another animal:

- Adding an animal changes only the users who get the new one, about 1% when you have all 107.
- Removing an animal changes only the users who had it.
- The order doesn't matter.

<details>
<summary>All 107 animals and their import names</summary>

**`mammals` (56):** `aguaraGuazu` (maned wolf), `aguaraPope` (crab-eating raccoon), `alpaca` (alpaca), `ballenaFranca` (southern right whale), `caiNegro` (black capuchin), `caraya` (black howler monkey), `carayaRojo` (brown howler monkey), `carpincho` (capybara), `chinchilla` (chinchilla), `chinchillon` (mountain viscacha), `ciervoDeLosPantanos` (marsh deer), `coati` (coati), `coipo` (coypu), `comadreja` (white-eared opossum), `corzuela` (brocket deer), `cuicaDeAgua` (water opossum), `delfinFranciscana` (La Plata dolphin), `elefanteMarino` (southern elephant seal), `falsoVampiroOrejon` (woolly false vampire bat), `focaDeWeddell` (Weddell seal), `gatoAndino` (Andean cat), `gatoMontes` (Geoffroy's cat), `guanaco` (guanaco), `huemul` (South Andean deer), `huronMenor` (lesser grison), `llama` (llama), `lobitoDeRio` (neotropical otter), `loboMarino` (South American sea lion), `mara` (Patagonian mara), `mirikina` (Azara's night monkey), `mulita` (southern long-nosed armadillo), `nutriaGigante` (giant otter), `ocelote` (ocelot), `orca` (orca), `osoDeAnteojos` (spectacled bear), `osoHormiguero` (giant anteater), `osoMelero` (southern tamandua), `pecari` (peccary), `peludo` (large hairy armadillo), `pichiciego` (pink fairy armadillo), `pudu` (pudu), `puma` (puma), `quirquincho` (Andean hairy armadillo), `tapir` (tapir), `taruca` (North Andean deer), `tatuCarreta` (giant armadillo), `toninaOvera` (Commerson's dolphin), `tucoTuco` (tuco-tuco), `venadoDeLasPampas` (Pampas deer), `vicuna` (vicuña), `vizcacha` (viscacha), `yaguarete` (jaguar), `yaguarundi` (jaguarundi), `zorrino` (skunk), `zorroGris` (South American gray fox), `zorroVinagre` (bush dog)

**`birds` (34):** `aguilaHarpia` (harpy eagle), `bailarinAzul` (blue manakin), `carancho` (crested caracara), `cardenal` (red-crested cardinal), `cardenalAmarillo` (yellow cardinal), `carpinteroGigante` (Magellanic woodpecker), `chaja` (southern screamer), `chimango` (chimango caracara), `choique` (Darwin's rhea), `condor` (Andean condor), `espatulaRosada` (roseate spoonbill), `federal` (scarlet-headed blackbird), `flamenco` (flamingo), `gaviotaCocinera` (kelp gull), `guacamayoRojo` (red-and-green macaw), `guacamayoVerde` (military macaw), `hornero` (rufous hornero), `lechuza` (barn owl), `loroBarranquero` (burrowing parrot), `loroVinoso` (vinaceous-breasted parrot), `macaTobiano` (hooded grebe), `martinPescadorGrande` (ringed kingfisher), `nacurutu` (great horned owl), `nandu` (greater rhea), `ostreroAustral` (Magellanic oystercatcher), `pajaroCampana` (bare-throated bellbird), `pechoColorado` (white-browed meadowlark), `picaflor` (hummingbird), `pinguino` (Magellanic penguin), `pinguinoPenachoAmarillo` (southern rockhopper penguin), `surucuaComun` (surucua trogon), `tero` (southern lapwing), `tucan` (toco toucan), `yetapaDeCollar` (strange-tailed tyrant)

**`others` (17):** `boaCuriyu` (yellow anaconda), `dorado` (golden dorado), `escalandrun` (sand tiger shark), `escuerzo` (horned frog), `falsaCoral` (false coral snake), `gecoMarcado` (marked gecko), `iguanaDeCobre` (copper iguana), `lagartoOvero` (Argentine tegu), `pacu` (pacu), `ranaDeFitzRoy` (Fitz Roy frog), `ranaMonoChaquena` (waxy monkey frog), `surubi` (sorubim catfish), `tortuga` (tortoise), `tortugaLaud` (leatherback sea turtle), `tortugaVerde` (green sea turtle), `yacare` (caiman), `yararaGrande` (urutu pit viper)

</details>

## Choose the color

Without `color`, the seed picks one of 8 paper colors. To choose it yourself:

```js
avatar("user-123", { variant: face, color: "red" });
avatar("user-123", { variant: face, color: "original" }); // natural colors
```

Colors: `red`, `green`, `purple`, `orange`, `cyan`, `gray`, `yellow`, `blue` and `original`. The animal stays the same, and the seed never picks `original`.

## React component

| Prop | | |
|---|---|---|
| `seed` | required | Text or number that identifies the user |
| `variant` | required | The animals to choose from, imported as above |
| `color` | optional | One of the colors above |
| `size` | `40` | Width and height in pixels |
| `alt` | `""` | Description. Pass one, such as `alt="Ana"`, when no name appears beside the avatar |
| others | | Any `<img>` prop, such as `className`, `style` or `loading` |

It renders an `<img>`, works in server components and needs React 18 or later. If your site sets a Content Security Policy, `img-src` must allow `data:`.

## Without React

`avatar` returns the SVG without a fixed size, so set the size on its container:

```js
element.innerHTML = avatar("user-123", { variant: face });
```

Or use it as an image:

```js
img.src = `data:image/svg+xml,${encodeURIComponent(avatar("user-123", { variant: face }))}`;
```

## Metrics

What the library adds to your app, minified and gzipped, including the 0.6 kB of code:

| Animals | face | small | full |
|---|---|---|---|
| 1 animal | 2.3 kB | 3.1 kB | 6.8 kB |
| 5 animals | 8.6 kB | 13 kB | 33 kB |
| 10 animals | 13 kB | 19 kB | 49 kB |
| 20 animals | 23 kB | 33 kB | 95 kB |
| 17 others | 25 kB | 29 kB | 85 kB |
| 34 birds | 22 kB | 42 kB | 129 kB |
| 56 mammals | 59 kB | 83 kB | 247 kB |
| 107 animals | 104 kB | 149 kB | 459 kB |

The rows for 1 to 20 animals use a mix; yours will vary a little with the animals you pick. The tests check these sizes on every change.

| | face | small | full |
|---|---|---|---|
| Time to make one avatar, from all 107 | about 19 µs | about 21 µs | about 36 µs |
| Average SVG, before compression | 2.1 kB | 3.0 kB | 17 kB |

Times are from Node.js 26 on an Apple M2 Pro. In long lists, prefer `face` or `small`: their SVGs are much lighter.

## The name

Coquena is the guardian of the animals in Andean folklore, protector of the vicuñas and guanacos. In the Puna of Salta and Jujuy this is a living belief, and the name is used here with respect for the people who hold it.

## Develop

`npm test` builds `dist/` from `assets/` and runs the tests. `npm run site` builds the [gallery page](https://photonite.github.io/coquena-avatars/) into `site/dist/`.

## License

- **Code:** [MIT](LICENSE).
- **Artwork** (the avatars in `assets/`, also when bundled into `dist/`): [CC BY 4.0](LICENSE-ARTWORK), © 2026 Alaa Saleh. If you show the avatars, give credit somewhere reasonable, such as an about or credits page:

> Avatars: [coquena-avatars](https://www.npmjs.com/package/coquena-avatars) by Alaa Saleh, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
