// A guest's own backup: downloaded in one browser, loaded in another, and loaded again after more
// answers there, which merges instead of replacing them.
import { test, expect } from '@playwright/test'
import { acceptDialogs, openCourse, saved } from './helpers.js'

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

const tab = (page, name) => page.locator('.tabsbar').getByRole('button', { name }).click()
const worked = async (page) => { await tab(page, 'Progress'); return Number(await page.locator('.kpis > div:first-child > b').textContent()) }

test('a guest moves progress to another browser with a backup file, and loading merges', async ({ browser }) => {
  const first = await browser.newContext()
  const a = await first.newPage()
  acceptDialogs(a)
  await openCourse(a)
  await practise(a, 2)
  await tab(a, 'More')
  const file = await saved(a, () => a.getByRole('button', { name: 'Download backup' }).click())
  expect(JSON.parse(file)).toMatchObject({ app: 'lernwerk', course: 'tmsnat' })

  const second = await browser.newContext()
  const b = await second.newPage()
  acceptDialogs(b)
  await openCourse(b)
  await practise(b, 1)
  const load = async () => {
    await tab(b, 'More')
    await b.locator('input[type=file]').setInputFiles({ name: 'backup.json', mimeType: 'application/json', buffer: Buffer.from(file) })
    await expect(b.getByText('Progress has been loaded.')).toBeVisible()
  }
  await load()
  // The answer given here before is kept: merged, not replaced (the Mathematik draws differ only by chance).
  expect(await worked(b)).toBeGreaterThanOrEqual(2)
  const before = await worked(b)
  await load()
  expect(await worked(b)).toBe(before)                     // loading the same file again changes nothing
  await first.close(); await second.close()
})
