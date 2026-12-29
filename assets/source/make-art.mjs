// Draws the README images from the skills folder. Run: npm ci && npm run make
// Every skill is one part, nested on a sheet of metal the way a shop lays out a laser cut.
// Filled part: used on a project. Outline only: the skill ends with a line that starts
// "Status: drafted from general practice".
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import opentype from "opentype.js";
import wawoff2 from "wawoff2";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../..");
const out = path.join(root, "assets");

// Category order, map text and color. The colors follow steel as it is heated, straw to blue.
const CATS = [
  { id: "discovery", name: "Discovery", gives: "Agreed scope", color: "#CF9412", ink: "#1B2230" },
  { id: "data", name: "Data", gives: "Records you can trust", color: "#CB6A28", ink: "#1B2230" },
  { id: "build", name: "Build", gives: "A working tool", color: "#C2453F", ink: "#FFFFFF" },
  { id: "validate", name: "Validate", gives: "Proved numbers", color: "#AD3F86", ink: "#FFFFFF" },
  { id: "documents", name: "Documents", gives: "Notes and sign-off", color: "#7D55CC", ink: "#FFFFFF" },
  { id: "deliver", name: "Deliver", gives: "A tool in daily use", color: "#3568D4", ink: "#FFFFFF" },
  { id: "improve", name: "Improve", gives: "Better skills", color: "#138496", ink: "#FFFFFF" },
];
const THEMES = {
  light: { sheet: "#DDE2E7", edge: "#C3CAD2", ink: "#1B2230", soft: "#4A5566", page: "#1F2328" },
  dark: { sheet: "#1D2430", edge: "#333D4D", ink: "#F0F3F7", soft: "#AEB8C6", page: "#E6EDF3" },
};

const font = async (pkg, file) => {
  const data = await wawoff2.decompress(fs.readFileSync(path.join(here, "node_modules/@fontsource", pkg, "files", file)));
  return opentype.parse(Uint8Array.from(data).buffer);
};
const display = await font("big-shoulders-stencil-display", "big-shoulders-stencil-display-latin-900-normal.woff2");
const text = await font("barlow", "barlow-latin-600-normal.woff2");

const n1 = (v) => Math.round(v * 10) / 10;
const type = (f, s, x, y, size, fill, anchor = "start") => {
  const w = f.getAdvanceWidth(s, size);
  const at = anchor === "middle" ? x - w / 2 : anchor === "end" ? x - w : x;
  return `<path fill="${fill}" d="${f.getPath(s, at, y, size).toPathData(1)}"/>`;
};

