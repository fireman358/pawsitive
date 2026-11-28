// Test d'interaction : menu mobile (ouverture, fermeture, Échap).
import { chromium } from "playwright-core";
import fs from "node:fs";

const base = process.argv[2] || "http://127.0.0.1:8788";
const out = process.argv[3] || "..\\_shots\\menu.png";

const candidates = [
  `${process.env.LOCALAPPDATA}\\ms-playwright\\chromium-1194\\chrome-win\\chrome.exe`,
  `${process.env.LOCALAPPDATA}\\ms-playwright\\chromium_headless_shell-1194\\chrome-win\\headless_shell.exe`,
];
const executablePath = candidates.find((p) => fs.existsSync(p));
const browser = await chromium.launch({ executablePath, headless: true });
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
await page.goto(base + "/", { waitUntil: "networkidle" });

const burger = page.locator(".burger");
const nav = page.locator("#primary-nav");
const before = await nav.isVisible();
await burger.click();
await page.waitForTimeout(450);
const after = await nav.isVisible();
const expanded = await burger.getAttribute("aria-expanded");
const firstLink = await nav.locator("a").first().boundingBox();
await page.screenshot({ path: out });
await page.keyboard.press("Escape");
await page.waitForTimeout(450);
const closed = await nav.isVisible();
const expanded2 = await burger.getAttribute("aria-expanded");

console.log(JSON.stringify({ before, after, expanded, firstLinkY: firstLink && Math.round(firstLink.y), closed, expanded2 }, null, 2));
await browser.close();
