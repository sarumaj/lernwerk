// Lessons, a practice session and the stored progress.
import { test, expect } from '@playwright/test'
import { acceptDialogs, openCourse } from './helpers.js'

test.beforeEach(async ({ page }) => { acceptDialogs(page); await openCourse(page) })

test('a lesson shows its parts, reveals the self-test and counts as read', async ({ page }) => {
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await expect(page.getByText(/^0 of \d+ lessons read$/)).toBeVisible()
  await page.locator('.lesson-link').first().click()
  await expect(page.getByText('Learning goals', { exact: true })).toBeVisible()
  await expect(page.getByText('Remember', { exact: true })).toBeVisible()
  await expect(page.getByText('Typical pitfall', { exact: true })).toBeVisible()
  const reveal = page.getByRole('button', { name: 'Show answer' }).first()
  await reveal.click()
  await expect(page.locator('.quiz:not(.exercises) .answer:not(.printonly)').first()).toBeVisible()
  await page.getByRole('button', { name: 'Next lesson →' }).click()
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await expect(page.getByText(/^1 of \d+ lessons read$/)).toBeVisible()
})

test('a practice session grades every answer and keeps the progress after a reload', async ({ page }) => {
  // One subject: a short session (10 questions, wrong ones return once at the end).
  await page.locator('.subjects .subject').filter({ hasText: 'Mathematik' }).click()
  const option = page.locator('.opts .opt').first(), finished = page.getByRole('heading', { name: 'Mathematik finished' })
  let answered = 0
  // Wait until either the next question or the end of the session is on screen before deciding.
  while (await expect(option.or(finished)).toBeVisible().then(() => option.isVisible())) {
    await page.locator('.opts .opt').first().click()
    await page.getByRole('button', { name: 'Sure', exact: true }).click()
    await expect(page.locator('.verdict')).toHaveText(/^(Correct|Wrong, the correct answer is [A-E])/)
    await expect(page.getByRole('heading', { name: 'Worked solution' })).toBeVisible()
    answered++
    await page.getByRole('button', { name: /^(Next|End session)$/ }).click()
  }
  expect(answered).toBeGreaterThanOrEqual(10)
  await expect(page.getByRole('heading', { name: 'Mathematik finished' })).toBeVisible()
  await expect(page.getByText(/^\d+ of 10 correct at the first attempt$/)).toBeVisible()
  await page.reload()
  await page.locator('.tabsbar').getByRole('button', { name: 'Progress' }).click()
  await expect(page.locator('.kpis > div:first-child > b')).toHaveText('10')
})

test('free recall and the true/false blitz run to the end', async ({ page }) => {
  await page.getByRole('button', { name: /Free recall/ }).click()
  for (let i = 0; i < 8; i++) {
    await page.getByRole('button', { name: 'Reveal' }).click()
    await page.getByRole('button', { name: 'Known', exact: true }).click()
  }
  await expect(page.getByRole('heading', { name: 'Free recall finished' })).toBeVisible()
  await page.getByRole('button', { name: 'Back to overview' }).click()
  await page.getByRole('button', { name: /True\/false blitz/ }).click()
  // Twelve statements, or fewer: after the recall round the blitz draws from the eight known questions.
  const done = page.getByRole('heading', { name: 'Blitz round over' })
  const yes = page.getByRole('button', { name: 'True', exact: true })
  for (let i = 0; i < 12 && (await expect(yes.or(done)).toBeVisible().then(() => yes.isVisible())); i++) {
    await yes.click()
    await expect(page.locator('.verdict')).toHaveText(/^(Correct · the answer is correct|Not quite · the answer is wrong)$/)
    await page.getByRole('button', { name: 'Next', exact: true }).click()
  }
  await expect(page.getByRole('heading', { name: 'Blitz round over' })).toBeVisible()
})

test('formulas arrive rendered: KaTeX markup with MathML and the inlined fonts', async ({ page }) => {
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await page.locator('.tabs').getByRole('button', { name: /Mathematik/ }).click()
  await page.locator('.lesson-link', { hasText: 'Potenzen und Zehnerpotenzen' }).click()
  const formulas = page.locator('.points .katex')
  await expect(formulas.first()).toBeVisible()
  expect(await formulas.count()).toBeGreaterThan(4)
  await expect(page.locator('.points .katex math').first()).toBeAttached()
  await expect(page.locator('.points .katex-html').first()).toBeVisible()
  // The fonts are inlined in the bundle (data: URLs, allowed by the CSP's font-src).
  const loaded = await page.evaluate(async () => { await document.fonts.ready; return [...document.fonts].filter((f) => f.family.includes('KaTeX_Main') && f.status === 'loaded').length })
  expect(loaded).toBeGreaterThan(0)
})

test('a lesson teaches in paragraphs and reveals an exercise hint before its solution', async ({ page }) => {
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await page.locator('.tabs').getByRole('button', { name: /Mathematik/ }).click()
  await page.locator('.lesson-link', { hasText: 'Prozentrechnung, Dreisatz' }).click()
  await expect(page.locator('.lesson .prose').first()).toContainText('von Hundert')
  await expect(page.getByRole('heading', { name: 'Practice' })).toBeVisible()
  const exercise = page.locator('.exercises > li').first()
  await expect(exercise.locator('.hint:visible')).toHaveCount(0)
  await exercise.getByRole('button', { name: 'Show hint' }).click()
  await expect(exercise.locator('.hint:visible')).toContainText('Grundwert')
  await expect(exercise.locator('.answer:visible')).toHaveCount(0)
  await exercise.getByRole('button', { name: 'Show solution' }).click()
  await expect(exercise.locator('.answer:visible')).toContainText('5 g')
  await expect(exercise.getByRole('button', { name: /^Show / })).toHaveCount(0)
})