let seed = 0;
const rnd = () => {
  seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
const pick = (list) => list[Math.floor(rnd() * list.length)];

// ---- skills ----
const skills = CATS.flatMap((cat) =>
  fs.readdirSync(path.join(root, "skills", cat.id)).sort()
    .filter((name) => fs.existsSync(path.join(root, "skills", cat.id, name, "SKILL.md"))).map((name) => {
    const body = fs.readFileSync(path.join(root, "skills", cat.id, name, "SKILL.md"), "utf8");
    return { name, cat, used: !/^Status: drafted from general practice/m.test(body) };
  }));

// ---- nesting on a grid ----
const C = 40, W = 1280, H = 520, KERF = 4;
const TITLE = { x: 1, y: 1, w: 12, h: 8 };
const key = (x, y) => `${x},${y}`;
const xy = (k) => k.split(",").map(Number);
const near = (k) => { const [x, y] = xy(k); return [key(x + 1, y), key(x - 1, y), key(x, y + 1), key(x, y - 1)]; };

const cells = [];
for (let x = 1; x < W / C - 1; x++) {
  const column = [];
  for (let y = 1; y < H / C - 1; y++) {
    const inTitle = x >= TITLE.x && x < TITLE.x + TITLE.w && y >= TITLE.y && y < TITLE.y + TITLE.h;
    if (!inTitle) column.push(key(x, y));
  }
  cells.push(...(x % 2 ? column : column.reverse()));
}

const outline = (piece) => {
  const set = new Set(piece), next = new Map();
  for (const k of piece) {
    const [x, y] = xy(k);
    const edges = [[x, y - 1, x, y, x + 1, y], [x + 1, y, x + 1, y, x + 1, y + 1], [x, y + 1, x + 1, y + 1, x, y + 1], [x - 1, y, x, y + 1, x, y]];
    for (const [nx, ny, ax, ay, bx, by] of edges) {
      if (set.has(key(nx, ny))) continue;
      if (next.has(key(ax, ay))) return null; // touches itself at a corner
      next.set(key(ax, ay), key(bx, by));
    }
  }
  const start = next.keys().next().value, loop = [];
  let at = start;
  do { loop.push(xy(at)); at = next.get(at); } while (at !== start);
  if (loop.length !== next.size) return null; // has a hole
  return loop.filter((p, i) => {
    const a = loop.at(i - 1), b = loop[(i + 1) % loop.length];
    return (p[0] - a[0]) * (b[1] - p[1]) !== (p[1] - a[1]) * (b[0] - p[0]);
  });
};

const split = (band, count) => {
  let best = null;
  for (let round = 0; round < 1500; round++) {
    const free = new Set(band), pieces = [];
    for (let i = 0; i < count; i++) { const k = pick([...free]); free.delete(k); pieces.push([k]); }
    while (free.size) {
      const order = pieces.map((p, i) => i).sort((a, b) => pieces[a].length - pieces[b].length);
      let grown = false;
      for (const i of order) {
        const options = [...new Set(pieces[i].flatMap(near))].filter((k) => free.has(k));
        if (!options.length) continue;
        const score = (k) => near(k).filter((m) => pieces[i].includes(m)).length + rnd() * 1.6;
        const k = options.map((o) => [score(o), o]).sort((a, b) => b[0] - a[0])[0][1];
        free.delete(k); pieces[i].push(k); grown = true; break;
      }
      if (!grown) break;
    }
    if (free.size) continue;
    const loops = pieces.map(outline);
    if (loops.some((l) => !l)) continue;
    const sizes = pieces.map((p) => p.length);
    // Even sizes, and shapes that look like brackets: some corners, not many.
    const cost = (Math.max(...sizes) - Math.min(...sizes)) * 2 + loops.reduce((s, l) => s + Math.abs(l.length - 7), 0) / count
      + loops.filter((l) => l.length === 4).length * 0.8;
    if (!best || cost < best.cost) best = { cost, pieces, loops };
  }
  if (!best) throw new Error("Could not nest the parts. Change the seed.");
  return best;
};

const drawPart = (piece, loop) => {
  const pts = loop.map((p, i) => {
    const a = loop.at(i - 1), b = loop[(i + 1) % loop.length];
    const d1 = [Math.sign(p[0] - a[0]), Math.sign(p[1] - a[1])], d2 = [Math.sign(b[0] - p[0]), Math.sign(b[1] - p[1])];
    const convex = d1[0] * d2[1] - d1[1] * d2[0] > 0;
    return { x: p[0] * C + (-d1[1] - d2[1]) * KERF, y: p[1] * C + (d1[0] + d2[0]) * KERF, d1, d2, convex, cell: p };
  });
  const len = pts.map((p, i) => { const q = pts[(i + 1) % pts.length]; return Math.abs(q.x - p.x) + Math.abs(q.y - p.y); });
  const busy = new Set();
  let d = "", big = 0;
  pts.forEach((p, i) => {
    const room = Math.min(len.at(i - 1), len[i]) / 2;
    let cut = 5, straight = false;
    const roll = rnd();
    if (p.convex && big < 3 && roll < 0.5) {
      cut = Math.min(room, roll < 0.27 ? 24 : 32); straight = roll < 0.27; big++;
      busy.add(key(p.cell[0] - (p.d1[0] - p.d2[0] > 0 ? 1 : 0), p.cell[1] - (p.d1[1] - p.d2[1] > 0 ? 1 : 0)));
    }
    const s = [n1(p.x - p.d1[0] * cut), n1(p.y - p.d1[1] * cut)], e = [n1(p.x + p.d2[0] * cut), n1(p.y + p.d2[1] * cut)];
    d += `${i ? "L" : "M"}${s}${straight ? `L${e}` : `A${cut} ${cut} 0 0 ${p.convex ? 1 : 0} ${e}`}`;
  });
  d += "Z";
  // Bolt holes and slots
  const spots = piece.filter((k) => !busy.has(k));
  const circle = (x, y, r) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0Z`;
  const taken = new Set();
  if (rnd() < 0.5) {
    const a = spots.find((k) => spots.includes(near(k)[0]) || spots.includes(near(k)[2]));
    if (a) {
      const across = spots.includes(near(a)[0]), [x, y] = xy(a), cx = (x + 0.5) * C, cy = (y + 0.5) * C;
      d += across ? `M${cx} ${cy - 6}h${C}a6 6 0 0 1 0 12h${-C}a6 6 0 0 1 0 -12Z` : `M${cx - 6} ${cy}v${C}a6 6 0 0 0 12 0v${-C}a6 6 0 0 0 -12 0Z`;
      taken.add(a).add(near(a)[across ? 0 : 2]);
    }
  }
  const wide = rnd() < 0.35;
  spots.filter((k) => !taken.has(k)).sort(() => rnd() - 0.5).slice(0, wide ? 1 : 3).forEach((k) => {
    const [x, y] = xy(k);
    d += circle((x + 0.5) * C, (y + 0.5) * C, wide ? 11 : 5);
  });
  const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
  return { d, box: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)] };
};

seed = 11;
let from = 0, done = 0;
for (const cat of CATS) {
  const mine = skills.filter((s) => s.cat === cat);
  done += mine.length;
  const to = Math.round((cells.length * done) / skills.length);
  const { pieces, loops } = split(cells.slice(from, to), mine.length);
  pieces.forEach((p, i) => Object.assign(mine[i], drawPart(p, loops[i])));
  from = to;
}

const part = (s, stroke = 2.5) => s.used
  ? `<path fill="${s.cat.color}" fill-rule="evenodd" d="${s.d}"/>`
  : `<path fill="none" stroke="${s.cat.color}" stroke-width="${stroke}" d="${s.d}"/>`;
const svg = (w, h, title, body) =>
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" role="img"><title>${title}</title>${body}</svg>\n`;
const save = (file, body) => { fs.mkdirSync(path.dirname(path.join(out, file)), { recursive: true }); fs.writeFileSync(path.join(out, file), body); };

// ---- banner ----
const fit = (s, width) => (100 * width) / (() => { const b = display.getPath(s, 0, 0, 100).getBoundingBox(); return b.x2 - b.x1; })();
for (const [theme, t] of Object.entries(THEMES)) {
  const size = fit("FDE", TITLE.w * C - 28);
  const b = display.getPath("FDE", 0, 0, size).getBoundingBox();
  save(`banner-${theme}.svg`, svg(W, H, "FDE skills",
    `<rect x="1" y="1" width="${W - 2}" height="${H - 2}" rx="14" fill="${t.sheet}" stroke="${t.edge}" stroke-width="2"/>` +
    skills.map((s) => part(s)).join("") +
    type(display, "FDE", 44 - b.x1, 44 - b.y1, size, t.ink)));
}

// ---- map: seven plates joined by tab and slot, with the return path ----
const wrap = (str) => { const w = str.split(" "); const m = Math.ceil(w.length / 2); return w.length < 3 ? [str] : [w.slice(0, m).join(" "), w.slice(m).join(" ")]; };
const LOOP = ["Corrections are logged on every project.", "The retro proposes edits, and you approve them."];
const line = (d, color) => `<path fill="none" stroke="${color}" stroke-width="4" stroke-linejoin="round" d="${d}"/>`;
const LAST = CATS.length - 1;
const counts = Object.fromEntries(CATS.map((c) => [c.id, skills.filter((s) => s.cat === c).length]));
for (const [theme, t] of Object.entries(THEMES)) {
  // Wide
  const pw = 176, ph = 150, gap = 5, tab = 13;
  let wide = "";
  CATS.forEach((c, i) => {
    const x = 6 + i * (pw + gap), y = 6, r = x + pw, b = y + ph, first = i === 0, last = i === LAST;
    wide += `<path fill="${c.color}" d="M${x + 8} ${y}H${r - 8}l8 8${last ? "" : `V${y + 55}h${tab}v40h${-tab}`}V${b - 8}l-8 8H${x + 8}l-8 -8${first ? "" : `V${y + 95 + gap}h${tab + 0}v${-(40 + 2 * gap)}h${-tab}`}V${y + 8}Z"/>`;
    const tx = x + 16;
    wide += type(text, c.name, tx, y + 42, 28, c.ink);
    wide += type(text, `${counts[c.id]} skill${counts[c.id] === 1 ? "" : "s"}`, tx, b - 18, 19, c.ink);
    wrap(c.gives).forEach((l, j) => { wide += type(text, l, x + 4, b + 34 + j * 25, 20, t.page); });
  });
  const x0 = 6 + pw / 2, x6 = 6 + LAST * (pw + gap) + pw / 2, base = 290, up = 226;
  wide += line(`M${x6} ${up}V${base - 14}a14 14 0 0 1 -14 14H${x0 + 14}a14 14 0 0 1 -14 -14V${up + 4}`, CATS[LAST].color);
  wide += line(`M${x0 - 11} ${up + 14}L${x0} ${up + 2}L${x0 + 11} ${up + 14}`, CATS[LAST].color);
  wide += type(text, LOOP.join(" "), W / 2, base - 22, 22, t.page, "middle");
  save(`map-${theme}.svg`, svg(W, 298, "Seven stages from discovery to improvement, with a loop back to the start", wide));

  // Narrow, for phones
  const nw = 440, rowH = 74;
  let tall = "";
  CATS.forEach((c, i) => {
    const x = 6, y = 6 + i * (rowH + 5), r = nw, b = y + rowH, last = i === LAST, cx = 70;
    tall += `<path fill="${c.color}" d="M${x + 8} ${y}${i ? `H${cx - 25}v12h50v-12` : ""}H${r - 8}l8 8V${b - 8}l-8 8${last ? "" : `H${cx + 20}v12h-40v-12`}H${x + 8}l-8 -8V${y + 8}Z"/>`;
    tall += type(text, c.name, 118, y + 33, 26, c.ink) + type(text, c.gives, 118, y + 59, 20, c.ink) + type(text, `${counts[c.id]}`, r - 18, y + 46, 26, c.ink, "end");
  });
  const top = 6 + rowH / 2, bottom = 6 + LAST * (rowH + 5) + rowH / 2, lx = 482;
  tall += line(`M${nw + 4} ${bottom}H${lx - 14}a14 14 0 0 0 14 -14V${top + 14}a14 14 0 0 0 -14 -14H${nw + 6}`, CATS[LAST].color);
  tall += line(`M${nw + 16} ${top - 11}L${nw + 5} ${top}L${nw + 16} ${top + 11}`, CATS[LAST].color);
  LOOP.forEach((l, j) => { tall += type(text, l, 6, 6 + CATS.length * (rowH + 5) + 28 + j * 28, 21, t.page); });
  save(`map-${theme}-phone.svg`, svg(490, 630, "Seven stages from discovery to improvement, with a loop back to the start", tall));
}

// ---- one image per skill ----
fs.rmSync(path.join(out, "parts"), { recursive: true, force: true });
for (const s of skills) {
  const [x1, y1, x2, y2] = s.box, k = 40 / Math.max(x2 - x1, y2 - y1, 150);
  const dx = 24 - (k * (x1 + x2)) / 2, dy = 24 - (k * (y1 + y2)) / 2;
  save(`parts/${s.name}.svg`, svg(48, 48, s.used ? "Used on a project" : "Not used on a project yet",
    `<g transform="translate(${n1(dx)} ${n1(dy)}) scale(${Math.round(k * 1000) / 1000})">${part(s, 7)}</g>`));
}
console.log(`${skills.length} parts drawn, ${skills.filter((s) => !s.used).length} as outlines.`);
