import { createHash } from 'node:crypto'
import { readFileSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { viteSingleFile } from 'vite-plugin-singlefile'

/**
 * Writes csp.json next to index.html: the SHA-256 hashes of the inline scripts of the finished
 * single-file bundle. The app server sends them in its Content-Security-Policy (script-src), so
 * the inline bundle runs and no other script does.
 */
function cspHashes() {
  return {
    name: 'lernwerk-csp-hashes',
    // After writing: vite-plugin-singlefile inlines the scripts in its own generateBundle step.
    writeBundle(options) {
      const html = readFileSync(path.join(options.dir, 'index.html'), 'utf8')
      const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/g)].map((m) => m[1]).filter(Boolean)
      const script = scripts.map((s) => `'sha256-${createHash('sha256').update(s, 'utf8').digest('base64')}'`)
      writeFileSync(path.join(options.dir, 'csp.json'), JSON.stringify({ script }) + '\n')
    },
  }
}

// One HTML file as the result: runs by double-click (file://) and on any static host.
export default defineConfig({ plugins: [react(), viteSingleFile(), cspHashes()], build: { outDir: '../dist/app', emptyOutDir: true } })
