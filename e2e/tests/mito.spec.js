// Mito, the mascot: greetings, subject tips, taps, the talk setting, moving it, falling asleep,
// streak confetti and reduced motion. Math.random is pinned to 0, so every pick is the first line
// of its list (and the blitz shows only true statements); the clock is set where the time matters.
import { test, expect } from '@playwright/test'
import { course, openCourse } from './helpers.js'

const bubble = (page) => page.locator('.mascot .bubble')
const mito = (page) => page.getByRole('button', { name: /^Mito, the mascot/ })

// The hours below are Berlin time, whatever the machine's zone.
test.use({ timezoneId: 'Europe/Berlin' })
const at = (iso) => new Date(`${iso}+01:00`)

test.beforeEach(async ({ page }) => {
  await page.addInitScript(() => { Math.random = () => 0 })
})

test('Mito greets once a day, at night with a sleep note, and offers subject tips on a tap', async ({ page }) => {
  await page.clock.install({ time: at('2026-12-29T23:30:00') })
  await openCourse(page)
  await expect(bubble(page)).toHaveText('It is late. Sleep helps your brain store what you learned today. I will still be here tomorrow.')
  await expect(page.locator('.mascot .bubble-live')).toHaveAttribute('role', 'status')
  // Reopened the same night: no second greeting. The next morning: a morning greeting.
  await page.reload()  // the course stays open
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
  await page.clock.runFor(3000)
  await expect(bubble(page)).toHaveCount(0)
  await page.clock.setSystemTime(at('2026-12-30T09:00:00'))
  await page.reload()  // the course stays open
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
  await expect(bubble(page)).toHaveText(/^Hi, I am Mito!/)
  // In the lessons of the first subject a tap brings one of its tips.
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  const first = course.subjects[0]
  await mito(page).click()
  await expect(bubble(page)).toHaveText(`${first.icon} ${first.tips[0]}`)
  // The line does not take the focus (it stays on Mito, which was clicked); Escape hides it.
  expect(await page.evaluate(() => !!document.activeElement?.closest('.bubble-live'))).toBe(false)
  await page.keyboard.press('Escape')
  await expect(bubble(page)).toHaveCount(0)
})

test('a first visit is welcomed, a hover winks, a double tap spins, four taps tickle', async ({ page }) => {
  await page.clock.install({ time: at('2026-12-29T10:00:00') })
  await openCourse(page)
  await expect(bubble(page)).toHaveText(/^Hi, I am Mito!/)
  await page.mouse.move(5, 5)
  await mito(page).hover()
  await expect(page.locator('.mascot .m-eyes .m-lid')).toHaveCount(1)
  await mito(page).dblclick()
  await expect(page.locator('.mascot-spin')).toBeVisible()
  await expect(bubble(page)).toHaveText('Wheee! I spin like ATP synthase.')
  await page.clock.runFor(1600)
  for (let i = 0; i < 4; i++) await mito(page).click()
  await expect(bubble(page)).toHaveText('Hehe, that tickles my outer membrane!')
})

test('talk level and corner are settings: quiet answers only taps, both are kept', async ({ page }) => {
  await openCourse(page)
  await page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  await page.getByRole('button', { name: 'Quietly', exact: true }).click()
  await page.getByRole('button', { name: 'Bottom left', exact: true }).click()
  await expect(page.locator('.mascot')).toHaveClass(/mascot-left/)
  await page.reload()  // the course stays open
  await expect(page.getByRole('button', { name: 'Start daily session' }).first()).toBeVisible()
  await page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  await expect(page.getByRole('button', { name: 'Quietly', exact: true })).toHaveClass(/on/)
  await expect(page.locator('.mascot')).toHaveClass(/mascot-left/)
  // Quiet: an answer gets no line, a tap does.
  await page.locator('.tabsbar').getByRole('button', { name: 'Today' }).click()
  await page.getByRole('button', { name: 'Start daily session' }).first().click()
  await page.locator('.opts .opt').first().click()
  await page.getByRole('button', { name: 'Unsure', exact: true }).click()
  await expect(page.getByRole('heading', { name: 'Worked solution' })).toBeVisible()
  await page.waitForTimeout(500)
  await expect(bubble(page)).toHaveCount(0)
  await mito(page).click()
  await expect(bubble(page)).toBeVisible()
  // Normal again: the next answer gets a reaction (the first answer in its subject, or right/wrong).
  await page.getByRole('button', { name: 'Quit' }).click()
  await page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  await page.getByRole('button', { name: 'Normally', exact: true }).click()
  await page.locator('.tabsbar').getByRole('button', { name: 'Today' }).click()
  await page.getByRole('button', { name: 'Start daily session' }).first().click()
  await page.locator('.opts .opt').first().click()
  await page.getByRole('button', { name: 'Unsure', exact: true }).click()
  await expect(bubble(page)).toHaveText(/^(Your first question in|It happens\.|Clean!)/)
})

