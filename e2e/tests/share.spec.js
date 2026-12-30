// Share links of protected courses (server/shares.mjs), in header mode: a member of the group
// testers shares one module of the protected test course; a visitor without an account opens the
// link in a fresh browser and learns in exactly that module as a guest, nothing of the other one;
// the creator sees the use and revokes the link, after which the visitor's copy is gone and the
// link shows the "expired" page. The expiry's limits are tested in server/test/shares.test.mjs.
import { test, expect } from '@playwright/test'
import { acceptDialogs, PROXY_SECRET } from './helpers.js'

const TITLE = 'Geschützter Testkurs'
const SHARED_WORD = 'Zitronenfalter'        // in the lesson of the module Logik
const OTHER_WORD = 'Nachtpfauenauge'        // in the lesson of the module Mengen
const unique = (name) => `${name}-${Date.now()}-${Math.floor(Math.random() * 1e6)}`
const as = (user, groups) => ({ extraHTTPHeaders: { 'X-Auth-Proxy-Secret': PROXY_SECRET, 'Remote-User': user, 'Remote-Name': user, 'Remote-Groups': groups } })

/** Creates a link to the module Logik as a member, from the course card; returns its URL. */
async function share(page, days) {
  const card = page.locator('.course-wrap', { hasText: TITLE })
  await card.getByRole('button', { name: /Share/ }).click()
  const dialog = page.getByRole('dialog')
  await expect(dialog.getByRole('heading', { name: new RegExp(TITLE) })).toBeVisible()
  // The date picker reaches 90 days ahead at most.
  const picker = dialog.locator('input[type="date"]')
  const max = new Date(); max.setDate(max.getDate() + 90)
  const ymd = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
  await expect(picker).toHaveAttribute('max', ymd(max))
  await dialog.getByLabel('One module').check()
  await dialog.getByLabel('Module', { exact: true }).selectOption('Logik')
  await dialog.getByRole('button', { name: `${days} days` }).click()
  await dialog.getByRole('button', { name: 'Create link' }).click()
  const link = await dialog.getByLabel('Share link').inputValue()
  expect(link).toMatch(/\/s\/[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/)
  await dialog.getByRole('button', { name: 'Done' }).click()
  await expect(dialog).toHaveCount(0)
  return link
}

test('a member shares one module; a visitor learns in it alone until the link is revoked', async ({ browser }) => {
  const member = await browser.newContext(as(unique('tess'), 'testers'))
  const page = await member.newPage()
  acceptDialogs(page)
  await page.goto('/')
  await expect(page.locator('.course-wrap', { hasText: TITLE })).toBeVisible()
  // A public course has nothing to share.
  await expect(page.locator('.course-wrap').filter({ hasNotText: TITLE }).getByRole('button', { name: /Share/ })).toHaveCount(0)
  const link = await share(page, 7)
  // The server, not the dialog, enforces the limit.
  const me = await (await member.request.get('/api/me')).json()
  const refused = await member.request.post('/api/shares', { headers: { 'X-Lernwerk-Profile': me.id }, data: { course: 'fixture-protected', days: 91 } })
  expect(refused.status()).toBe(400)

  // The visitor: a fresh browser, no account.
  const visitor = await browser.newContext({ locale: 'en-GB' })
  const guest = await visitor.newPage()
  const errors = []
  guest.on('pageerror', (e) => errors.push(e.message))
  guest.on('console', (m) => { if (/Content Security Policy/i.test(m.text())) errors.push(m.text()) })
  await guest.goto(link)
  await expect(guest).toHaveURL(/\/#\/c\/fixture-protected$/)
  await expect(guest.getByText(/The module “Logik” was shared with you until/)).toBeVisible()
  await guest.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await expect(guest.locator('.tabs button')).toHaveText([/Logik/])
  await guest.locator('.lesson-link').first().click()
  await expect(guest.getByText(new RegExp(SHARED_WORD))).toBeVisible()
  expect(await guest.content()).not.toContain(OTHER_WORD)
  // What the server gives the visitor: the module, and nothing of the API.
  const course = await visitor.request.get('/s/course')
  expect(course.ok()).toBe(true)
  expect(await course.text()).not.toContain(OTHER_WORD)
  expect((await visitor.request.get('/api/courses/fixture-protected')).status()).toBe(401)
  // Progress as a guest, in this browser.
  await guest.getByRole('button', { name: /^Mini check/ }).click()
  await expect(guest.locator('.opts .opt').first()).toBeVisible()
  await guest.getByRole('button', { name: 'Quit' }).click()
  expect(await guest.evaluate(() => Object.keys(localStorage).some((k) => k === 'lernwerk:guest:fixture-protected'))).toBe(true)
  expect(errors).toEqual([])

  // The creator sees the use and revokes the link.
  await page.locator('.course-wrap', { hasText: TITLE }).locator('button.course').click()
  await page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  const row = page.locator('.share-list li', { hasText: 'Logik' })
  await expect(row).toContainText('opened 1×')
  await row.getByRole('button', { name: 'Revoke' }).click()
  await expect(row).toContainText('revoked on')

  // The visitor's copy is gone at the next start, and the link shows the page an unknown link gets.
  await guest.reload()
  await expect(guest.getByText(/The course shared with you is no longer available/)).toBeVisible()
  await expect(guest.getByRole('button', { name: new RegExp(TITLE) })).toHaveCount(0)
  expect((await visitor.request.get('/s/course')).status()).toBe(404)
  await guest.goto(link)
  await expect(guest.getByRole('heading', { name: /This link has expired/ })).toBeVisible()
  await member.close()
  await visitor.close()
})

test('a module shared from the Learn view; the whole course stays the member\'s', async ({ browser }) => {
  const member = await browser.newContext(as(unique('tom'), 'testers'))
  const page = await member.newPage()
  await page.goto('/')
  await page.locator('.course-wrap', { hasText: TITLE }).locator('button.course').click()
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await page.locator('.tabs').getByRole('button', { name: /Mengen/ }).click()
  await page.getByRole('button', { name: 'Share the module Mengen' }).click()
  const dialog = page.getByRole('dialog')
  await expect(dialog.getByLabel('One module')).toBeChecked()
  await expect(dialog.getByLabel('Module', { exact: true })).toHaveValue('Mengen')
  await dialog.getByRole('button', { name: 'Create link' }).click()
  const link = await dialog.getByLabel('Share link').inputValue()
  const visitor = await browser.newContext({ locale: 'en-GB' })
  const guest = await visitor.newPage()
  await guest.goto(link)
  await guest.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await expect(guest.locator('.tabs button')).toHaveText([/Mengen/])
  expect(await (await visitor.request.get('/s/course')).text()).not.toContain(SHARED_WORD)
  // Leaving forgets the share in this browser.
  await guest.getByRole('button', { name: 'Leave' }).click()
  await expect(guest.getByRole('button', { name: new RegExp(TITLE) })).toHaveCount(0)
  expect((await visitor.request.get('/s/course')).status()).toBe(404)
  await member.close()
  await visitor.close()
})
