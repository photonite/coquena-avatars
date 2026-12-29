import type { ComponentPropsWithoutRef, ReactElement } from "react";
import type { Color, Style } from "./index.js";

export interface AvatarProps extends Omit<ComponentPropsWithoutRef<"img">, "src" | "srcSet" | "color" | "width" | "height" | "children"> {
  /** Usually a user id: the same seed always shows the same avatar. */
  seed: string | number;
  /** Animals to choose from: a full set (`coquena-avatars/face`) or your own. */
  animals: Style;
  /** Default: chosen by the seed. */
  color?: Color;
  /** Width and height in pixels. Default: 40. */
  size?: number;
}

/** An `<img>` with the seed's avatar. Decorative (`alt=""`) unless you pass `alt`. */
export function Avatar(props: AvatarProps): ReactElement;
