// The mascot's decisions, kept free of React and the DOM so the server's test runner can check them:
// which line an answer or a visit earns, and whether a line may be shown at all (the rate limit).

/** How much Mito says, chosen in the settings. */
export const TALK = ['quiet', 'normal', 'chatty']

/**
 * The kind of every event, which decides when it may be shown:
 * tap (the learner tapped Mito) and milestone always; reaction (to the learner's own action) unless
 * quiet; spontaneous (greetings, a lesson opened, waking up) only through the rate limit.
 */
export const KIND = {
  click: 'tap', tickle: 'tap', tip: 'tap', spin: 'tap',
  goal: 'milestone', dayStreak: 'milestone', best: 'milestone', streak5: 'milestone', streak10: 'milestone',
  right: 'reaction', wrong: 'reaction', sureWrong: 'reaction', slow: 'reaction', streak: 'reaction', fast: 'reaction',
  comfort: 'reaction', firstSubject: 'reaction', finished: 'reaction', roundOver: 'reaction', read: 'reaction', video: 'reaction',
  welcome: 'spontaneous', morning: 'spontaneous', day: 'spontaneous', evening: 'spontaneous', night: 'spontaneous',
  back: 'spontaneous', learn: 'spontaneous', wake: 'spontaneous',
}

/** Events that also set off the confetti. */
export const CELEBRATE = new Set(['goal', 'dayStreak', 'best', 'streak10'])

/** Least time between two spontaneous lines, per talk level. */
export const GAP = { quiet: Infinity, normal: 4 * 60_000, chatty: 60_000 }
/** A spontaneous line never replaces a bubble younger than this. */
export const SETTLE = 8_000

/** Day streaks that are celebrated. */
export const DAY_MILESTONES = [3, 7, 14, 30, 50, 100, 200, 365]

/**
 * Whether an event may be shown now, and the gate's next memory.
 * memo: { any, spontaneous } – the times of the last line and of the last spontaneous one.
 * busy: a question is being answered or the learner is typing.
 */
export function gate(memo, event, level, now, busy) {
  const kind = KIND[event] || 'reaction'
  let ok
  if (kind === 'tap' || kind === 'milestone') ok = true
  else if (kind === 'reaction') ok = level !== 'quiet'
  else ok = level !== 'quiet' && !busy && now - (memo.spontaneous ?? -Infinity) >= GAP[level] && now - (memo.any ?? -Infinity) >= SETTLE
  if (!ok) return { ok, memo }
  return { ok, memo: { any: now, spontaneous: kind === 'spontaneous' ? now : memo.spontaneous } }
}

/**
 * Picks a line, avoiding the ones shown last for this event. recent: indices shown before, newest last.
 * Returns the index; rand is Math.random or a stub.
 */
export function pickIndex(count, recent = [], rand = Math.random) {
  if (count <= 0) return -1
  const keep = Math.min(recent.length, Math.floor(count / 2))
  const avoid = new Set(keep ? recent.slice(-keep) : [])
  const free = [...Array(count).keys()].filter((i) => !avoid.has(i))
  return free[Math.min(free.length - 1, Math.floor(rand() * free.length))]
}

/** The event for a run of correct answers, or null: 3, 6, 9 … streak, 5 streak5, 10, 20 … streak10. */
export function streakEvent(run) {
  if (run > 0 && run % 10 === 0) return 'streak10'
  if (run === 5) return 'streak5'
  if (run > 0 && run % 3 === 0) return 'streak'
  return null
}

/**
 * Mito's reaction to one answer in a practice session.
 * a: { ok, conf, secs, target, run (correct in a row, this one included), misses (wrong in a row,
 * this one included), firstInSubject (no earlier answer in the question's subject) }.
 */
export function answerEvent(a) {
  if (!a.ok && a.misses > 0 && a.misses % 3 === 0) return { event: 'comfort', mood: 'think' }
  if (a.ok) {
    const s = streakEvent(a.run)
    if (s) return { event: s, mood: 'party' }
  }
  if (a.firstInSubject) return { event: 'firstSubject', mood: a.ok ? 'happy' : 'think' }
  if (a.ok && a.conf !== 'guess' && a.target > 0 && a.secs < a.target * 0.3) return { event: 'fast', mood: 'party' }
  if (a.ok) return { event: 'right', mood: 'happy' }
  return { event: a.conf === 'sure' ? 'sureWrong' : 'wrong', mood: 'oops' }
}

/** Part of the day for a greeting: night (23–5 h), morning (until 11 h), day (until 18 h), evening. */
export const partOfDay = (hour) => (hour >= 23 || hour < 5 ? 'night' : hour < 11 ? 'morning' : hour < 18 ? 'day' : 'evening')

/**
 * The greeting for opening the course, or null when the learner was already greeted today.
 * today: day number (store.today); seen: the day of the last greeting; days: answers per day.
 */
export function greetingEvent({ hour, today, seen, days }) {
  if (seen === today) return null
  const part = partOfDay(hour)
  if (part === 'night') return 'night'
  const before = Object.keys(days || {}).map(Number).filter((d) => d < today && days[d] > 0)
  if (!before.length) return 'welcome'
  if (today - Math.max(...before) >= 3) return 'back'
  return part
}

/** Whether `count` answers today beat every earlier day (of at least `floor` answers) by exactly one. */
export function isPersonalBest(days, today, floor = 10) {
  const earlier = Object.entries(days || {}).filter(([d]) => Number(d) !== today).map(([, n]) => n)
  const top = earlier.length ? Math.max(...earlier) : 0
  return top >= floor && (days?.[today] || 0) === top + 1
}

/** The corner Mito is dropped in: left or right half of the screen. */
export const sideOf = (x, width) => (x < width / 2 ? 'left' : 'right')
