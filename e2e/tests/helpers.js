// Shared steps of the browser tests. The course data is read from content/, so the tests follow
// the course instead of hard-coding its exam formats.
import { readFileSync } from 'node:fs'
import { expect } from '@playwright/test'

/** The shared secret of the header-mode server (playwright.config.js): the forward-auth proxy's. */
export const PROXY_SECRET = 'e2e-proxy-secret-0123456789abcdefghij'

/** The build's single file (dist/app/offline.html): the offline copy, which the server does not serve. */
export const offlineFile = () => readFileSync(new URL('../../dist/app/offline.html', import.meta.url), 'utf8')

export const course = JSON.parse(readFileSync(new URL('../../content/courses/tmsnat/course.json', import.meta.url), 'utf8'))

/** Accepts every confirm() (hand in with open questions, abort, reset). */
export const acceptDialogs = (page) => page.on('dialog', (dialog) => dialog.accept())

/** Opens the course from the course list and waits for its start page. */
export async function openCourse(page) {
  await page.goto('/')
  await page.getByRole('button', { name: new RegExp(course.title) }).click()
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
}

/** The start page's card with the exam formats and the test day. */
export const simulations = (page) => page.locator('section', { has: page.getByRole('heading', { name: 'Exam simulation' }) })

/** Answers the visible exam question with its first option. */
export const answerFirstOption = (page) => page.locator('.opts .opt').first().click()

/** The text of the file a click downloads. */
export async function saved(page, click) {
  const [download] = await Promise.all([page.waitForEvent('download'), click()])
  const chunks = []
  for await (const chunk of await download.createReadStream()) chunks.push(chunk)
  return Buffer.concat(chunks).toString('utf8')
}

/** Switches the interface language in the header's account panel ('EN', 'DE') and closes it. */
export async function chooseLanguage(page, code) {
  await page.locator('.account-toggle').click()
  await page.locator('.account-panel').getByRole('button', { name: code, exact: true }).click()
  await page.keyboard.press('Escape')
  await expect(page.locator('.account-panel')).toHaveCount(0)
}
