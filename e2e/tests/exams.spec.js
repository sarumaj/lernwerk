// Every exam format of course.json, the fact-learning drill, and a complete test day. Timed phases
// are skipped with Playwright's clock instead of waiting.
import { readdirSync, readFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { test, expect } from '@playwright/test'
import { acceptDialogs, answerFirstOption, course, openCourse, simulations } from './helpers.js'

const QUESTIONS = fileURLToPath(new URL('../../content/courses/tmsnat/questions/', import.meta.url))

test.beforeEach(async ({ page }) => { acceptDialogs(page) })

/** Starts a simulation from the start page and returns the number of questions it drew. */
async function startExam(page, exam) {
  await simulations(page).getByRole('button', { name: exam.name }).click()
  const head = page.getByText(/^Question 1 of \d+ · \d+ open$/)
  await expect(head).toBeVisible()
  return Number((await head.textContent()).match(/of (\d+)/)[1])
}

for (const exam of course.exams.filter((e) => e.kind !== 'facts')) {
  // A grouped exam takes whole passages: at least its count, at most one passage more.
  const most = exam.kind === 'grouped' ? exam.count + 5 : exam.count
  test(`exam format "${exam.name}" draws ${exam.count === most ? exam.count : `${exam.count} to ${most}`} questions and is evaluated`, async ({ page }) => {
    await openCourse(page)
    const n = await startExam(page, exam)
    expect(n).toBeGreaterThanOrEqual(exam.count)
    expect(n).toBeLessThanOrEqual(most)
    await expect(page.locator('.navgrid button')).toHaveCount(n)
    if (exam.kind === 'grouped') await expect(page.locator('.passage')).toBeVisible()
    await answerFirstOption(page)
    await page.getByRole('button', { name: 'Flag', exact: true }).click()
    await expect(page.locator('.navgrid button.flag')).toHaveCount(1)
    await page.getByRole('button', { name: 'Hand in' }).click()      // the confirm() about open questions is accepted
    await expect(page.getByRole('heading', { name: 'Result of the simulation' })).toBeVisible()
    // One question answered: at most one correct, all others unanswered.
    await expect(page.getByText(new RegExp(`^[01] of ${n} correct`))).toBeVisible()
    await expect(page.locator('.review li')).toHaveCount(n)
    await expect(page.locator('.review .dot.skip')).toHaveCount(n - 1)
  })
}

// The reading passages of the course and their question counts, from the question files.
const passageSizes = (() => {
  const titles = new Map(), sizes = new Map()
  for (const file of readdirSync(QUESTIONS, { recursive: true }).filter((f) => f.endsWith('.txt'))) {
    for (const line of readFileSync(join(QUESTIONS, file), 'utf8').split('\n')) {
      const block = line.match(/^@(\S+) (.+)$/), ref = line.match(/^P (\S+)$/)
      if (block) titles.set(block[1], block[2])
      if (ref) sizes.set(ref[1], (sizes.get(ref[1]) || 0) + 1)
    }
  }
  return new Map([...sizes].map(([id, n]) => [titles.get(id), n]))
})()

test('the Text simulation takes whole passages only, with time for every question', async ({ page }) => {
  const exam = course.exams.find((e) => e.kind === 'grouped')
  const longest = Math.max(...passageSizes.values())
  expect(longest).toBeGreaterThan(5)   // the case under test: passages of six exist
  await openCourse(page)
  // Draw until one simulation holds a passage of more than five questions (each draw has one with
  // about 61 %); every draw is checked on the way. The simulation's link opens its start card.
  let six = false
  for (let draw = 0; draw < 16 && !six; draw++) {
    await page.goto(`/#/c/${course.id}/exam/${encodeURIComponent(exam.name)}`)
    await page.getByRole('button', { name: 'Start the simulation' }).click()
    const head = page.getByText(/^Question 1 of \d+ · \d+ open$/)
    await expect(head).toBeVisible()
    const n = Number((await head.textContent()).match(/of (\d+)/)[1])
    // The clock starts with the exam's time per question for each question drawn.
    const secs = Math.round((exam.minutes * 60 * n) / exam.count)
    const [mm, ss] = (await page.locator('.run-head .clock').textContent()).split(':').map(Number)
    expect(mm * 60 + ss).toBeGreaterThan(secs - 10)
    expect(mm * 60 + ss).toBeLessThanOrEqual(secs)
    const drawn = new Map()
    for (let i = 0; i < n; i++) {
      await page.locator('.navgrid button').nth(i).click()
      await expect(page.locator('.navgrid button').nth(i)).toHaveClass(/cur/)
      const title = (await page.locator('.passage h3').textContent()).trim()
      drawn.set(title, (drawn.get(title) || 0) + 1)
    }
    for (const [title, count] of drawn) expect(count, title).toBe(passageSizes.get(title))
    expect([...drawn.values()].reduce((a, b) => a + b, 0)).toBe(n)
    six = [...drawn.values()].some((count) => count > 5)
    await page.getByRole('button', { name: 'Hand in' }).click()
    await expect(page.getByRole('heading', { name: 'Result of the simulation' })).toBeVisible()
  }
  expect(six, 'no draw of 16 held a passage of six').toBe(true)
})

test('an exam is handed in by itself when its time is up', async ({ page }) => {
  const exam = course.exams.at(-1)
  await page.clock.install()
  await openCourse(page)
  await simulations(page).getByRole('button', { name: exam.name }).click()
  await answerFirstOption(page)
  await page.clock.fastForward(exam.minutes * 60_000)
  await expect(page.getByRole('heading', { name: 'Result of the simulation' })).toBeVisible()
  await expect(page.getByText(`Time used: ${String(exam.minutes).padStart(2, '0')}:00`)).toBeVisible()
})

test('the fact-learning drill shows the patients, then asks about them', async ({ page }) => {
  const exam = course.exams.find((e) => e.kind === 'facts')
  await openCourse(page)
  await page.getByRole('button', { name: /Fact learning/ }).first().click()
  // The planned count by default, the old TMS's 15 as the easier choice.
  await expect(page.getByRole('button', { name: `${course.facts.cases} patients` })).toHaveClass(/on/)
  await page.getByRole('button', { name: '15 patients' }).click()
  await page.getByRole('button', { name: 'Start memorising' }).click()
  await expect(page.locator('.facts-table tr:not(.gap)')).toHaveCount(15)
  await page.getByRole('button', { name: 'I am done, start the questions' }).click()
  await expect(page.locator('.navgrid button')).toHaveCount(exam.count)
  for (let i = 0; i < exam.count; i++) {
    await answerFirstOption(page)
    if (i < exam.count - 1) await page.getByRole('button', { name: 'Next', exact: true }).click()
  }
  await expect(page.getByText(`· 0 open`)).toBeVisible()
  await page.getByRole('button', { name: 'Hand in' }).click()
  await expect(page.getByRole('heading', { name: 'Result of the simulation' })).toBeVisible()
})

test('a complete test day runs every step in order, with the break, and is evaluated', async ({ page }) => {
  test.setTimeout(180_000)
  await page.clock.install()
  await openCourse(page)
  await simulations(page).getByRole('button', { name: 'Full test day under exam conditions' }).click()
  await expect(page.getByRole('heading', { name: 'Test day under exam conditions' })).toBeVisible()
  await page.getByRole('button', { name: /^Start test day \(at least \d+ h \d+ min\)$/ }).click()
  const groups = []
  let drawn = 0
  for (const step of course.testDay) {
    if (step.break) {
      await expect(page.getByRole('heading', { name: 'Break' })).toBeVisible()
      // The countdown is set when the break's timer starts; skipping time before that would not end it.
      await expect(page.locator('.break-clock')).toHaveText(`${step.break}:00`)
      await page.clock.fastForward(step.break * 60_000)
    } else if (step.memorize) {
      await expect(page.locator('.facts-table')).toBeVisible()
      await page.clock.fastForward(course.facts.minutes * 60_000)
    } else {
      const exam = course.exams.find((e) => e.name === step.exam)
      groups.push(exam.name)
      await expect(page.locator('.chip.dark')).toHaveText(exam.name)
      const n = await page.locator('.navgrid button').count()
      if (exam.kind === 'grouped') expect(n).toBeGreaterThanOrEqual(exam.count)
      else expect(n).toBe(exam.count)
      drawn += n
      await answerFirstOption(page)
      await page.getByRole('button', { name: 'Hand in' }).click()
    }
  }
  await expect(page.getByRole('heading', { name: 'Evaluation of the test day' })).toBeVisible()
  const rows = page.locator('.testday-table tbody tr')
  await expect(rows).toHaveCount(groups.length)
  for (const [n, name] of groups.entries()) await expect(rows.nth(n).locator('td').first()).toContainText(name)
  // The total is the sum of the groups, each with one answered question at most correct.
  let correct = 0, total = 0
  for (const cell of await rows.locator('td:nth-child(2)').allTextContents()) {
    const [c, n] = cell.split(' / ').map(Number)
    expect(c).toBeLessThanOrEqual(1)
    correct += c; total += n
  }
  expect(total).toBe(drawn)
  await expect(page.getByText(new RegExp(`^${correct} of ${total} correct`))).toBeVisible()
})

test('a question in the "Aussagen I–III" format shows its three numbered statements', async ({ page }) => {
  const exam = course.exams.find((e) => e.subjects.includes('Medizinisch-naturwissenschaftliches Grundverständnis'))
  await openCourse(page)
  await simulations(page).getByRole('button', { name: exam.name }).click()
  // Most of the pool is in this format; walk the exam until one is on screen.
  for (let n = 1; n < exam.count && !(await page.locator('.claims').count()); n++) await page.locator('.navgrid button').nth(n).click()
  await expect(page.locator('.claims li')).toHaveCount(3)
  await expect(page.locator('.claims li b')).toHaveText(['I', 'II', 'III'])
  await expect(page.locator('.opts .opt').filter({ hasText: /^[A-E](nur |I, II und III|keine der drei)/ })).toHaveCount(5)
})
