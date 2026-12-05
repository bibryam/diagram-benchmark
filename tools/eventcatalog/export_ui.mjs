// Joins the Studio canvas in headless Chromium and uses EventCatalog's own
// canvas menu "Export image…" so the saved file is the product's export.
// Usage: node export.mjs <step>   step = menu | dialog | save
import { chromium } from 'playwright';
const step = process.argv[2] || 'menu';
const url = 'http://localhost:3001/studio/4ab00390-1b04-4f51-bbc0-8de11dcf9e09';
const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1600, height: 1000 }, acceptDownloads: true });
const page = await context.newPage();
page.on('console', (m) => { if (m.type() === 'error') console.log('console error:', m.text().slice(0, 200)); });
await page.goto(url, { waitUntil: 'networkidle', timeout: 120000 });
await page.getByPlaceholder('What should others call you?').fill('Kiro export');
await page.getByRole('button', { name: 'Join canvas' }).click();
await page.waitForTimeout(6000);
await page.screenshot({ path: '../shot-canvas.png' });
const list = async () => console.log(JSON.stringify(await page.$$eval('button, [role=button], [role=menuitem]', (els) =>
  els.map((e) => [e.getAttribute('aria-label'), (e.textContent || '').trim().slice(0, 40), e.getAttribute('title')]))));
if (step === 'menu') { await list(); await browser.close(); process.exit(0); }
// Open the canvas menu (three dots next to the title) and choose an item; each item downloads a file
async function menuDownload(label, out) {
  await page.getByRole('button', { name: 'Canvas menu', exact: true }).click();
  await page.waitForTimeout(800);
  const [download] = await Promise.all([
    page.waitForEvent('download', { timeout: 60000 }),
    page.getByText(label, { exact: false }).first().click(),
  ]);
  const name = download.suggestedFilename();
  await download.saveAs(`../${out}`);
  console.log('saved', label, '->', out, '(suggested name:', name + ')');
  await page.waitForTimeout(1000);
}
await menuDownload('Export image…', 'export.png');
await menuDownload('Save to file…', 'canvas.eventcatalog');
await browser.close();
