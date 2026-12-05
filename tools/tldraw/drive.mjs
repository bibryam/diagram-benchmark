// node drive.mjs <source.js> <run-dir>
// Bundles the stock tldraw editor with the source, opens it in headless Chromium on 127.0.0.1,
// and exports with tldraw's own editor.getSvgString() and editor.toImage().
import { chromium } from 'playwright-core'
import { build } from 'esbuild'
import { createServer } from 'node:http'
import fs from 'node:fs'
import path from 'node:path'
const here = path.dirname(new URL(import.meta.url).pathname)
const [src, out] = [path.resolve(process.argv[2]), path.resolve(process.argv[3])]
const app = path.join(here, 'app')
fs.copyFileSync(src, path.join(app, 'source.js'))
await build({ entryPoints: [path.join(app, 'main.jsx')], bundle: true, outdir: path.join(app, 'dist'),
  jsx: 'automatic', loader: { '.woff2': 'file', '.woff': 'file' }, define: { 'process.env.NODE_ENV': '"development"' }, logLevel: 'warning' })
fs.copyFileSync(path.join(app, 'index.html'), path.join(app, 'dist', 'index.html'))
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' }
const server = createServer((req, res) => {
  const f = path.join(app, 'dist', decodeURIComponent(req.url.split('?')[0]) === '/' ? 'index.html' : decodeURIComponent(req.url.split('?')[0]))
  if (!f.startsWith(path.join(app, 'dist')) || !fs.existsSync(f)) { res.writeHead(404); return res.end() }
  res.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res)
}).listen(0, '127.0.0.1')
await new Promise(r => server.once('listening', r))
const url = `http://127.0.0.1:${server.address().port}/`
const browser = await chromium.launch({ args: ['--no-sandbox'] })
try {
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } })
  page.on('console', m => { if (m.type() === 'error') console.log('console error:', m.text().slice(0, 200)) })
  await page.goto(url)
  await page.waitForFunction(() => window.editor, null, { timeout: 60000 })
  const err = await page.evaluate(() => window.drawError)
  if (err) { console.log('draw error:', err); process.exitCode = 2 }
  await page.waitForTimeout(3000)
  const res = await page.evaluate(async () => {
    const ed = window.editor
    const ids = [...ed.getCurrentPageShapeIds()]
    const svg = await ed.getSvgString(ids, { background: true, padding: 32 })
    const img = await ed.toImage(ids, { format: 'png', background: true, padding: 32, pixelRatio: 2 })
    const buf = new Uint8Array(await img.blob.arrayBuffer())
    let bin = ''; for (let i = 0; i < buf.length; i += 0x8000) bin += String.fromCharCode(...buf.subarray(i, i + 0x8000))
    return { n: ids.length, svg: svg.svg, png: btoa(bin), w: img.width, h: img.height,
      doc: JSON.stringify(ed.getSnapshot()) }
  })
  fs.writeFileSync(path.join(out, 'export.svg'), res.svg)
  fs.writeFileSync(path.join(out, 'export.png'), Buffer.from(res.png, 'base64'))
  fs.writeFileSync(path.join(out, 'snapshot.json'), res.doc)
  console.log('shapes', res.n, 'png', res.w, 'x', res.h)
} finally { await browser.close(); server.close() }
