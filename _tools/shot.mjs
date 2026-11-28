// Capture d'écran de contrôle (QA visuelle) — playwright-core + chromium local.
// Usage : node shot.mjs <url> <sortie.png> [largeur] [hauteur] [full|view]
import { chromium } from "playwright-core";
import fs from "node:fs";

const [, , url, out, w = "1440", h = "900", mode = "full"] = process.argv;

const candidates = [
  `${process.env.LOCALAPPDATA}\\ms-playwright\\chromium-1194\\chrome-win\\chrome.exe`,
  `${process.env.LOCALAPPDATA}\\ms-playwright\\chromium_headless_shell-1194\\chrome-win\\headless_shell.exe`,
];
const executablePath = candidates.find((p) => fs.existsSync(p));
if (!executablePath) throw new Error("chromium introuvable");

const browser = await chromium.launch({ executablePath, headless: true });
const page = await browser.newPage({
  viewport: { width: Number(w), height: Number(h) },
  deviceScaleFactor: 1,
  reducedMotion: "reduce",
});
const errors = [];
page.on("pageerror", (e) => errors.push("pageerror: " + e.message));
page.on("console", (m) => { if (m.type() === "error") errors.push("console: " + m.text()); });
page.on("requestfailed", (r) => errors.push("requestfailed: " + r.url()));

await page.goto(url, { waitUntil: "networkidle" });

// défilement complet pour déclencher lazy-loading + révélations
await page.evaluate(async () => {
  const step = Math.round(window.innerHeight * 0.8);
  for (let y = 0; y < document.body.scrollHeight; y += step) {
    window.scrollTo(0, y);
    await new Promise((r) => setTimeout(r, 90));
  }
  window.scrollTo(0, 0);
  await new Promise((r) => setTimeout(r, 200));
});
await page.waitForTimeout(600);

await page.screenshot({ path: out, fullPage: mode === "full" });

// rapport de contrôle
const audit = await page.evaluate(() => {
  const bad = [];
  document.querySelectorAll("img").forEach((im) => {
    if (!im.complete || im.naturalWidth === 0) bad.push("image cassée: " + (im.currentSrc || im.src));
  });
  const h1 = document.querySelectorAll("h1");
  const meta = document.querySelector('meta[name="description"]');
  return {
    title: document.title,
    h1: h1.length,
    h1text: h1[0] ? h1[0].textContent.trim().replace(/\s+/g, " ") : null,
    descLen: meta ? meta.content.length : 0,
    badImages: bad,
    docHeight: document.documentElement.scrollHeight,
    overflowX: document.documentElement.scrollWidth > window.innerWidth,
  };
});

await browser.close();
console.log(JSON.stringify({ url, out, audit, errors: errors.slice(0, 12) }, null, 2));
