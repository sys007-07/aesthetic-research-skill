#!/usr/bin/env node
// WCAG contrast check for assets/palettes.json — zero dependencies (Node 18+).
// Usage: node scripts/check-contrast.mjs
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const file = join(here, "..", "assets", "palettes.json");
const data = JSON.parse(readFileSync(file, "utf8"));

const hexToRgb = (h) => {
  h = h.replace("#", "");
  return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
};
const luminance = (hex) => {
  const c = hexToRgb(hex).map((v) => {
    v /= 255;
    return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
};
const contrast = (a, b) => {
  const la = luminance(a);
  const lb = luminance(b);
  return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05);
};
const fmt = (n) => n.toFixed(2).padStart(5) + ":1";
const pick = (p, role) => p.colors.find((c) => c.role === role)?.hex;

let failures = 0;
let warnings = 0;
console.log("Palette contrast report (WCAG 2.x)\n" + "=".repeat(72));

for (const p of data.palettes) {
  const bg = pick(p, "background");
  const text = pick(p, "text");
  const surface = pick(p, "surface") || bg;
  const primary = pick(p, "primary");
  const accent = pick(p, "accent");

  const rows = [
    ["text on background", text, bg, 4.5, "body text AA"],
    ["text on surface", text, surface, 4.5, "body text AA"],
    ["primary on background", primary, bg, 3.0, "UI / large text AA"],
    ["accent on background", accent, bg, 3.0, "UI / large text AA"],
    ["surface on background", surface, bg, 1.0, "separation only"],
  ];
  console.log(`\n${p.name}  (${p.english})`);
  for (const [label, fg, bgc, threshold, note] of rows) {
    if (!fg || !bgc) continue;
    const ratio = contrast(fg, bgc);
    const state = ratio >= threshold ? "PASS" : label.startsWith("text") ? "FAIL" : "WARN";
    if (state === "FAIL") failures++;
    if (state === "WARN") warnings++;
    console.log(`  ${state.padEnd(4)} ${label.padEnd(24)} ${fmt(ratio)}  ${note} (min ${threshold}:1)`);
  }
}

console.log("\n" + "=".repeat(72));
console.log(`Done: ${failures} failure(s), ${warnings} warning(s).`);
console.log("Note: accent buttons with light text need ≥ 4.5:1 (normal) or ≥ 3:1 (large/bold ≥ 18.66px).");
console.log("Decorative colors are intentionally excluded from pass/fail.");
process.exit(failures ? 1 : 0);
