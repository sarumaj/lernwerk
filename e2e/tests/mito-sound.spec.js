// Mito's sounds (mitoAudio.js, mitoSound.js, mitoVoice.js): off by default, switched on in the
// settings and kept, then a tap makes sound in the browser's own AudioContext (its oscillators
// counted) without an error; off again, silent; nothing in a timed exam; one context shared with
// the generated lo-fi. And a listening sample, rendered offline in Chromium: it must be neither
// silent nor too loud; with MITO_SAMPLE=<file.wav> it is written for listening.
import { readFileSync, writeFileSync } from 'node:fs'
import { test, expect } from '@playwright/test'
import { openCourse, simulations } from './helpers.js'

const mito = (page) => page.getByRole('button', { name: /^Mito, the mascot/ })
const toMore = (page) => page.locator('.tabsbar').getByRole('button', { name: 'More' }).click()
const oscillators = (page) => page.evaluate(() => window.oscillators)

test.beforeEach(async ({ page }) => {
  await page.addInitScript(() => {
    Math.random = () => 0
    window.oscillators = 0
    window.contexts = []
    const create = BaseAudioContext.prototype.createOscillator
    BaseAudioContext.prototype.createOscillator = function () { window.oscillators++; return create.call(this) }
    const Real = window.AudioContext
    window.AudioContext = class extends Real { constructor(...args) { super(...args); window.contexts.push(this) } }
  })
})

