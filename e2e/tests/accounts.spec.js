// Accounts in header mode, as behind a forward-auth proxy: each browser context sends the proxy's
// headers itself. Progress follows a person across devices, another account in the same browser
// is refused, the admin sees learners read-only, the page runs under the server's CSP, and headers
// that did not come with the proxy's secret sign nobody in.
import { test, expect } from '@playwright/test'
import { readPeople } from '../../app/src/progress.js'
import { acceptDialogs, course, PROXY_SECRET, saved } from './helpers.js'

// The server's data directory outlives a run: every test uses fresh names.
const unique = (name) => `${name}-${Date.now()}-${Math.floor(Math.random() * 1e6)}`
const as = (user, groups = '') => ({ extraHTTPHeaders: { 'X-Auth-Proxy-Secret': PROXY_SECRET, 'Remote-User': user, 'Remote-Name': user, 'Remote-Groups': groups } })

async function device(browser, user, groups) {
  const context = await browser.newContext(as(user, groups))
  const page = await context.newPage()
  acceptDialogs(page)
  const violations = []
  page.on('console', (m) => { if (/Content Security Policy/i.test(m.text())) violations.push(m.text()) })
  await page.goto('/')
  await page.getByRole('button', { name: new RegExp(course.title) }).click()
  await expect(page.locator('.tabsbar')).toBeVisible()
  return { context, page, violations }
}

/** Answers n questions of one subject (Mathematik by default) in a practice session and ends it. */
async function practise(page, n, subject = 'Mathematik') {
  await page.locator('.subjects .subject').filter({ hasText: subject }).click()
  for (let i = 0; i < n; i++) {
    await page.locator('.opts .opt').first().click()
    await page.getByRole('button', { name: 'Sure', exact: true }).click()
    await expect(page.locator('.verdict')).toBeVisible()
    await page.getByRole('button', { name: /^(Next|End session)$/ }).click()
  }
  await page.getByRole('button', { name: 'Quit' }).click()
}

/** Number of questions answered in the copy stored on the server, as the context's person. */
async function stored(context) {
  const me = await (await context.request.get('/api/me')).json()
  const r = await context.request.get(`/api/progress/${course.id}`, { headers: { 'X-Lernwerk-Profile': me.id } })
  return r.status() === 404 ? 0 : Object.keys((await r.json()).state.cards).length
}

/** Whether the page's copies have changes not sent yet (the sync bookkeeping's dirty flag). */
const unsent = (page) => page.evaluate(() => Object.keys(localStorage)
  .filter((k) => k.startsWith('lernwerk:') && k.endsWith(':sync'))
  .some((k) => { try { return JSON.parse(localStorage.getItem(k)).dirty === true } catch { return false } }))

/** Waits until the server holds at least n answered questions of this person (sync is debounced). */
const uploaded = (context, n) => expect.poll(() => stored(context), { timeout: 20_000 }).toBeGreaterThanOrEqual(n)

const worked = (page) => page.locator('.kpis > div:first-child > b')

const progressTab = (page) => page.locator('.tabsbar').getByRole('button', { name: 'Progress' }).click()
const todayTab = (page) => page.locator('.tabsbar').getByRole('button', { name: 'Today' }).click()
const count = async (page) => Number(await worked(page).textContent())

test('progress follows a person to a second device and both devices merge', async ({ browser }) => {
  const anna = unique('anna')
  const a = await device(browser, anna)
  await expect(a.page.locator('.profile-name')).toHaveText(anna)
  await practise(a.page, 3)
  await uploaded(a.context, 3)
  const b = await device(browser, anna)
  await progressTab(b.page)
  await expect(worked(b.page)).toHaveText('3')
  await todayTab(b.page)
  await practise(b.page, 2)
  await progressTab(b.page)
  const afterB = await count(b.page)
  await uploaded(b.context, afterB)
  // Device A answers more on top of its old copy; its sync pulls B's answers and merges them in.
  // Practice may draw questions already answered, so the counts are not plain sums: wait until A
  // shows what the server holds, has nothing left to send, and includes everything B uploaded.
  await practise(a.page, 2)
  await progressTab(a.page)
  await expect.poll(async () => {
    const n = await count(a.page)
    // Nothing left to send: a debounced upload of A's last answer may still be on its way.
    return n >= afterB && !(await unsent(a.page)) && n === (await stored(a.context))
  }, { timeout: 20_000 }).toBe(true)
  const n = await count(a.page)
  await a.page.reload()
  await progressTab(a.page)
  await expect(worked(a.page)).toHaveText(String(n))
  await b.page.reload()
  await progressTab(b.page)
  await expect(worked(b.page)).toHaveText(String(n))
  expect([...a.violations, ...b.violations]).toEqual([])
  await a.context.close(); await b.context.close()
})

test('a tab loaded for one person does not save into another person\'s account', async ({ browser }) => {
  const a = await device(browser, unique('anna'))
  await a.context.setExtraHTTPHeaders(as(unique('ben')).extraHTTPHeaders)   // the proxy's session changed
  await practise(a.page, 1)
  await expect(a.page.locator('.sync-note').getByText('Someone else is signed in now')).toBeVisible({ timeout: 10_000 })
  await a.context.close()
})

