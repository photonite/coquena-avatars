/** Eight paper colors, or `original`: the animal in its natural colors. */
export type Color = "red" | "green" | "purple" | "orange" | "cyan" | "gray" | "yellow" | "blue" | "original";

/** One animal's artwork, to pass to `avatar`. Its contents may change in any release. */
export interface Animal {
  readonly name: string;
  readonly svg: string;
  readonly colors: Readonly<Record<Color, string>>;
}

/** Animals by name. Import a full set (`coquena-avatars/face`) or build your own from single animals. */
export type Style = Record<string, Animal>;

/**
 * Returns an SVG string: always the same animal and color for the same seed and set of animals.
 * Adding an animal to the set changes only the seeds that get the new animal.
 * Pass `color` to choose the color yourself; the animal stays the same. The seed never picks `original`.
 */
export function avatar(seed: string | number, options: { style: Style; color?: Color }): string;
