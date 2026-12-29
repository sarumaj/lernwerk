import { shuffle } from './store.js'

const escape = (text) => String(text).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`)

/**
 * Fact learning: builds a fresh set of fictitious patients from the word lists in course.json (facts)
 * and the recall questions about them. As in the test, patients come in age groups whose surnames
 * sound alike and whose occupations are related, which is what makes them easy to mix up; the
 * occupation's form tells the gender (cfg.female: suffix of the female forms), and some diagnoses
 * occur twice, so a diagnosis alone does not always name one person.
 *
 * cfg: { topic, cases, ages[], nameSets[][], jobSets[][], female, repeatedDiagnoses, traits[], diagnoses[], ask{...} }
 * cases: number of patients (a multiple of the number of age groups), or the `cases` argument.
 */
export function generatePatients(cfg, cases = cfg.cases) {
  const perGroup = Math.max(1, Math.round(cases / cfg.ages.length))
  const names = shuffle(cfg.nameSets), jobs = shuffle(cfg.jobSets), traits = shuffle(cfg.traits)
  const total = perGroup * cfg.ages.length
  // Some diagnoses twice (in different age groups): the distinct ones first, then repeats of a few of them.
  const repeats = Math.min(cfg.repeatedDiagnoses || 0, Math.floor(total / 2))
  const distinct = shuffle(cfg.diagnoses).slice(0, total - repeats)
  const diagnoses = spread([...distinct, ...distinct.slice(0, repeats)], perGroup)
  const female = cfg.female ? new RegExp(`${cfg.female}$`) : null
  return cfg.ages.flatMap((age, g) => {
    const groupNames = shuffle(names[g % names.length]).slice(0, perGroup), groupJobs = shuffle(jobs[g % jobs.length]).slice(0, perGroup)
    return groupNames.map((name, i) => ({
      name, age, job: groupJobs[i], gender: female ? (female.test(groupJobs[i]) ? 'f' : 'm') : null,
      trait: traits[(g * perGroup + i) % traits.length], diagnosis: diagnoses[g * perGroup + i],
    }))
  })
}

/** Orders a list with repeats so that equal values do not land in the same group of `size`. */
function spread(values, size) {
  for (let attempt = 0; attempt < 50; attempt++) {
    const order = shuffle(values)
    const clash = order.some((v, i) => order.indexOf(v) !== i && Math.floor(order.indexOf(v) / size) === Math.floor(i / size))
    if (!clash) return order
  }
  return values                 // distinct values first, repeats last: never two in one group while repeats < size·(groups − 1)
}

// Which attribute is given and which is asked; the question texts live in cfg.ask under "<given>-<asked>".
// "person" is age group and gender together ("die Frau von ca. 35 Jahren"), asked only where it is unique.
const PAIRS = [['diagnosis', 'job'], ['name', 'diagnosis'], ['job', 'age'], ['trait', 'name'], ['person', 'diagnosis'], ['diagnosis', 'trait'],
  ['name', 'job'], ['job', 'diagnosis'], ['trait', 'diagnosis'], ['diagnosis', 'age'], ['name', 'trait'], ['person', 'trait']]

const given = (cfg, p, attr) => (attr === 'person' ? `${cfg.genders?.[p.gender] || ''} ${p.age}`.trim() : p[attr])

/** Multiple-choice questions about the patients, in the shape of ordinary course questions. */
export function factQuestions(cfg, patients, count) {
  const pairs = PAIRS.filter(([g, a]) => cfg.ask[`${g}-${a}`] && (g !== 'person' || patients.every((p) => p.gender)))
  const order = shuffle(patients), questions = [], asked = new Set()
  for (let n = 0; questions.length < count && n < count * pairs.length; n++) {
    // Pair and person rotate; a pair no person fits (e.g. no unique "person") passes to the next.
    const [g, want] = pairs[n % pairs.length]
    const fits = (p) => {
      const x = given(cfg, p, g)
      if (asked.has(`${g}:${x}:${want}`)) return false                    // the same question twice
      // The given value must name exactly one person, or the question has two right answers.
      return patients.filter((o) => given(cfg, o, g) === x).length === 1 && new Set(patients.map((o) => o[want]).filter((v) => v !== p[want])).size >= 4
    }
    const start = questions.length % order.length
    const p = [...order.slice(start), ...order.slice(0, start)].find(fits)
    if (!p) continue
    asked.add(`${g}:${given(cfg, p, g)}:${want}`)
    const others = [...new Set(patients.map((o) => o[want]).filter((v) => v !== p[want]))]
    const opts = shuffle([p[want], ...shuffle(others).slice(0, 4)])
    // Question fields are HTML (Rich, as rendered by the content build), so the generated text is escaped.
    questions.push({
      id: `facts-${questions.length}`, generated: true, cat: cfg.topic,
      q: escape(cfg.ask[`${g}-${want}`].replace('{x}', given(cfg, p, g))),
      opts: opts.map(escape), a: opts.indexOf(p[want]), why: [],
      sol: escape(`${p.name}, ${p.age}, ${p.job}, ${p.trait}, ${p.diagnosis}`),
    })
  }
  return shuffle(questions)
}
