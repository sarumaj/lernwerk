// Navigation like a website: every view has its own URL (hash routes, app/src/router.js), the
// browser's Back and Forward move through the views instead of leaving the app, a reload and a
// link opened directly show the same view, a running round asks before Back drops it, and a
// simulation left by Back cannot be resumed with a fresh clock.
import { test, expect } from '@playwright/test'
import { course, openCourse } from './helpers.js'

const LESSON = { key: 'M4', topic: 'Wahrscheinlichkeit, Kombinatorik, Statistik', subject: 'Mathematik' }
const startHeading = (page) => page.getByRole('button', { name: 'Start daily session' }).first()
const lessonHeading = (page) => page.getByRole('heading', { level: 1, name: LESSON.topic })
const exam = course.exams.find((e) => e.kind !== 'facts')

/** Answers the session's open question with its first option and goes on to the next one. */
async function answer(page) {
  await page.locator('.opts .opt').first().click()
  await page.getByRole('button', { name: 'Sure', exact: true }).click()
  await expect(page.locator('.verdict')).toBeVisible()
  await page.getByRole('button', { name: /^(Next|End session)$/ }).click()
}

test('Back and Forward move through course, lesson and practice, and never leave the app', async ({ page }) => {
  test.slow()
  await openCourse(page)
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}$`))
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await page.locator('.tabs').getByRole('button', { name: new RegExp(LESSON.subject) }).click()
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/learn/${LESSON.subject}$`))
  await page.locator('.lesson-link', { hasText: LESSON.topic }).click()
  await expect(lessonHeading(page)).toBeVisible()
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/lesson/${LESSON.key}$`))
  await expect(page).toHaveTitle(`${LESSON.topic} · ${course.title} · Lernwerk`)
  // The new view's heading takes the focus (for screen readers).
  await expect(lessonHeading(page)).toBeFocused()
  await page.getByRole('button', { name: /^Mini check/ }).click()
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/session/lesson/${LESSON.key}$`))
  const first = await page.locator('.opts').innerText()
  await expect(page.locator('.opts .opt').first()).toBeVisible()

  // Nothing answered yet: Back leaves the round without a question.
  page.on('dialog', (d) => { throw new Error(`unexpected dialog: ${d.message()}`) })
  await page.goBack()
  await expect(lessonHeading(page)).toBeVisible()
  await page.goBack()
  await expect(page.locator('.tabs button.on')).toContainText(LESSON.subject)
  await page.goBack()
  await expect(startHeading(page)).toBeVisible()
  await page.goBack()
  await expect(page.getByRole('heading', { name: 'Hello! What are you learning today?' })).toBeVisible()
  expect(new URL(page.url()).origin).toBe('http://127.0.0.1:4173')

  await page.goForward()
  await expect(startHeading(page)).toBeVisible()
  await page.goForward()
  await page.goForward()
  await expect(lessonHeading(page)).toBeVisible()
  await page.goForward()
  // The round comes back with the same questions (kept in its history entry).
  await expect(page).toHaveURL(/\/session\/lesson\//)
  await expect(page.locator('.opts .opt').first()).toBeVisible()
  expect(await page.locator('.opts').innerText()).toBe(first)
})

test('a reload keeps the view, and the scroll position comes back on Back', async ({ page }) => {
  test.slow()
  await openCourse(page)
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await page.locator('.tabs').getByRole('button', { name: new RegExp(LESSON.subject) }).click()
  await page.locator('.lesson-link', { hasText: LESSON.topic }).click()
  await expect(lessonHeading(page)).toBeVisible()
  await page.reload()
  await expect(lessonHeading(page)).toBeVisible()
  await expect(page).toHaveTitle(`${LESSON.topic} · ${course.title} · Lernwerk`)
  // Scroll down to the end of the lesson, open the next one, come back: the same place, not the top.
  const next = page.getByRole('button', { name: 'Next lesson →' })
  await next.scrollIntoViewIfNeeded()
  const y = await page.evaluate(() => window.scrollY)
  expect(y).toBeGreaterThan(500)
  await next.click()
  await expect(lessonHeading(page)).toHaveCount(0)
  expect(await page.evaluate(() => window.scrollY)).toBe(0)
  await page.goBack()
  await expect(lessonHeading(page)).toBeVisible()
  await expect.poll(() => page.evaluate(() => window.scrollY)).toBe(y)
  // Back again: the subject's lesson list after the reload, then the start page.
  await page.goBack()
  await expect(page.locator('.tabs button.on')).toContainText(LESSON.subject)
})

