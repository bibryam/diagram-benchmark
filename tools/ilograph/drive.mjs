// Drive Ilograph Desktop 2.4.8 with Playwright's Electron support.
// node drive.mjs <diagram.ilograph> <out-dir>
// Opens the file in the app, then calls the app's own File menu "Export to Image..." (PNG) and
// "Export..." (HTML) items, with the save dialog answered by a path in <out-dir>.
import { _electron as electron } from 'playwright-core';
import path from 'node:path';
const here = path.dirname(new URL(import.meta.url).pathname);
const exe = path.join(here, 'bin/Ilograph Desktop.app/Contents/MacOS/Ilograph Desktop');
const [file, out] = [path.resolve(process.argv[2]), path.resolve(process.argv[3])];
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
// --no-sandbox: Chromium's own process sandbox cannot start inside the agent's macOS sandbox.
const app = await electron.launch({ executablePath: exe, args: ['--no-sandbox', file], timeout: 60000 });
const pid = app.process().pid;
const shot = async (tag) => {
  let i = 0;
  for (const w of app.windows()) { console.log(tag, i, await w.title(), w.url().split('/').pop());
    await w.screenshot({ path: path.join(here, `work/${tag}-${i++}.png`) }).catch(e => console.log('shot fail', e.message)); }
};
try {
  await sleep(6000);
  await shot('start');
  for (const w of app.windows()) {
    if ((await w.title()).includes('License')) {
      const go = w.getByText('Go to app');
      if (await go.isVisible().catch(() => false)) { await go.click(); console.log('clicked Go to app'); }
    }
  }
  await sleep(8000);
  await shot('app');
  const opened = await app.evaluate(async ({ dialog, Menu, BrowserWindow }, file) => {
    dialog.showOpenDialog = async () => ({ canceled: false, filePaths: [file] });
    dialog.showOpenDialogSync = () => [file];
    const find = (items) => { for (const it of items) { if (it.label === 'Open') return it;
      if (it.submenu) { const f = find(it.submenu.items); if (f) return f; } } return null; };
    const win = BrowserWindow.getAllWindows().find(w => w.getTitle() !== 'Ilograph License');
    find(Menu.getApplicationMenu().items).click(undefined, win, undefined);
    return 'opened via File > Open';
  }, file);
  console.log(opened);
  await sleep(8000);
  await shot('opened');
  const exportVia = async (label, target) => {
    const r = await app.evaluate(async ({ dialog, Menu, BrowserWindow }, { label, target }) => {
      dialog.showSaveDialog = async () => ({ canceled: false, filePath: target });
      const find = (items) => { for (const it of items) { if (it.label === label) return it;
        if (it.submenu) { const f = find(it.submenu.items); if (f) return f; } } return null; };
      const item = find(Menu.getApplicationMenu().items);
      if (!item) return 'menu item not found: ' + label;
      const win = BrowserWindow.getAllWindows().find(w => w.getTitle() !== 'Ilograph License') || BrowserWindow.getFocusedWindow();
      win.focus();
      item.click(undefined, win, undefined);
      return 'clicked ' + label + ' on window "' + win.getTitle() + '"';
    }, { label, target });
    console.log(r);
  };
  await exportVia('Export to Image...', path.join(out, 'export.png'));
  await sleep(10000);
  await shot('after-png');
} finally {
  try { process.kill(pid, 'SIGKILL'); } catch {}
  process.exit(0);
}
