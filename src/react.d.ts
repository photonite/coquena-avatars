import type { ComponentPropsWithoutRef, ReactElement } from "react";
import type { Color, Variant } from "./index.js";

export interface AvatarProps extends Omit<ComponentPropsWithoutRef<"img">, "src" | "srcSet" | "color" | "width" | "height" | "children"> {
  /** Usually a user id: the same seed always shows the same avatar. */
  seed: string | number;
  /** Animals to choose from, imported: a style (`coquena-avatars/face`), a group or your own `{ llama, puma }`. */
  variant: Variant;
  /** Default: chosen by the seed. */
  color?: Color;
  /** Width and height in pixels. Default: 40. */
  size?: number;
}

/** An `<img>` with the seed's avatar. Decorative (`alt=""`) unless you pass `alt`. */
export function Avatar(props: AvatarProps): ReactElement;
