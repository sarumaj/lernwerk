// The header, signed in and as a guest: its controls stay on one row and right-aligned on a wide
// screen, nothing in it overflows a phone's width (where the search is an icon that opens the
// field), the sync state has an accessible name, and the account panel works by keyboard.
// Signed in through the header-mode server (the proxy's headers set by the test); the sign-out
// button appears only with a logout URL, which the test adds to config.json.
import { test, expect } from '@playwright/test'
import { chooseLanguage, course, PROXY_SECRET } from './helpers.js'

const GUEST = 'http://127.0.0.1:4173'
const person = (user) => ({ 'X-Auth-Proxy-Secret': PROXY_SECRET, 'Remote-User': user, 'Remote-Name': 'Alexandra Example-Longname', 'Remote-Groups': '' })

async function open(browser, { width, signedIn }) {
  const context = await browser.newContext({
    viewport: { width, height: 800 },
    extraHTTPHeaders: signedIn ? person(`header-${Date.now()}-${Math.floor(Math.random() * 1e6)}`) : {},
  })
  const page = await context.newPage()
  if (signedIn) {
    await page.route('**/config.json', async (route) => {
      const response = await route.fetch()
      await route.fulfill({ response, json: { ...(await response.json()), logoutUrl: '/signed-out' } })
    })
  }
  await page.goto(signedIn ? '/' : `${GUEST}/`)
  await page.getByRole('button', { name: new RegExp(course.title) }).click()
  await expect(page.locator('.tabsbar')).toBeVisible()
  if (signedIn) await expect(page.getByRole('status', { name: 'Saved and synced' })).toBeVisible()
  return { context, page }
}

/** Fails when two of the controls overlap. */
function apart(controls) {
  for (let i = 0; i < controls.length; i++) {
    for (let j = i + 1; j < controls.length; j++) {
      const a = controls[i], b = controls[j]
      const overlap = a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1
      expect(overlap, `controls ${i} and ${j} overlap`).toBe(false)
    }
  }
}

/** The boxes of the header and of its visible controls. */
const boxes = (page) => page.locator('header.top').evaluate((header) => {
  const box = (el) => { const r = el.getBoundingClientRect(); return { left: r.left, right: r.right, top: r.top, bottom: r.bottom, cy: (r.top + r.bottom) / 2 } }
  const controls = [...header.querySelectorAll('.brand, .course-switch, .search input, .search-toggle, .top-end button:not(.account-panel button), .top-end .sync-state')]
    .filter((el) => el.getClientRects().length && getComputedStyle(el).display !== 'none' && getComputedStyle(el).visibility !== 'hidden')
  return { header: box(header), end: box(header.querySelector('.top-end')), controls: controls.map(box), overflow: header.scrollWidth - header.clientWidth, page: document.documentElement.scrollWidth - window.innerWidth }
})

for (const signedIn of [true, false]) {
  const who = signedIn ? 'signed in' : 'as a guest'

  for (const width of [1280, 800]) test(`the header's controls are on one row and right-aligned at ${width} px, ${who}`, async ({ browser }) => {
    const { context, page } = await open(browser, { width, signedIn })
    const b = await boxes(page)
    apart(b.controls)
    const row = b.controls[0].cy
    for (const c of b.controls) expect(Math.abs(c.cy - row)).toBeLessThan(4)
    expect(Math.abs(b.end.right - b.header.right)).toBeLessThan(2)
    expect(b.overflow).toBe(0)
    await context.close()
  })

  test(`nothing in the header overflows a phone's width, ${who}`, async ({ browser }) => {
    const { context, page } = await open(browser, { width: 390, signedIn })
    const b = await boxes(page)
    apart(b.controls)
    expect(b.overflow).toBe(0)
    expect(b.page).toBeLessThanOrEqual(0)
    for (const c of b.controls) {
      expect(c.left).toBeGreaterThanOrEqual(0)
      expect(c.right).toBeLessThanOrEqual(390)
    }
    // One row there too, right-aligned.
    for (const c of b.controls) expect(Math.abs(c.cy - b.controls[0].cy)).toBeLessThan(4)
    expect(Math.abs(b.end.right - b.header.right)).toBeLessThan(2)
    // The search is an icon that opens the field over the bar; Escape closes it again.
    const field = page.getByRole('combobox', { name: 'Search the courses' })
    await expect(field).toBeHidden()
    await page.getByRole('button', { name: 'Search', exact: true }).click()
    await expect(field).toBeFocused()
    await field.press('Escape')
    await expect(field).toBeHidden()
    await expect(page.getByRole('button', { name: 'Search', exact: true })).toBeFocused()
    // In a lesson the music control joins the bar, which still fits.
    await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
    await page.locator('.lesson-link').first().click()
    await expect(page.getByRole('button', { name: 'Background music' })).toBeVisible()
    const lesson = await boxes(page)
    apart(lesson.controls)
    expect(lesson.overflow).toBe(0)
    for (const c of lesson.controls) {
      expect(c.right).toBeLessThanOrEqual(390)
      expect(Math.abs(c.cy - lesson.controls[0].cy)).toBeLessThan(4)
    }
    await context.close()
  })
}

