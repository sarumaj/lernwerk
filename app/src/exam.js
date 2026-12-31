/**
 * Draws the questions of one exam format from course.json. Pure (no course singleton, no
 * browser), so the server's test runner can test it.
 *
 * Default kind: subjects in proportion to the pool, shuffled. Kind "grouped": whole reading
 * passages in random order, their questions kept together and in file order. A passage is never
 * cut: passages are added until the exam has at least exam.count questions, so the last one may
 * take it past the count (20 nominal, 20–23 with the course's passages of five and six). The
 * exam's time follows the questions drawn (exam.minutes / exam.count per question, App.jsx).
 *
 * exam.formatShare ({"i-iii": 0.6}) caps the questions of an answer format (a question's
 * `format`, from its `Y format:<x>` label) at floor(share × count), so a simulation keeps the mix
 * of the real test however the pool grows; for a grouped exam the count is the questions drawn
 * once they pass exam.count (floor(share × max(count, drawn))). Grouped exams skip a passage that
 * would exceed a cap. Only when the pool cannot fill the exam otherwise are capped questions (or
 * passages) added after all; the content build checks that the course's pools never need that.
 */
export function drawExam(exam, pool, subjectOf, shuffle) {
  const n = Math.min(exam.count, pool.length)
  const shares = exam.formatShare || {}
  const capOf = (f, total) => Math.floor(shares[f] * Math.max(n, total) + 1e-9)
  const used = {}
  const out = []
  const fits = (qs) => qs.every((q) => !(q.format in shares)) ||
    Object.keys(shares).every((f) => (used[f] || 0) + qs.filter((q) => q.format === f).length <= capOf(f, out.length + qs.length))
  const take = (qs, out) => {
    for (const q of qs) if (q.format in shares) used[q.format] = (used[q.format] || 0) + 1
    out.push(...qs)
  }
  if (exam.kind === 'grouped') {
    // A passage that mixes formats can make one random order fail where another fits: a few tries.
    // The last one takes the order of the content build's check (fewest capped questions first, file
    // order among equals), so a pool the build accepts is always filled within the caps.
    const ids = [...new Set(pool.map((q) => q.passage))]
    const capped = (id) => pool.filter((q) => q.passage === id && q.format in shares).length
    const LAST = 20
    for (let attempt = 0; ; attempt++) {
      out.length = 0
      for (const f in used) delete used[f]
      const order = attempt < LAST ? shuffle(ids) : [...ids].sort((a, b) => capped(a) - capped(b))
      const passages = order.map((id) => pool.filter((q) => q.passage === id))
      const skipped = []
      for (const qs of passages) {
        if (out.length >= n) break
        if (fits(qs)) take(qs, out)
        else skipped.push(qs)
      }
      if (out.length >= n || attempt >= LAST) {
        for (const qs of skipped) if (out.length < n) out.push(...qs)
        return out
      }
    }
  }
  const subjects = [...new Set(exam.subjects)]
  const quota = Object.fromEntries(subjects.map((s) => [s, Math.round((pool.filter((q) => subjectOf(q) === s).length / pool.length) * n)]))
  for (const s of subjects) {
    let left = quota[s]
    for (const q of shuffle(pool.filter((x) => subjectOf(x) === s))) {
      if (left <= 0 || out.length >= n) break
      if (fits([q])) { take([q], out); left-- }
    }
  }
  const rest = shuffle(pool.filter((q) => !out.includes(q)))
  for (const q of rest) if (out.length < n && fits([q])) take([q], out)
  for (const q of rest) if (out.length < n && !out.includes(q)) out.push(q)
  return shuffle(out)
}