test('a link straight to a lesson opens it for a guest; an unknown one falls back', async ({ page }) => {
  await page.goto(`/#/c/${course.id}/lesson/${LESSON.key}`)
  await expect(lessonHeading(page)).toBeVisible()
  await expect(page.getByText('You are learning as a guest')).toHaveCount(0)
  await expect(page.locator('.profile-name')).toHaveText('Guest')
  // Its way back leads to its subject's lessons (in place: there is no entry before it).
  await page.getByRole('button', { name: `← ${LESSON.subject}` }).click()
  await expect(page.locator('.tabs button.on')).toContainText(LESSON.subject)
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/learn/${LESSON.subject}$`))

  await page.goto(`/#/c/${course.id}/lesson/NOPE`)
  await expect(startHeading(page)).toBeVisible()
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}$`))
  await page.goto('/#/c/no-such-course/progress')
  await expect(page.getByText('This link leads to a course that is not available here.')).toBeVisible()
  await expect(page.getByRole('button', { name: new RegExp(course.title) })).toBeVisible()
  // A simulation's link shows its start card: no clock runs before the person starts it.
  await page.goto(`/#/c/${course.id}/exam/${encodeURIComponent(exam.name)}`)
  await expect(page.getByRole('heading', { level: 1, name: exam.name })).toBeVisible()
  await expect(page.locator('.clock')).toHaveCount(0)
  await page.getByRole('button', { name: 'Start the simulation' }).click()
  await expect(page.locator('.navgrid button')).toHaveCount(exam.count)
})

test('Back from a round with answers asks first; staying keeps the round', async ({ page }) => {
  await openCourse(page)
  await page.locator('.subjects .subject').filter({ hasText: 'Mathematik' }).click()
  await answer(page)
  await expect(page.getByText(/^Question 2 of \d+$/)).toBeVisible()
  const asked = []
  page.once('dialog', (d) => { asked.push(d.message()); d.dismiss() })
  await page.goBack()
  await expect.poll(() => asked.length).toBe(1)
  expect(asked[0]).toContain('Leave this round?')
  await expect(page.getByText(/^Question 2 of \d+$/)).toBeVisible()
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/session/subject/Mathematik$`))
  page.once('dialog', (d) => d.accept())
  await page.goBack()
  await expect(startHeading(page)).toBeVisible()
  // The answer given stays stored.
  await page.locator('.tabsbar').getByRole('button', { name: 'Progress' }).click()
  await expect(page.locator('.kpis > div:first-child > b')).toHaveText('1')
})

test('a simulation left by Back ends: Forward shows its start card, not the clock again', async ({ page }) => {
  await openCourse(page)
  await page.locator('section', { has: page.getByRole('heading', { name: 'Exam simulation' }) }).getByRole('button', { name: new RegExp(exam.name) }).first().click()
  await expect(page.locator('.clock')).toBeVisible()
  page.once('dialog', (d) => { expect(d.message()).toContain('Leave the simulation?'); d.dismiss() })
  await page.goBack()
  await expect(page.locator('.clock')).toBeVisible()
  await expect(page).toHaveURL(/\/exam\//)
  page.once('dialog', (d) => d.accept())
  await page.goBack()
  await expect(startHeading(page)).toBeVisible()
  await page.goForward()
  await expect(page.getByRole('button', { name: 'Start the simulation' })).toBeVisible()
  await expect(page.locator('.clock')).toHaveCount(0)
})

test('a result replaces its simulation in the history and survives a reload', async ({ page }) => {
  page.on('dialog', (d) => d.accept())
  await openCourse(page)
  await page.locator('section', { has: page.getByRole('heading', { name: 'Exam simulation' }) }).getByRole('button', { name: new RegExp(exam.name) }).first().click()
  await page.locator('.opts .opt').first().click()
  await page.getByRole('button', { name: 'Hand in' }).click()
  await expect(page.getByRole('heading', { name: 'Result of the simulation' })).toBeVisible()
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/result$`))
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Result of the simulation' })).toBeVisible()
  await expect(page.locator('.review li')).toHaveCount(exam.count)
  await page.goBack()
  await expect(startHeading(page)).toBeVisible()
})
