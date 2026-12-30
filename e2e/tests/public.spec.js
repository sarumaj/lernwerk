// A public app with an optional sign-in (AUTH_OPTIONAL=true): the proxy lets everyone see the app
// and protects /api/ alone. Each test plays that proxy for /api/: without a session it answers as
// a forward-auth proxy does (401 to a request that does not accept HTML, else a redirect to its
// sign-in page); with one it adds the person's headers and its secret. A visitor learns as a guest
// and the app sends nothing; "Sign in" leads through the proxy back to the app, signed in, and
// takes the guest's progress along. The other guest tests also run against this server.
import { test, expect } from '@playwright/test'
import { acceptDialogs, openCourse, PROXY_SECRET } from './helpers.js'

const unique = (name) => `${name}-${Date.now()}-${Math.floor(Math.random() * 1e6)}`

/** Plays the authenticating proxy for /api/; sign the person in with proxy.signIn(). */
async function proxy(context, user) {
  const state = { session: false, requests: [] }
  await context.route('**/api/**', async (route) => {
    const req = route.request()
    state.requests.push(`${req.method()} ${new URL(req.url()).pathname}`)
    if (!state.session) {
      // The sign-in page (where the proxy's redirect leads): here it signs the person in at once
      // and sends them back. A page, not a redirect: Playwright does not route a redirect's target.
      if ((req.headers().accept || '').includes('text/html')) {
        state.session = true
        return route.fulfill({ status: 200, contentType: 'text/html', body: `<meta http-equiv="refresh" content="0;url=${req.url()}">` })
      }
      return route.fulfill({ status: 401, contentType: 'text/plain', body: '401 Unauthorized' })
    }
    return route.continue({ headers: { ...req.headers(), 'X-Auth-Proxy-Secret': PROXY_SECRET, 'Remote-User': user, 'Remote-Name': user, 'Remote-Groups': '' } })
  })
  return state
}

/** Answers n questions of one subject in a practice session and ends it. */
async function practise(page, n) {
  await page.locator('.subjects .subject').filter({ hasText: 'Mathematik' }).click()
  for (let i = 0; i < n; i++) {
    await page.locator('.opts .opt').first().click()
    await page.getByRole('button', { name: 'Sure', exact: true }).click()
    await expect(page.locator('.verdict')).toBeVisible()
    await page.getByRole('button', { name: /^(Next|End session)$/ }).click()
  }
  await page.getByRole('button', { name: 'Quit' }).click()
}

const worked = async (page) => {
  await page.locator('.tabsbar').getByRole('button', { name: 'Progress' }).click()
  return Number(await page.locator('.kpis > div:first-child > b').textContent())
}

test('a visitor learns as a guest: nothing is sent, no cookie, no error', async ({ browser }) => {
  const context = await browser.newContext()
  const seen = await proxy(context, unique('nobody'))
  const page = await context.newPage()
  acceptDialogs(page)
  const errors = []
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') errors.push(m.text()) })
  page.on('pageerror', (e) => errors.push(e.message))
  await page.goto('/')
  await expect(page.getByText('You are learning as a guest')).toBeVisible()
  await expect(page.locator('.profile').getByRole('button', { name: 'Sign in' })).toBeVisible()
  await openCourse(page)
  await practise(page, 2)
  expect(await worked(page)).toBe(2)
  await page.reload()
  expect(await worked(page)).toBe(2)
  await page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  await expect(page.getByRole('heading', { name: 'Progress on all your devices' })).toBeVisible()
  await expect(page.getByRole('heading', { name: 'Progress on the server' })).toHaveCount(0)
  expect(seen.requests).toEqual([])
  expect(await context.cookies()).toEqual([])
  expect(errors).toEqual([])
  await context.close()
})

test('signing in goes through the proxy, comes back signed in and takes the guest\'s progress along', async ({ browser }) => {
  const user = unique('lena')
  const context = await browser.newContext()
  const seen = await proxy(context, user)
  const page = await context.newPage()
  acceptDialogs(page)
  await openCourse(page)
  await practise(page, 3)
  await page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  await page.getByRole('button', { name: 'Sign in' }).last().click()
  await expect(page.locator('.profile-name')).toHaveText(user)
  await expect(page.locator('.profile').getByRole('button', { name: 'Sign in' })).toHaveCount(0)
  expect(seen.requests.slice(0, 3)).toEqual(['GET /api/login', 'GET /api/login', 'GET /api/me'])
  // Taken over (the dialog was accepted), then kept on the server.
  expect(await worked(page)).toBeGreaterThanOrEqual(3)
  await expect.poll(() => seen.requests.some((r) => r.startsWith('PUT /api/progress/')), { timeout: 20_000 }).toBe(true)
  // A later visit finds the session without another sign-in.
  await page.reload()
  await expect(page.locator('.profile-name')).toHaveText(user)
  // The session ends at the proxy: the answers stay on this device, and the app offers a sign-in.
  seen.session = false
  await page.locator('.tabsbar').getByRole('button', { name: 'Today' }).click()
  await practise(page, 1)
  await expect(page.locator('.sync-note')).toContainText('Your sign-in has ended', { timeout: 20_000 })
  await page.locator('.sync-note').getByRole('button', { name: 'Sign in' }).click()
  await expect(page.locator('.sync-note')).toHaveCount(0)
  await expect(page.locator('.profile-name')).toHaveText(user)
  await context.close()
})

test('signing in from a lesson comes back to that lesson', async ({ browser }) => {
  const user = unique('ada')
  const context = await browser.newContext()
  await proxy(context, user)
  const page = await context.newPage()
  acceptDialogs(page)
  // The proxy's sign-in returns to the app's bare URL; the app keeps the view in the tab's session.
  await page.goto('/#/c/tmsnat/lesson/M4')
  await expect(page.getByRole('heading', { level: 1, name: 'Wahrscheinlichkeit, Kombinatorik, Statistik' })).toBeVisible()
  await page.locator('.profile').getByRole('button', { name: 'Sign in' }).click()
  await expect(page.locator('.profile-name')).toHaveText(user)
  await expect(page).toHaveURL(/#\/c\/tmsnat\/lesson\/M4$/)
  await expect(page.getByRole('heading', { level: 1, name: 'Wahrscheinlichkeit, Kombinatorik, Statistik' })).toBeVisible()
  await context.close()
})

test('a session that ended at the proxy leaves a guest, without an error shown', async ({ browser }) => {
  const context = await browser.newContext()
  const seen = await proxy(context, unique('max'))
  const page = await context.newPage()
  await page.goto('/')
  await page.evaluate(() => localStorage.setItem('lernwerk:signin', '1'))
  await page.reload()
  await expect(page.getByText('You are learning as a guest')).toBeVisible()
  await expect(page.locator('.note.warn')).toHaveCount(0)
  expect(seen.requests).toEqual(['GET /api/me'])
  expect(await page.evaluate(() => localStorage.getItem('lernwerk:signin'))).toBeNull()
  // Not asked again.
  await page.reload()
  await expect(page.getByText('You are learning as a guest')).toBeVisible()
  expect(seen.requests).toEqual(['GET /api/me'])
  await context.close()
})
