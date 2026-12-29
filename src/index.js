// Changing the hash, or adding or removing animals, changes existing users' avatars: major version only.
function hash(text) {
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 0x01000193);
  return (h ^ (h >>> 15)) >>> 0;
}

export function avatar(seed, { style }) {
  const h = hash(String(seed));
  const animals = Object.values(style);
  const colors = Object.values(animals[h % animals.length]);
  return colors[Math.floor(h / animals.length) % colors.length];
}
