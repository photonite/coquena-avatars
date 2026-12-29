// Changing the hash, or adding or removing animals, changes existing users' avatars: major version only.
function hash(text) {
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 0x01000193);
  return (h ^ (h >>> 15)) >>> 0;
}

export function avatar(seed, { style, color }) {
  const h = hash(String(seed));
  const animals = Object.values(style);
  const { svg, colors } = animals[h % animals.length];
  const names = Object.keys(colors);
  color ??= names[Math.floor(h / animals.length) % names.length];
  if (!names.includes(color)) throw new TypeError(`Unknown color "${color}". Use one of: ${names.join(", ")}.`);
  // The template has $c; for the color name and $0; $1; ... for its values (see scripts/build.js).
  return svg.replace(/\$(\w+);/g, (_, slot) => (slot === "c" ? color : `#${colors[color].slice(slot * 6, slot * 6 + 6)}`));
}
