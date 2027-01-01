// The app's version in the footer of every page, the about page it links to, and the notice that
// the server has a newer build (version.json, polled by the open tab a few seconds after it starts).
// The served version.json is the build's own; the newer one is played by the test.
import { test, expect } from '@playwright/test'
import { chooseLanguage, course } from './helpers.js'

/** The build the server serves: { version, commit }. */
const served = async (request) => (await request.get('/version.json')).json()
const label = ({ version, commit }) => (commit ? `Lernwerk ${version} (${commit.slice(0, 7)})` : `Lernwerk ${version}`)

test('every page shows the version in its footer, which opens the about page', async ({ page, request }) => {
  const build = await served(request)
  expect(build.version).toMatch(/^\d+\.\d+\.\d+$/)
  await page.goto('/')
  const footer = page.locator('footer .app-version')
  await expect(footer).toHaveText(label(build))
  await page.getByRole('button', { name: new RegExp(course.title) }).click()
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
  await expect(footer).toHaveText(label(build))
  await page.goto('/#/search/Zelle')
  await expect(page.getByRole('heading', { name: 'Search', level: 1 })).toBeVisible()
  await expect(footer).toHaveText(label(build))

  await page.goBack()
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
  await footer.click()
  await expect(page).toHaveURL(/#\/about$/)
  await expect(page.getByRole('heading', { name: 'About Lernwerk', level: 1 })).toBeVisible()
  await expect(page.locator('.about-version')).toHaveText(build.version)
  if (build.commit) await expect(page.locator('.about-facts code')).toHaveText(build.commit.slice(0, 7))
  await expect(page.getByText('© 2026 Dawid Ciepiela')).toBeVisible()
  await expect(page.getByRole('link', { name: 'GNU AGPL-3.0-or-later' })).toBeVisible()
  await expect(page.getByRole('heading', { name: `What is new in ${build.version}` })).toBeVisible()
  await expect(page.getByText(/Mito’s voice:.*Pocket TTS/)).toBeVisible()
  const notices = page.getByRole('link', { name: 'Third-party notices' })
  expect((await request.get(await notices.getAttribute('href'))).ok()).toBe(true)
  await expect(page.locator('footer .app-version')).toHaveText(label(build))
  // Back returns to the course it was opened from.
  await page.getByRole('button', { name: '← Back' }).click()
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
})

test('the about page speaks German too', async ({ page }) => {
  await page.goto('/#/about')
  await chooseLanguage(page, 'DE')
  await expect(page.getByRole('heading', { name: 'Über Lernwerk', level: 1 })).toBeVisible()
  await expect(page.getByText('Die Versionshinweise sind auf Englisch.')).toBeVisible()
  await expect(page.getByRole('heading', { name: 'Nachweise' })).toBeVisible()
})

test('no notice while the server serves the build that runs', async ({ page }) => {
  const checked = page.waitForResponse((r) => r.url().endsWith('/version.json'))
  await page.goto('/')
  await checked
  await page.waitForTimeout(300)
  await expect(page.locator('.update-note')).toHaveCount(0)
})

test('a newer build on the server shows a notice with a reload, which can be put off', async ({ page, request }) => {
  const build = await served(request)
  const [major, minor] = build.version.split('.').map(Number)
  const next = `${major}.${minor + 1}.0`
  await page.route('**/version.json', (route) => route.fulfill({ json: { version: next, commit: 'f'.repeat(12) } }))
  await page.goto('/')
  const notice = page.getByRole('status').filter({ hasText: `A new version of Lernwerk is available: ${next}.` })
  await expect(notice).toBeVisible({ timeout: 10_000 })
  await expect(page.locator('footer .app-version')).toHaveText(`Lernwerk ${build.version} → ${next}`)

  // Later: gone for this build, also on the next page.
  await notice.getByRole('button', { name: 'Later' }).click()
  await expect(notice).toHaveCount(0)
  await page.getByRole('button', { name: new RegExp(course.title) }).click()
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
  await expect(page.locator('.update-note')).toHaveCount(0)

  // Reload: the page loads again (and, the test's server still "newer", asks again).
  await page.reload()
  await expect(notice).toBeVisible({ timeout: 10_000 })
  const loaded = page.waitForEvent('load')
  await notice.getByRole('button', { name: 'Reload' }).click()
  await loaded
  await expect(notice).toBeVisible({ timeout: 10_000 })
})

test('an older build on the server (a rollback) shows no notice', async ({ page }) => {
  let asked = false
  await page.route('**/version.json', (route) => { asked = true; return route.fulfill({ json: { version: '0.0.1', commit: 'f'.repeat(12) } }) })
  await page.goto('/')
  await expect.poll(() => asked, { timeout: 10_000 }).toBe(true)
  await page.waitForTimeout(300)
  await expect(page.locator('.update-note')).toHaveCount(0)
})

test('the same release built from another commit (main between releases) offers a reload too', async ({ page, request }) => {
  const build = await served(request)
  const other = { version: build.version, commit: 'e'.repeat(12) }
  await page.route('**/version.json', (route) => route.fulfill({ json: other }))
  await page.goto('/')
  await expect(page.getByRole('status').filter({ hasText: `A new version of Lernwerk is available: ${build.version} (eeeeeee).` })).toBeVisible({ timeout: 10_000 })
  await expect(page.locator('footer .app-version')).toHaveText(`${label(build)} → ${other.version} (eeeeeee)`)
})
