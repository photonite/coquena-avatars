// Changing hash(), pick() or an animal's name changes existing users' avatars: major version only.
function hash(text) {
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 0x01000193);
  h = Math.imul(h ^ (h >>> 16), 0x85ebca6b);
  h = Math.imul(h ^ (h >>> 13), 0xc2b2ae35);
  return (h ^ (h >>> 16)) >>> 0;
}

// The animal with the highest score wins, so a new animal only takes the seeds where it beats the rest.
function pick(seed, animals) {
  let best;
  let top = -1;
  for (const animal of animals) {
    const score = hash(`${seed}/${animal.name}`);
    if (score > top || (score === top && animal.name < best.name)) {
      best = animal;
      top = score;
    }
  }
  return best;
}

export function avatar(seed, { style, color }) {
  const { svg, colors } = pick(seed, Object.values(style));
  const names = Object.keys(colors);
  if (color === undefined) {
    const papers = names.filter((name) => name !== "original"); // natural colors are only used on request
    color = papers[hash(String(seed)) % papers.length];
  }
  if (!names.includes(color)) throw new TypeError(`Unknown color "${color}". Use one of: ${names.join(", ")}.`);
  // The template has $c; for the color name and $0; $1; ... for its values (see scripts/build.js).
  return svg.replace(/\$(\w+);/g, (_, slot) => (slot === "c" ? color : `#${colors[color].slice(slot * 6, slot * 6 + 6)}`));
}
