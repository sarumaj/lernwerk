// The content search (app/src/search.js, Search.jsx): in the browser, also for a guest; umlauts
// either way; results grouped and marked; a result opens its place, and Back returns to the
// results with the words kept in the URL; the keyboard: "/", arrows, Enter, Escape.
import { test, expect } from '@playwright/test'
import { course, openCourse } from './helpers.js'

const field = (page) => page.getByRole('combobox', { name: 'Search the courses' })
const options = (page) => page.getByRole('listbox', { name: 'Search results' }).getByRole('option')

test('"Kombinatorik" finds its lesson and section; a result opens the section, Back returns to the results', async ({ page }) => {
  await openCourse(page)
  await field(page).fill('Kombinatorik')
  await expect(page).toHaveURL(/#\/search\/Kombinatorik$/)
  await expect(page.getByRole('status').filter({ hasText: /results for “Kombinatorik”/ })).toBeVisible()
  await expect(page.getByRole('heading', { name: /^Lessons/ })).toBeVisible()
  const lesson = options(page).filter({ hasText: 'Wahrscheinlichkeit, Kombinatorik, Statistik' }).first()
  await expect(lesson.locator('mark').first()).toHaveText('Kombinatorik')
  const section = options(page).filter({ has: page.locator('strong', { hasText: /^Kombinatorik$/ }) }).first()
  await section.click()
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/lesson/M4/s\\d+$`))
  const heading = page.locator('h2.section-title.found')
  await expect(heading).toContainText('Kombinatorik')
  await expect(heading).toBeInViewport()
  await page.goBack()
  await expect(page).toHaveURL(/#\/search\/Kombinatorik$/)
  await expect(field(page)).toHaveValue('Kombinatorik')
  await expect(options(page).first()).toBeVisible()
  // Back once more leaves the search in one step (typing replaced the entry in place).
  await page.goBack()
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
})

test('"Fakultaet" finds the term "Fakultät"; the keyboard opens it; an English loanword is found too', async ({ page }) => {
  await openCourse(page)
  await page.keyboard.press('/')
  await expect(field(page)).toBeFocused()
  await page.keyboard.type('Fakultaet')
  await expect(page.getByRole('heading', { name: /^Terms/ })).toBeVisible()
  const term = options(page).filter({ hasText: 'Fakultät n!' }).first()
  await expect(term.locator('mark').first()).toHaveText('Fakultät')
  await expect(field(page)).toBeFocused()
  // The terms come before questions: the first option is the term.
  await page.keyboard.press('ArrowDown')
  await expect(options(page).first()).toHaveAttribute('aria-selected', 'true')
  await expect(field(page)).toHaveAttribute('aria-activedescendant', await options(page).first().getAttribute('id'))
  await page.keyboard.press('Enter')
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/lesson/M4/t\\d+$`))
  await expect(page.locator('dl.terms .found')).toContainText('Fakultät')
  await page.goBack()
  await expect(field(page)).toHaveValue('Fakultaet')
  // Escape empties the field; another word.
  await field(page).focus()
  await page.keyboard.press('Escape')
  await expect(field(page)).toHaveValue('')
  await expect(page).toHaveURL(/#\/search$/)
  await field(page).fill('crossing over')
  await expect(options(page).first()).toContainText('Crossing-over')
})

test('a question result shows the question with its solution; a link to a search works for a guest', async ({ page }) => {
  await page.goto('/#/search/Spezifit%C3%A4t%20Test')
  await expect(page.getByRole('heading', { level: 1, name: 'Search' })).toBeVisible()
  await expect(page).toHaveTitle('Spezifität Test · Search · Lernwerk')
  await expect(page.getByRole('heading', { name: /^Questions/ })).toBeVisible()
  const question = page.locator('.search-group', { has: page.getByRole('heading', { name: /^Questions/ }) }).getByRole('option').first()
  await question.click()
  await expect(page).toHaveURL(new RegExp(`#/c/${course.id}/question/`))
  await expect(page.getByRole('heading', { level: 1, name: 'Question with solution' })).toBeVisible()
  await expect(page.locator('.opts .opt.right')).toHaveCount(1)
  await expect(page.getByRole('heading', { name: 'Worked solution' })).toBeVisible()
  await page.goBack()
  await expect(field(page)).toHaveValue('Spezifität Test')
  // Nothing found: said so, in the live region.
  await field(page).fill('xyzzyqq')
  await expect(page.getByRole('status').filter({ hasText: 'Nothing found for “xyzzyqq”' })).toBeVisible()
})

test('the German interface searches too', async ({ page }) => {
  await openCourse(page)
  await page.getByRole('button', { name: 'DE', exact: true }).click()
  await page.getByRole('combobox', { name: 'Kurse durchsuchen' }).fill('Mitose')
  await expect(page.getByRole('status').filter({ hasText: /Treffer für „Mitose“/ })).toBeVisible()
  await expect(page.locator('.search-hit mark').first()).toHaveText(/^Mitose/i)
})
