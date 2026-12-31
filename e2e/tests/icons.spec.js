// The app's icons (the links in the page, the web manifest and the files they name) and its
// third-party notices. CI checks out Git LFS pointers instead of the PNGs, so the PNGs are checked
// by status and type, not by content.
import { test, expect } from '@playwright/test'
import { offlineFile } from './helpers.js'

test('the page links its icons and the manifest, and every icon is served', async ({ page, request }) => {
  await page.goto('/')
  const svg = await page.locator('link[rel="icon"][type="image/svg+xml"]').getAttribute('href')
  expect(decodeURIComponent(svg)).toMatch(/^data:image\/svg\+xml,<svg [^>]*viewBox="0 0 16 16"/)
  const files = { './favicon.ico': 'image/x-icon', './apple-touch-icon.png': 'image/png', './manifest.webmanifest': 'application/manifest+json' }
  for (const [rel, href] of [['icon', './favicon.ico'], ['apple-touch-icon', './apple-touch-icon.png'], ['manifest', './manifest.webmanifest']]) {
    await expect(page.locator(`link[rel="${rel}"][href="${href}"]`)).toHaveCount(1)
  }
  const manifest = await (await request.get('/manifest.webmanifest')).json()
  expect(manifest.name).toBe('Lernwerk')
  expect(manifest.icons.map((i) => i.purpose)).toEqual(['any', 'any', 'maskable'])
  for (const icon of manifest.icons) files[`./${icon.src}`] = icon.type
  // A stable name that other pages may link to (an app list, a start page).
  files['./icon-512.png'] = 'image/png'
  for (const [file, type] of Object.entries(files)) {
    const response = await request.get(file)
    expect(response.status(), file).toBe(200)
    expect(response.headers()['content-type'], file).toBe(type)
  }
})

test('the third-party notices are served and also end the single file', async ({ request }) => {
  const notices = await request.get('/THIRD-PARTY-NOTICES.txt')
  expect(notices.status()).toBe(200)
  expect(notices.headers()['content-type']).toBe('text/plain; charset=utf-8')
  const text = await notices.text()
  for (const name of ['react', 'oidc-client-ts', 'katex', '@fontsource-variable/nunito']) expect(text).toContain(`\n${name} `)
  expect(offlineFile()).toContain('Lernwerk includes the following third-party software and fonts.')
})
