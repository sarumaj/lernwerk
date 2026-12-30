// The optional background music (Music.jsx, server/music.mjs): hidden without the server's list,
// nothing fetched or played before a click, paused in the test day with a note, and the credits.
// The audio element is replaced by a recorder: no sound, and CI's checkout has the LFS pointers only.
import { readFileSync } from 'node:fs'
import { test, expect } from '@playwright/test'
import { openCourse, simulations } from './helpers.js'

const tracks = JSON.parse(readFileSync(new URL('../../content/music/tracks.json', import.meta.url), 'utf8')).tracks

test.beforeEach(async ({ page }) => {
  await page.addInitScript(() => {
    window.played = []
    window.paused = 0
    // A recorder in place of playback: paused follows the calls, nothing is loaded or heard.
    Object.defineProperty(HTMLMediaElement.prototype, 'paused', { get() { return this.fakePaused ?? true }, configurable: true })
    HTMLMediaElement.prototype.play = function () { window.played.push(this.src); this.fakePaused = false; return Promise.resolve() }
    HTMLMediaElement.prototype.pause = function () { window.paused++; this.fakePaused = true }
  })
})

/** Records the requests for audio files. */
const audioRequests = (page) => {
  const seen = []
  page.on('request', (r) => { if (/\/music\/[^/]+\.(webm|m4a)(\?|$)/.test(r.url())) seen.push(r.url()) })
  return seen
}

const toLearn = (page) => page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
const musicButton = (page) => page.getByRole('button', { name: 'Background music' })

test('without the server\'s track list the music control is not shown', async ({ page }) => {
  await page.route('**/music/tracks.json', (route) => route.fulfill({ status: 404 }))
  await openCourse(page)
  await toLearn(page)
  await expect(page.getByRole('heading').first()).toBeVisible()
  await expect(musicButton(page)).toHaveCount(0)
  await page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  await expect(page.getByRole('heading', { name: 'Settings' })).toBeVisible()
  await expect(page.getByRole('button', { name: 'Music credits' })).toHaveCount(0)
})

test('music starts only after a click, in lessons, and nothing is fetched before', async ({ page }) => {
  const requests = audioRequests(page)
  await openCourse(page)
  await expect(musicButton(page)).toHaveCount(0)          // the start page: no music
  await toLearn(page)
  await musicButton(page).click()
  await expect(page.getByRole('button', { name: /Play music/ })).toBeVisible()
  expect(await page.evaluate(() => window.played.length)).toBe(0)
  expect(requests).toEqual([])
  await page.getByRole('button', { name: /Play music/ }).click()
  await expect(page.getByRole('button', { name: /Pause music/ })).toBeVisible()
  const played = await page.evaluate(() => window.played)
  expect(played).toHaveLength(1)
  expect(played[0]).toMatch(/\/music\/[a-z0-9-]+\.(webm|m4a)\?v=[0-9a-f]{12}$/)
  await expect(page.getByText(/^Now playing: /)).toBeVisible()
  await page.getByRole('button', { name: 'Next track' }).click()
  expect(await page.evaluate(() => window.played.length)).toBe(2)
  // Escape closes the panel and gives the focus back to the button.
  await page.keyboard.press('Escape')
  await expect(page.getByRole('button', { name: /Pause music/ })).toHaveCount(0)
  await expect(musicButton(page)).toBeFocused()
  // After a reload the music does not start by itself.
  await page.reload()                                       // the app reopens the course
  await toLearn(page)
  await expect(musicButton(page)).toBeVisible()
  expect(await page.evaluate(() => window.played.length)).toBe(0)
})

test('the test day pauses the music and says why', async ({ page }) => {
  await openCourse(page)
  await toLearn(page)
  await musicButton(page).click()
  await page.getByRole('button', { name: /Play music/ }).click()
  await page.locator('.tabsbar').getByRole('button', { name: 'Today' }).click()
  await simulations(page).getByRole('button', { name: 'Full test day under exam conditions' }).click()
  await expect(page.getByRole('heading', { name: 'Test day under exam conditions' })).toBeVisible()
  await expect(page.getByText('Music paused: the real test is silent.')).toBeVisible()
  await expect(musicButton(page)).toHaveCount(0)
  expect(await page.evaluate(() => window.paused)).toBeGreaterThan(0)
  expect(await page.evaluate(() => window.played.length)).toBe(1)
})

test('Settings lists every track in the music credits with its licence', async ({ page }) => {
  await openCourse(page)
  await page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
  await page.getByRole('button', { name: 'Music credits' }).click()
  await expect(page.getByRole('heading', { name: 'Music credits' })).toBeVisible()
  await expect(page.locator('.music-credits li')).toHaveCount(tracks.length)
  const first = page.locator('.music-credits li').first()
  await expect(first).toContainText(tracks[0].title)
  await expect(first.getByRole('link', { name: tracks[0].license })).toHaveAttribute('href', tracks[0].licenseUrl)
  await expect(first.getByRole('link', { name: tracks[0].source })).toHaveAttribute('href', tracks[0].url)
  await page.getByRole('button', { name: '← Back' }).click()
  await expect(page.getByRole('heading', { name: 'Settings' })).toBeVisible()
})
