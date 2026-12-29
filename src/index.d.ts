export type Color = "red" | "green" | "purple" | "orange" | "cyan" | "gray" | "yellow" | "blue";

/** One animal: an SVG string per color. */
export type Animal = Record<Color, string>;

/** Animals by name. Import a full set (`coquena-avatars/face`) or build your own from single animals. */
export type Style = Record<string, Animal>;

/** Returns an SVG string: always the same animal and color for the same seed and set of animals. */
export function avatar(seed: string | number, options: { style: Style }): string;
