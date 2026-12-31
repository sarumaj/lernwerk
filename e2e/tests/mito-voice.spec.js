// Mito's voice (mitoAudio.js, mitoLines.js, server/voice.mjs): off by default; switched on, a tap
// plays the line's own file (the interface's language; a tip in the course's), the server has that
// file, the mouth moves while it plays and one line stops the one before; a file that fails falls
// back to the browser's speech; the old sound setting carries over; nothing in a timed test.
// Playback is a stand-in (no sound; CI's checkout has the LFS pointers only): play() records the
// element's file and fires playing, then ended once the test says so.
import { readFileSync } from 'node:fs'
import { test, expect } from '@playwright/test'
import { spokenText, voiceFile } from '../../app/src/mitoLines.js'
import { course, openCourse, simulations } from './helpers.js'

const voices = JSON.parse(readFileSync(new URL('../../content/voice/voices.json', import.meta.url), 'utf8'))
const mito = (page) => page.getByRole('button', { name: /^Mito, the mascot/ })
const bubble = (page) => page.locator('.mascot .bubble')
const toMore = (page) => page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
const played = (page) => page.evaluate(() => window.played)
const fileFor = (lang, text) => `/voice/${voiceFile(lang, spokenText(text), voices)}.webm`

test.beforeEach(async ({ page }) => {
  await page.addInitScript(() => {
    Math.random = () => 0
    window.played = []
    window.paused = 0
    window.spoken = []
    window.failVoice = false
    window.cancelled = 0
    const playing = new WeakSet()
    Object.defineProperty(HTMLMediaElement.prototype, 'paused', { get() { return !playing.has(this) } })
    // The element only keeps its src: a real load of CI's LFS pointer would fail and fall back.
    const srcs = new WeakMap()
    Object.defineProperty(HTMLMediaElement.prototype, 'src', { get() { return srcs.get(this) ?? '' }, set(v) { srcs.set(this, new URL(v, location.href).href) } })
    HTMLMediaElement.prototype.load = function () {}
    HTMLMediaElement.prototype.play = function () {
      window.played.push(new URL(this.src).pathname)
      // A file that fails: browsers fire error and refuse play(), both.
      if (window.failVoice) { setTimeout(() => this.dispatchEvent(new Event('error'))); return Promise.reject(new DOMException('no source', 'NotSupportedError')) }
      playing.add(this)
      setTimeout(() => this.dispatchEvent(new Event('playing')))
      window.finish = () => { playing.delete(this); this.dispatchEvent(new Event('ended')) }
      return Promise.resolve()
    }
    HTMLMediaElement.prototype.pause = function () { window.paused++; playing.delete(this) }
    // The browser's speech never starts here: the line stays queued until it is cancelled.
    window.speechSynthesis.speak = (u) => { window.spoken.push({ text: u.text, lang: u.lang }) }
    window.speechSynthesis.cancel = () => { window.cancelled++ }
  })
})

test('off by default; on, a tap plays its own file, the mouth moves, a tip speaks in the course\'s language', async ({ page }) => {
  const errors = []
  page.on('pageerror', (e) => errors.push(e.message))
  await openCourse(page)
  await mito(page).click()
  await expect(bubble(page)).toBeVisible()
  expect(await played(page)).toEqual([])
  await toMore(page)
  await expect(page.getByRole('button', { name: 'Voice off', exact: true })).toHaveAttribute('aria-pressed', 'true')
  await page.getByRole('button', { name: 'Voice on', exact: true }).click()
  expect(JSON.parse(await page.evaluate(() => localStorage.getItem('lernwerk:mito'))).voice).toBe('on')
  await expect(page.getByLabel('Volume')).toBeVisible()
  await page.waitForTimeout(1600)       // past the double-tap window
  await mito(page).click()
  const text = await bubble(page).textContent()
  await expect.poll(() => played(page)).toEqual([fileFor('en', text)])
  await expect(page.locator('.mascot .m-mouth.m-talk')).toBeVisible()
  // The server has that file.
  const file = await page.request.get(fileFor('en', text))
  expect(file.status()).toBe(200)
  expect(file.headers()['content-type']).toBe('audio/webm')
  expect(file.headers()['cache-control']).toContain('immutable')
  // A new line stops the one still playing.
  await page.waitForTimeout(1600)
  await mito(page).click()
  await expect.poll(async () => (await played(page)).length).toBe(2)
  expect(await page.evaluate(() => window.paused)).toBeGreaterThan(0)
  await page.evaluate(() => window.finish())
  await expect(page.locator('.mascot .m-mouth.m-talk')).toHaveCount(0)
  // A tip in the lessons: the course's language and voice, without the subject's icon.
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await page.waitForTimeout(1600)
  await mito(page).click()
  const first = course.subjects[0]
  await expect(bubble(page)).toHaveText(`${first.icon} ${first.tips[0]}`)
  await expect.poll(async () => (await played(page)).at(-1)).toBe(fileFor(course.lang, first.tips[0]))
  expect(await page.evaluate(() => window.spoken)).toEqual([])
  expect(errors).toEqual([])
})

test('a file that fails falls back to the browser\'s speech; the old sound setting carries over', async ({ page }) => {
  await page.addInitScript(() => {
    if (!localStorage.getItem('lernwerk:mito')) localStorage.setItem('lernwerk:mito', JSON.stringify({ sound: 'on' }))
    window.failVoice = true
  })
  await openCourse(page)
  await mito(page).click()
  const text = await bubble(page).textContent()
  await expect.poll(() => page.evaluate(() => window.spoken)).toEqual([{ text: spokenText(text), lang: 'en-US' }])
  await page.waitForTimeout(300)
  expect(await page.evaluate(() => window.spoken.length), 'spoken once, though both error and play() failed').toBe(1)
  // Escape hides the bubble and cancels the line still queued in the browser.
  const before = await page.evaluate(() => window.cancelled)
  await page.keyboard.press('Escape')
  expect(await page.evaluate(() => window.cancelled)).toBeGreaterThan(before)
  await toMore(page)
  await expect(page.getByRole('button', { name: 'Voice on', exact: true })).toHaveAttribute('aria-pressed', 'true')
})

test('nothing is spoken in a timed test', async ({ page }) => {
  await openCourse(page)
  await toMore(page)
  await page.getByRole('button', { name: 'Voice on', exact: true }).click()
  await page.locator('.tabsbar').getByRole('button', { name: 'Today' }).click()
  await simulations(page).getByRole('button', { name: 'Full test day under exam conditions' }).click()
  await expect(mito(page)).toHaveCount(0)
  await page.mouse.click(10, 10)
  await page.waitForTimeout(500)
  expect(await played(page)).toEqual([])
  expect(await page.evaluate(() => window.spoken)).toEqual([])
})
