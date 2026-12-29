// Every exam format of course.json, the fact-learning drill, and a complete test day. Timed phases
// are skipped with Playwright's clock instead of waiting.
import { test, expect } from '@playwright/test'
import { acceptDialogs, answerFirstOption, course, openCourse, simulations } from './helpers.js'

test.beforeEach(async ({ page }) => { acceptDialogs(page) })

for (const exam of course.exams.filter((e) => e.kind !== 'facts')) {
  test(`exam format "${exam.name}" draws ${exam.count} questions and is evaluated`, async ({ page }) => {
    await openCourse(page)
    await simulations(page).getByRole('button', { name: exam.name }).click()
    await expect(page.getByText(`Question 1 of ${exam.count} · ${exam.count} open`)).toBeVisible()
    await expect(page.locator('.navgrid button')).toHaveCount(exam.count)
    if (exam.kind === 'grouped') await expect(page.locator('.passage')).toBeVisible()
    await answerFirstOption(page)
    await page.getByRole('button', { name: 'Flag', exact: true }).click()
    await expect(page.locator('.navgrid button.flag')).toHaveCount(1)
    await page.getByRole('button', { name: 'Hand in' }).click()      // the confirm() about open questions is accepted
    await expect(page.getByRole('heading', { name: 'Result of the simulation' })).toBeVisible()
    // One question answered: at most one correct, all others unanswered.
    await expect(page.getByText(new RegExp(`^[01] of ${exam.count} correct`))).toBeVisible()
    await expect(page.locator('.review li')).toHaveCount(exam.count)
    await expect(page.locator('.review .dot.skip')).toHaveCount(exam.count - 1)
  })
}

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
  await page.getByRole('button', { name: /^Start test day/ }).click()
  const groups = []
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
      await expect(page.locator('.navgrid button')).toHaveCount(exam.count)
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
  expect(total).toBe(course.testDay.filter((s) => s.exam).reduce((sum, s) => sum + course.exams.find((e) => e.name === s.exam).count, 0))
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
