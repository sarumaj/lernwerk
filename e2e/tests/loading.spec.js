// The loading indicator: in the page before the bundle, so it shows while the file still arrives;
// the app's own while sign-in resolves; gone once the app is there; still without motion when
// reduced motion is asked for; a note instead without JavaScript.
import { test, expect } from '@playwright/test'
import { course } from './helpers.js'

test('the indicator comes before the bundle in the page, and goes when the app is there', async ({ page, request }) => {
  const html = await (await request.get('/')).text()
  const indicator = html.indexOf('class="boot"')
  expect(indicator).toBeGreaterThan(0)
  expect(indicator).toBeLessThan(html.indexOf('<script'))
  expect(indicator).toBeLessThan(html.lastIndexOf('<style'))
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
