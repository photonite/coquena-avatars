// Links for the visitor's choices: { name, color, style }, color "" meaning "from the name".
export const colors = ["red", "green", "purple", "orange", "cyan", "gray", "yellow", "blue", "original"];
export const styles = ["face", "small", "full"];

export function toHash({ name, color, style }) {
  const params = new URLSearchParams({ name });
  if (color) params.set("color", color);
  if (style !== "full") params.set("style", style);
  return `#${params}`;
}

export function fromHash(hash) {
  const params = new URLSearchParams(hash.slice(1));
  const color = params.get("color");
  const style = params.get("style");
  return {
    name: params.get("name") ?? "",
    color: colors.includes(color) ? color : "",
    style: styles.includes(style) ? style : "full",
  };
}
