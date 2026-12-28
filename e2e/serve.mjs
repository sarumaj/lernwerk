// Serves the built app (dist/app) for the browser tests. Tiny on purpose: static files only, so the
// tests see the bundle as any static web server would serve it; config.json is absent (guest mode).
import http from 'node:http'
import { readFile } from 'node:fs/promises'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../dist/app')
const types = { '.html': 'text/html; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.pdf': 'application/pdf', '.json': 'application/json' }
const port = Number(process.env.PORT || 4173)

http.createServer(async (req, res) => {
  let name
  try { name = decodeURIComponent(new URL(req.url, 'http://x').pathname) } catch { res.writeHead(400).end(); return }
  const file = path.join(root, name.endsWith('/') ? `${name}index.html` : name)
  if (!file.startsWith(root + path.sep)) { res.writeHead(403).end(); return }
  try {
    const body = await readFile(file)
    res.writeHead(200, { 'Content-Type': types[path.extname(file)] || 'application/octet-stream' }).end(body)
  } catch { res.writeHead(404).end() }
}).listen(port, '127.0.0.1', () => console.log(`serving ${root} on http://127.0.0.1:${port}`))