test('the admin sees a learner\'s progress read-only; learners do not see the admin view', async ({ browser }) => {
  const lea = unique('lea')
  const l = await device(browser, lea)
  await expect(l.page.locator('.tabsbar').getByRole('button', { name: 'Learners' })).toHaveCount(0)
  await practise(l.page, 2)
  await uploaded(l.context, 2)
  const o = await device(browser, unique('owner'), 'family,admins')
  await o.page.locator('.tabsbar').getByRole('button', { name: 'Learners' }).click()
  const row = o.page.locator('.learners li').filter({ hasText: lea })
  await row.getByRole('button', { name: 'View progress' }).click()
  await expect(o.page.getByRole('heading', { name: `Progress of ${lea} (read only)` })).toBeVisible()
  await expect(worked(o.page)).toHaveText('2')
  await expect(o.page.getByRole('button', { name: 'Repeat these questions' })).toHaveCount(0)
  await l.context.close(); await o.context.close()
})

test('the admin restores a backup: merged by default, replaced when chosen, from the real files', async ({ browser }) => {
  const lea = unique('lea')
  const l = await device(browser, lea)
  await practise(l.page, 2)
  await uploaded(l.context, 2)
  const o = await device(browser, unique('owner'), 'admins')
  await o.page.locator('.tabsbar').getByRole('button', { name: 'Learners' }).click()
  const row = o.page.locator('.learners li').filter({ hasText: lea })
  const one = await saved(o.page, () => row.getByRole('button', { name: 'Download backup' }).click())
  // Everyone's backup holds her too, validated as the restore reads it.
  const all = readPeople(JSON.parse(await saved(o.page, () => o.page.getByRole('button', { name: 'Download everyone’s backup' }).click())))
  const me = await (await l.context.request.get('/api/me')).json()
  expect(Object.keys(all.people.find((p) => p.id === me.id).courses[course.id].cards)).toHaveLength(2)
  // She goes on learning after the backup.
  await todayTab(l.page)
  // Another subject, so the questions are new (a session brings due ones again); all sent.
  await practise(l.page, 2, 'Physik')
  await expect.poll(async () => !(await unsent(l.page)) && (await stored(l.context)) > 2, { timeout: 20_000 }).toBe(true)
  const after = await stored(l.context)
  const restore = async (mode) => {
    await o.page.getByLabel('Choose backup file').setInputFiles({ name: 'backup.json', mimeType: 'application/json', buffer: Buffer.from(one) })
    const plan = o.page.locator('.restore-plan tbody tr')
    await expect(plan).toHaveCount(1)
    await expect(plan).toContainText(lea)
    await expect(plan.locator('td').nth(2)).toHaveText('2')
    await expect(plan.locator('td').nth(3)).toContainText('changed after the backup')
    await expect(plan.locator('select')).toHaveValue('merge')
    if (mode !== 'merge') await plan.locator('select').selectOption(mode)
    const run = o.page.getByRole('button', { name: 'Restore 1' })
    await expect(run).toBeDisabled()
    await o.page.locator('.restore-confirm input').fill('RESTORE')
    await run.click()
    await expect(plan).toContainText('restored')
  }
  // Merge: nothing newer on the server is lost.
  await restore('merge')
  expect(await stored(l.context)).toBe(after)
  // Replace: the backup alone, on every device too.
  await restore('replace')
  expect(await stored(l.context)).toBe(2)
  await l.page.reload()
  await progressTab(l.page)
  await expect.poll(() => count(l.page), { timeout: 20_000 }).toBe(2)
  await l.context.close(); await o.context.close()
})

test('the privacy note and deleting one\'s data', async ({ browser }) => {
  const d = await device(browser, unique('dora'))
  await practise(d.page, 1)
  await uploaded(d.context, 1)
  await d.page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  await expect(d.page.getByRole('heading', { name: 'Privacy' })).toBeVisible()
  await expect(d.page.getByText(/stored on this app’s server under your account/)).toBeVisible()
  // Confirm and alert are accepted; the page reloads. Waited for from before the click: the cached
  // loader can finish the reload before the click's promise resolves.
  await Promise.all([d.page.waitForEvent('load'), d.page.getByRole('button', { name: 'Delete my data' }).click()])
  await expect(d.page.locator('.tabsbar')).toBeVisible()                    // the open course is remembered
  await d.page.locator('.tabsbar').getByRole('button', { name: 'Progress' }).click()
  await expect(worked(d.page)).toHaveText('0')
  await d.context.close()
})

test('user headers without the proxy\'s secret sign nobody in, not even as admin', async ({ browser }) => {
  const owner = unique('owner')
  const context = await browser.newContext({ extraHTTPHeaders: { 'Remote-User': owner, 'Remote-Name': owner, 'Remote-Groups': 'admins' } })
  expect((await context.request.get('/api/me')).status()).toBe(401)
  expect((await context.request.get('/api/admin/people', { headers: { 'X-Lernwerk-Profile': 'x' } })).status()).toBe(401)
  const page = await context.newPage()
  acceptDialogs(page)
  await page.goto('/')
  await page.getByRole('button', { name: new RegExp(course.title) }).click()
  await expect(page.locator('.tabsbar')).toBeVisible()
  await expect(page.locator('.profile-name')).not.toHaveText(owner)
  await expect(page.locator('.tabsbar').getByRole('button', { name: 'Learners' })).toHaveCount(0)
  await context.close()
})