test('the sync state has an accessible name and says when it is offline', async ({ browser }) => {
  const { context, page } = await open(browser, { width: 1280, signedIn: true })
  const state = page.locator('.sync-state')
  await expect(state).toHaveAccessibleName('Saved and synced')
  await expect(state).toHaveAttribute('title', 'Saved and synced')
  await expect(state.locator('svg')).toHaveAttribute('aria-hidden', 'true')
  // Offline: the server cannot be reached when the next answer would be sent.
  await context.setOffline(true)
  await page.evaluate(() => window.dispatchEvent(new Event('online')))
  await expect(page.getByRole('status', { name: /^Offline/ })).toBeVisible()
  await chooseLanguage(page, 'DE')
  await context.setOffline(false)
  await page.evaluate(() => window.dispatchEvent(new Event('online')))
  await expect(page.getByRole('status', { name: 'Gespeichert und abgeglichen' })).toBeVisible()
  await context.close()
})

test('the account panel holds name, language, settings and sign-out, and keeps the focus', async ({ browser }) => {
  const { context, page } = await open(browser, { width: 1280, signedIn: true })
  const toggle = page.getByRole('button', { name: 'Account: Alexandra Example-Longname' })
  await expect(toggle).toHaveAttribute('aria-expanded', 'false')
  await toggle.click()
  await expect(toggle).toHaveAttribute('aria-expanded', 'true')
  const panel = page.getByRole('dialog', { name: 'Account' })
  await expect(panel).toContainText('Alexandra Example-Longname')
  await expect(panel.getByRole('group', { name: 'Language' })).toBeVisible()
  await expect(panel.getByRole('button', { name: 'Sign out' })).toBeVisible()
  // The focus moves in and stays there: Tab from the last item comes back to the first.
  const items = panel.getByRole('button')
  await expect(items.first()).toBeFocused()
  const n = await items.count()
  for (let i = 1; i < n; i++) await page.keyboard.press('Tab')
  await expect(items.last()).toBeFocused()
  await page.keyboard.press('Tab')
  await expect(items.first()).toBeFocused()
  await page.keyboard.press('Shift+Tab')
  await expect(items.last()).toBeFocused()
  // Escape closes it and gives the focus back to its button.
  await page.keyboard.press('Escape')
  await expect(panel).toHaveCount(0)
  await expect(toggle).toBeFocused()
  // "/" does not pull the focus out of an open panel into the search.
  await toggle.click()
  await page.keyboard.press('/')
  await expect(items.first()).toBeFocused()
  await page.keyboard.press('Escape')
  // Settings opens the More view and closes the panel.
  await toggle.click()
  await panel.getByRole('button', { name: 'Settings' }).click()
  await expect(panel).toHaveCount(0)
  await expect(page.getByRole('heading', { level: 1, name: 'Settings' })).toBeVisible()
  // A click outside closes it too.
  await toggle.click()
  await page.locator('main').click({ position: { x: 5, y: 5 } })
  await expect(panel).toHaveCount(0)
  await context.close()
})

test('a guest who can sign in gets "Sign in" in the same place, without a shift of the bar', async ({ browser }) => {
  const context = await browser.newContext({ viewport: { width: 1280, height: 800 } })
  const page = await context.newPage()
  await page.goto('http://127.0.0.1:4175/')
  await page.getByRole('button', { name: new RegExp(course.title) }).click()
  await expect(page.locator('.profile').getByRole('button', { name: 'Sign in' })).toBeVisible()
  const b = await boxes(page)
  apart(b.controls)
  for (const c of b.controls) expect(Math.abs(c.cy - b.controls[0].cy)).toBeLessThan(4)
  expect(Math.abs(b.end.right - b.header.right)).toBeLessThan(2)
  // On a phone it keeps its icon and its name, and the bar still fits.
  await page.setViewportSize({ width: 390, height: 800 })
  const phone = await boxes(page)
  apart(phone.controls)
  expect(phone.overflow).toBe(0)
  for (const c of phone.controls) expect(c.right).toBeLessThanOrEqual(390)
  await expect(page.locator('.profile').getByRole('button', { name: 'Sign in' })).toBeVisible()
  await context.close()
})
