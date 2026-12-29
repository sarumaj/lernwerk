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

/**
 * Writes courses.json next to index.html: the ids of the courses the bundle was built with. The app
 * server stores progress for these (COURSES may narrow them down).
 */
function courseIds() {
  return {
    name: 'lernwerk-course-ids',
    writeBundle(options) {
      const { courses } = JSON.parse(readFileSync(path.resolve(import.meta.dirname, 'src/data.json'), 'utf8'))
      writeFileSync(path.join(options.dir, 'courses.json'), JSON.stringify({ courses: courses.map((c) => c.id) }) + '\n')
    },
  }
}

/**
 * Puts the SVG favicon into index.html as a data: URL, so the single file shows its icon when opened
 * on its own (file://); the other icons (favicon.ico, the PNGs of the manifest) come from public/.
 */
function inlineFavicon() {
  return {
    name: 'lernwerk-inline-favicon',
    transformIndexHtml(html) {
      const svg = readFileSync(path.resolve(import.meta.dirname, 'icons/favicon.svg'), 'utf8').replace(/<!--[\s\S]*?-->/g, '').replace(/\s+/g, ' ').trim()
      return html.replace('href="./favicon.svg"', `href="data:image/svg+xml,${encodeURIComponent(svg)}"`)
    },
  }
}

// One HTML file as the result: runs by double-click (file://) and on any static host.
export default defineConfig({ plugins: [react(), viteSingleFile(), cspHashes(), courseIds(), inlineFavicon()], build: { outDir: '../dist/app', emptyOutDir: true } })
