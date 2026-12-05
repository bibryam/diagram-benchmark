// Mounts the stock <Tldraw /> editor and runs the drawing in source.js once, then exposes the editor.
import React from 'react'
import { createRoot } from 'react-dom/client'
import { Tldraw, createShapeId, toRichText } from 'tldraw'
import 'tldraw/tldraw.css'
import draw from './source.js'

function App() {
  return (
    <div style={{ position: 'fixed', inset: 0 }}>
      <Tldraw onMount={(editor) => {
        try { draw(editor, { createShapeId, toRichText }); window.drawError = null }
        catch (e) { window.drawError = String(e && e.stack || e) }
        window.editor = editor
      }} />
    </div>
  )
}
createRoot(document.getElementById('root')).render(<App />)
