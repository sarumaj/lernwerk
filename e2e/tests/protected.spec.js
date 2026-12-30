// Protected courses (docs/DESIGN-protected-courses.md), in header mode: the test course of
// e2e/fixtures/packs is for the group testers. A member gets it after sign-in, learns in it with
// progress on the server, downloads its study sheet through the API and an offline copy that
// carries it; everyone else, and the bundle itself, never sees a word of it.
import { readFileSync, writeFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
import { test, expect } from '@playwright/test'
import { acceptDialogs, course, PROXY_SECRET } from './helpers.js'

const TITLE = 'Geschützter Testkurs'
const SECRET_TEXT = 'Kanarienwort'
const canary = JSON.parse(readFileSync(new URL('../fixtures/packs/index.json', import.meta.url), 'utf8')).courses[0].canary
const unique = (name) => `${name}-${Date.now()}-${Math.floor(Math.random() * 1e6)}`
const as = (user, groups) => ({ extraHTTPHeaders: { 'X-Auth-Proxy-Secret': PROXY_SECRET, 'Remote-User': user, 'Remote-Name': user, 'Remote-Groups': groups } })

/** The text of the file a click downloads. */
async function saved(page, click) {
  const [download] = await Promise.all([page.waitForEvent('download'), click()])
  return readFileSync(await download.path(), 'utf8')
}

async function open(browser, user, groups) {
  const context = await browser.newContext(as(user, groups))
  const page = await context.newPage()
  acceptDialogs(page)
  const errors = []
  page.on('pageerror', (e) => errors.push(e.message))
  page.on('console', (m) => { if (/Content Security Policy/i.test(m.text())) errors.push(m.text()) })
  await page.goto('/')
  await expect(page.getByRole('button', { name: new RegExp(course.title) })).toBeVisible()
  return { context, page, errors }
}

test('a member of the group learns in the protected course; its sheet and the offline copy come from the API', async ({ browser }, testInfo) => {
  const { context, page, errors } = await open(browser, unique('tess'), 'testers')
  await page.getByRole('button', { name: new RegExp(TITLE) }).click()
  await expect(page.locator('.tabsbar')).toBeVisible()
  const tab = (name) => page.locator('.tabsbar').getByRole('button', { name }).click()
  await tab('Learn')
  await page.locator('.lesson-link').first().click()
  await expect(page.getByText(new RegExp(SECRET_TEXT))).toBeVisible()
  // A lesson without a sheet in the pack offers none.
  await expect(page.getByRole('link', { name: /Study sheet/ })).toHaveCount(0)
  // The mini check marks the lesson read.
  await page.getByRole('button', { name: /^Mini check/ }).click()
  await expect(page.locator('.opts .opt').first()).toBeVisible()
  await page.getByRole('button', { name: 'Quit' }).click()
  // Its study sheet through the API (the folder next to the app has none of it).
  await tab('Learn')
  const sheet = await saved(page, () => page.getByRole('link', { name: /All study sheets Logik/ }).click())
  expect(sheet).toMatch(/^%PDF-/)
  expect((await context.request.get(`/sheets/fixture-protected/f1.pdf`)).status()).toBe(404)
  // Its progress (the lesson read) is stored on the server like a public course's.
  const me = await (await context.request.get('/api/me')).json()
  await expect.poll(async () => {
    const r = await context.request.get('/api/progress/fixture-protected', { headers: { 'X-Lernwerk-Profile': me.id } })
    return r.ok() ? Object.keys((await r.json()).state.read || {}) : []
  }, { timeout: 20_000 }).toContain('L1')
  // The offline copy: the app with this course, named for the person.
  await tab('More')
  const offline = await saved(page, () => page.getByRole('button', { name: 'Download offline copy' }).click())
  expect(offline).toContain(SECRET_TEXT)
  expect(offline).toMatch(/<!-- Lernwerk offline copy for tess-/)
  expect(errors).toEqual([])
  await context.close()

  // Opened as a file, without a server: the course is there, and the copy names its person.
  const path = testInfo.outputPath('offline.html')
  writeFileSync(path, offline)
  const file = await browser.newContext({ locale: 'en-GB' })
  const copy = await file.newPage()
  await copy.goto(pathToFileURL(path).href)
  await expect(copy.getByText(/Offline copy for tess-/).first()).toBeVisible()
  await expect(copy.getByRole('button', { name: new RegExp(TITLE) })).toBeVisible()
  await file.close()
})

test('everyone else never sees the protected course, nor does the bundle hold it', async ({ browser, request }) => {
  const { context, page, errors } = await open(browser, unique('olaf'), 'others')
  await expect(page.getByRole('button', { name: new RegExp(TITLE) })).toHaveCount(0)
  const headers = { 'X-Lernwerk-Profile': (await (await context.request.get('/api/me')).json()).id }
  expect((await context.request.get('/api/courses/fixture-protected', { headers })).status()).toBe(404)
  expect(await (await context.request.get('/api/courses', { headers })).json()).toEqual([])
  expect(errors).toEqual([])
  await context.close()
  // The page and every file it is served with: public courses only.
  const html = await (await request.get('/')).text()
  expect(html).not.toContain(SECRET_TEXT)
  expect(html).not.toContain(canary)
  expect(html).not.toContain(TITLE)
})
