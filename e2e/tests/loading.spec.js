// The loading indicator: in the page before the loader, so it shows at once; the loader's progress
// bar while the app's files arrive, a retry when they fail or stall; the app's own indicator while
// sign-in resolves; gone once the app is there; still without motion when reduced motion is asked
// for; a note instead without JavaScript. The app's files are cached for good.
import { test, expect } from '@playwright/test'
import { course, offlineFile } from './helpers.js'

test('the indicator comes before the bundle in the page, and goes when the app is there', async ({ page, request }) => {
  const html = await (await request.get('/')).text()
  const indicator = html.indexOf('class="boot"')
  expect(indicator).toBeGreaterThan(0)
  expect(indicator).toBeLessThan(html.indexOf('<script'))
  // In the single file, before the bundle's script and styles, which the build moves behind it.
  const single = offlineFile()
  expect(single.indexOf('class="boot"')).toBeLessThan(single.indexOf('<script type="module"'))
  expect(single.indexOf('class="boot"')).toBeLessThan(single.lastIndexOf('<style'))
  // The app's own while config.json (sign-in) is held back.
  let release
  const held = new Promise((resolve) => { release = resolve })
  await page.route('**/config.json', async (route) => { await held; await route.continue() })
  await page.goto('/')
  const spinner = page.getByRole('status').filter({ hasText: 'Loading' })
  await expect(spinner).toBeVisible()
  await expect(page.locator('.boot .boot-ring')).toBeVisible()
  release()
  await expect(page.getByRole('button', { name: new RegExp(course.title) })).toBeVisible()
  await expect(page.locator('.boot')).toHaveCount(0)
})

test('with reduced motion the indicator does not turn', async ({ browser }) => {
  const context = await browser.newContext({ reducedMotion: 'reduce' })
  const page = await context.newPage()
  await page.route('**/config.json', () => {})          // never answered: the indicator stays
  await page.goto('/')
  await expect(page.locator('.boot-ring')).toBeVisible()
  expect(await page.locator('.boot-ring').evaluate((el) => getComputedStyle(el).animationName)).toBe('none')
  await context.close()
})

test('without JavaScript the page says so instead of loading forever', async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false })
  const page = await context.newPage()
  await page.goto('/')
  // Playwright's text queries skip <noscript>; the element itself is what the visitor sees.
  await expect(page.locator('.boot-noscript')).toBeVisible()
  await expect(page.locator('.boot-noscript')).toContainText('Lernwerk needs JavaScript')
  await expect(page.locator('.boot')).toBeHidden()
  await context.close()
})

test('the progress bar counts the bytes of the app\'s files while they arrive', async ({ page }) => {
  let release
  const held = new Promise((resolve) => { release = resolve })
  await page.route('**/assets/index-*.js', async (route) => { await held; await route.continue() })
  await page.goto('/')
  const bar = page.getByRole('progressbar')
  await expect(bar).toBeVisible()
  await expect(page.locator('.boot-count')).toHaveText(/^\d+,\d \/ \d+,\d MB · \d+ %$/)
  const before = Number(await bar.getAttribute('aria-valuenow'))
  expect(before).toBeLessThan(100)
  release()
  await expect(page.getByRole('button', { name: new RegExp(course.title) })).toBeVisible()
  await expect(page.locator('.boot')).toHaveCount(0)
})

test('a failed load offers a retry, which loads the app', async ({ page }) => {
  await page.route('**/assets/index-*.js', (route) => route.abort())
  await page.goto('/')
  await expect(page.getByRole('alert')).toContainText('Lernwerk could not be loaded')
  await page.unroute('**/assets/index-*.js')
  await page.getByRole('button', { name: /Try again/ }).click()
  await expect(page.getByRole('button', { name: new RegExp(course.title) })).toBeVisible()
})

test('a load that stalls says so and offers a retry', async ({ page }) => {
  await page.clock.install()
  await page.route('**/assets/index-*.js', () => {})          // never answered
  await page.goto('/')
  await expect(page.getByRole('progressbar')).toBeVisible()
  await page.clock.runFor(16_000)
  await expect(page.getByRole('alert')).toContainText('Loading is taking unusually long')
  await expect(page.getByRole('button', { name: /Try again/ })).toBeVisible()
})

test('the app\'s files are content-hashed and cached for good; the page is revalidated', async ({ page, request }) => {
  const html = await (await request.get('/')).text()
  const urls = [...html.matchAll(/"url":"\.\/(assets\/[^"]+)"/g)].map((m) => m[1])
  expect(urls.some((u) => /^assets\/index-[\w-]+\.js$/.test(u))).toBe(true)
  for (const url of urls) expect((await request.get(url)).headers()['cache-control']).toBe('public, max-age=31536000, immutable')
  expect((await request.get('/')).headers()['cache-control']).toBe('no-cache')
  // A second visit takes the files from the cache: next to nothing goes over the network.
  await page.goto('/')
  await expect(page.getByRole('button', { name: new RegExp(course.title) })).toBeVisible()
  const cdp = await page.context().newCDPSession(page)
  await cdp.send('Network.enable')
  let bytes = 0
  cdp.on('Network.loadingFinished', (e) => { bytes += e.encodedDataLength })
  await page.goto('/')
  await expect(page.getByRole('button', { name: new RegExp(course.title) })).toBeVisible()
  expect(bytes).toBeLessThan(50_000)
})

test('the first visit fetches each of the app\'s files once: the loader\'s copy starts the app', async ({ page }) => {
  const cdp = await page.context().newCDPSession(page)
  await cdp.send('Network.enable')
  const fetched = {}
  cdp.on('Network.responseReceived', ({ response: r }) => {
    if (r.url.includes('/assets/index-') && !r.fromDiskCache && !r.fromMemoryCache) fetched[r.url] = (fetched[r.url] || 0) + 1
  })
  await page.goto('/')
  await expect(page.getByRole('button', { name: new RegExp(course.title) })).toBeVisible()
  expect(Object.keys(fetched).length).toBeGreaterThan(1)          // the script and the style sheet
  for (const [url, n] of Object.entries(fetched)) expect(n, url).toBe(1)
})