test('Mito\'s sounds are off by default; on, a tap sounds and the choice is kept; off, silence', async ({ page }) => {
  const errors = []
  page.on('pageerror', (e) => errors.push(e.message))
  await openCourse(page)
  await mito(page).click()
  await expect(page.locator('.mascot .bubble')).toBeVisible()
  expect(await oscillators(page)).toBe(0)
  expect(await page.evaluate(() => window.contexts.length)).toBe(0)
  await toMore(page)
  await expect(page.getByRole('button', { name: 'Sounds off', exact: true })).toHaveAttribute('aria-pressed', 'true')
  await page.getByRole('button', { name: 'Sounds on', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Sounds on', exact: true })).toHaveAttribute('aria-pressed', 'true')
  expect(JSON.parse(await page.evaluate(() => localStorage.getItem('lernwerk:mito'))).sound).toBe('on')
  // A tap: a pop and a babble, in a context that runs while Mito speaks and rests after.
  await mito(page).click()
  await expect.poll(() => oscillators(page)).toBeGreaterThan(4)
  await expect.poll(() => page.evaluate(() => window.contexts.map((c) => c.state))).toEqual(['suspended'])
  // Four taps tickle (a giggle), a double tap spins (a whoosh): no errors.
  for (let i = 0; i < 4; i++) await mito(page).click()
  await expect(page.locator('.mascot .bubble')).toHaveText('Hehe, that tickles my outer membrane!')
  await page.waitForTimeout(1600)
  await mito(page).dblclick()
  await expect(page.locator('.mascot-spin')).toBeVisible()
  // Kept across a reload, where nothing is made before the learner's first action; a tap there
  // needs no switch again.
  await page.reload()
  await expect(page.getByRole('button', { name: 'Sounds on', exact: true })).toHaveAttribute('aria-pressed', 'true')
  expect(await page.evaluate(() => window.contexts.length)).toBe(0)
  await mito(page).click()
  await expect.poll(() => oscillators(page)).toBeGreaterThan(4)
  // Off: a tap is silent.
  await page.getByRole('button', { name: 'Sounds off', exact: true }).click()
  const before = await oscillators(page)
  await page.waitForTimeout(1600)
  await mito(page).click()
  await expect(page.locator('.mascot .bubble')).toBeVisible()
  await page.waitForTimeout(300)
  expect(await oscillators(page)).toBe(before)
  expect(errors).toEqual([])
})

test('no sound in a timed exam; with the lo-fi playing Mito shares its one context', async ({ page }) => {
  await page.route('**/music/tracks.json', (route) => route.fulfill({ status: 404 }))
  await openCourse(page)
  await toMore(page)
  await page.getByRole('button', { name: 'Sounds on', exact: true }).click()
  // The lo-fi plays in the lessons; a tap on Mito sounds in the same context.
  await page.locator('.tabsbar').getByRole('button', { name: 'Learn' }).click()
  await page.getByRole('button', { name: 'Background music' }).click()
  await page.getByRole('button', { name: /Play music/ }).click()
  await expect.poll(() => page.evaluate(() => window.contexts.map((c) => c.state))).toEqual(['running'])
  await page.keyboard.press('Escape')
  await mito(page).click()
  await expect(page.locator('.mascot .bubble')).toBeVisible()
  expect(await page.evaluate(() => window.contexts.length)).toBe(1)
  // A timed simulation: Mito is hidden, the music paused, and nothing new sounds.
  await page.locator('.tabsbar').getByRole('button', { name: 'Today' }).click()
  await simulations(page).getByRole('button', { name: 'Full test day under exam conditions' }).click()
  await expect(page.getByText('Music paused: the real test is silent.')).toBeVisible()
  await expect(mito(page)).toHaveCount(0)
  await expect.poll(() => page.evaluate(() => window.contexts.map((c) => c.state)), { timeout: 5000 }).toEqual(['suspended'])
  const before = await oscillators(page)
  await page.mouse.click(10, 10)
  await page.waitForTimeout(500)
  expect(await oscillators(page)).toBe(before)
})

test('on a touch screen the first tap on Mito already sounds', async ({ browser }) => {
  const context = await browser.newContext({ hasTouch: true, isMobile: true, viewport: { width: 412, height: 860 } })
  const page = await context.newPage()
  await page.addInitScript(() => {
    localStorage.setItem('lernwerk:mito', JSON.stringify({ sound: 'on' }))
    window.oscillators = 0
    const create = BaseAudioContext.prototype.createOscillator
    BaseAudioContext.prototype.createOscillator = function () { window.oscillators++; return create.call(this) }
  })
  await openCourse(page)
  expect(await oscillators(page)).toBe(0)
  await mito(page).tap()
  await expect.poll(() => oscillators(page)).toBeGreaterThan(4)
  await context.close()
})

// Lines of every mood and every effect, as in the app (English and German).
const SAMPLE = [
  ['welcome', 'Hi, I am Mito! I will keep you company while you study.'],
  ['click', 'I am Mito, the power plant of your cell. You study, I deliver the ATP.'],
  ['tip', 'Tipp: Bei Diagrammen zuerst die Achsen lesen, dann die Kurve.'],
  ['right', 'Clean!'],
  ['wrong', 'It happens. Read the explanation and it will stick.'],
  ['comfort', 'Dreimal daneben am Stück. Das kennt jeder.'],
  ['streak10', '10 in a row! That is real progress.'],
  ['tickle', 'Hihi, das kitzelt an der Außenmembran!'],
  ['spin', 'Wheee! I spin like ATP synthase.'],
  ['night', 'It is late. Sleep helps your brain store what you learned today.'],
  ['wake', 'Huh? I was just regenerating some NAD⁺.'],
  ['goal', 'Daily goal reached! That earns an extra portion of ATP.'],
]

test('a listening sample renders offline, audible and not too loud', async ({ page }) => {
  // The modules straight from app/src, on an origin of their own (no bundle needed).
  await page.route('http://mito.test/**', (route) => {
    const name = new URL(route.request().url()).pathname.slice(1)
    if (name === '') return route.fulfill({ contentType: 'text/html', body: '<!doctype html><title>Mito</title>' })
    route.fulfill({ contentType: 'text/javascript', body: readFileSync(new URL(`../../app/src/${name}`, import.meta.url)) })
  })
  await page.goto('http://mito.test/')
  const result = await page.evaluate(async (lines) => {
    const { soundPlan } = await import('/mitoVoice.js')
    const { createMitoSound } = await import('/mitoSound.js')
    const rate = 44100, seconds = 40
    const ctx = new OfflineAudioContext(1, rate * seconds, rate)
    const sound = createMitoSound(ctx)
    let t = 0.3
    for (const [event, text] of lines) {
      const plan = soundPlan(event, text)
      let end = plan.fx ? sound.fx(plan.fx, t) : t
      if (plan.voice.notes.length) end = Math.max(end, sound.speak(plan.voice, t + plan.voiceAt))
      t = end + 0.8
    }
    const data = (await ctx.startRendering()).getChannelData(0)
    let peak = 0, sum = 0
    for (const x of data) { peak = Math.max(peak, Math.abs(x)); sum += x * x }
    // 16-bit PCM WAV, base64.
    const n = Math.min(data.length, Math.ceil((t + 0.2) * rate))
    const buf = new DataView(new ArrayBuffer(44 + n * 2))
    const text = (at, s) => [...s].forEach((c, i) => buf.setUint8(at + i, c.charCodeAt(0)))
    text(0, 'RIFF'); buf.setUint32(4, 36 + n * 2, true); text(8, 'WAVEfmt '); buf.setUint32(16, 16, true)
    buf.setUint16(20, 1, true); buf.setUint16(22, 1, true); buf.setUint32(24, rate, true); buf.setUint32(28, rate * 2, true)
    buf.setUint16(32, 2, true); buf.setUint16(34, 16, true); text(36, 'data'); buf.setUint32(40, n * 2, true)
    for (let i = 0; i < n; i++) buf.setInt16(44 + i * 2, Math.max(-1, Math.min(1, data[i])) * 32767, true)
    let bin = ''
    const bytes = new Uint8Array(buf.buffer)
    for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000))
    return { peak, rms: Math.sqrt(sum / n), used: t, wav: btoa(bin) }
  }, SAMPLE)
  if (process.env.MITO_SAMPLE) writeFileSync(process.env.MITO_SAMPLE, Buffer.from(result.wav, 'base64'))
  expect(result.used).toBeLessThan(40)
  expect(result.peak).toBeGreaterThan(0.05)
  expect(result.peak).toBeLessThan(0.9)
  expect(result.rms).toBeGreaterThan(0.005)
})
