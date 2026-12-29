import { createElement } from "react";
import { avatar } from "./index.js";

export function Avatar({ seed, animals, color, size = 40, alt = "", ...props }) {
  const src = `data:image/svg+xml,${encodeURIComponent(avatar(seed, { style: animals, color }))}`;
  return createElement("img", { ...props, alt, width: size, height: size, src, srcSet: undefined });
}