test('dragging Mito moves it to the other bottom corner', async ({ page }) => {
  await openCourse(page)
  const box = await mito(page).boundingBox()
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2)
  await page.mouse.down()
  await page.mouse.move(box.x - 200, box.y, { steps: 5 })
  await page.mouse.move(40, box.y, { steps: 5 })
  await page.mouse.up()
  await expect(page.locator('.mascot')).toHaveClass(/mascot-left/)
  expect(JSON.parse(await page.evaluate(() => localStorage.getItem('lernwerk:mito'))).side).toBe('left')
  // The drag was no tap; the next tap is.
  await expect(bubble(page)).not.toHaveText(/^I am Mito/)
  await mito(page).click()
  await expect(bubble(page)).toHaveText(/^I am Mito, the power plant/)
})

test('Mito falls asleep when the page is idle and wakes up on activity', async ({ page }) => {
  await page.clock.install({ time: at('2026-12-29T10:00:00') })
  await openCourse(page)
  await page.clock.runFor(130_000)
  await expect(page.locator('.mascot-sleep')).toBeVisible()
  await expect(page.locator('.mascot .m-z')).toBeVisible()
  await page.mouse.move(200, 200)
  await page.mouse.move(220, 240)
  await expect(page.locator('.mascot-sleep')).toHaveCount(0)
})

/** Answers ten true statements of the blitz in a row (Math.random pinned: all are true). */
async function tenInARow(page, check) {
  await page.getByRole('button', { name: /True\/false blitz/ }).click()
  const yes = page.getByRole('button', { name: 'True', exact: true }), next = page.getByRole('button', { name: 'Next', exact: true })
  for (let i = 1; i <= 10; i++) {
    await yes.click()
    if (i === 5) await check()
    if (i < 10) await next.click()
  }
}

test('ten in a row in the blitz set off confetti', async ({ page }) => {
  await openCourse(page)
  await tenInARow(page, () => expect(bubble(page)).toHaveText('Five in a row! A whole handful.'))
  await expect(bubble(page)).toHaveText('10 in a row! That is real progress.')
  await expect(page.locator('.mascot .confetti i')).toHaveCount(14)
  await expect(page.locator('.mascot .confetti')).toBeAttached()
})

test('with reduced motion the confetti stays hidden and Mito does not move', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await page.clock.install({ time: at('2026-12-29T10:00:00') })
  await openCourse(page)
  // Time stands still from here, so the confetti cannot time out before it is checked.
  await page.clock.pauseAt(at('2026-12-29T10:01:00'))
  await tenInARow(page, () => {})
  await expect(page.locator('.mascot .confetti')).toBeAttached()
  await expect(page.locator('.mascot .confetti')).toBeHidden()
  expect(await page.locator('.mascot .m-all').evaluate((el) => getComputedStyle(el).animationName)).toBe('none')
  // No wink on hover either.
  await page.mouse.move(5, 5)
  await mito(page).hover()
  await expect(page.locator('.mascot .m-eyes .m-lid')).toHaveCount(0)
})
