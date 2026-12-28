import { shuffle } from './store.js'

/**
 * Fact learning: builds a fresh set of fictitious patients from the word lists in course.json (facts)
 * and the recall questions about them. As in the test, patients come in age groups of three whose
 * surnames sound alike and whose occupations are related, which is what makes them easy to mix up.
 *
 * cfg: { topic, ages[], nameSets[][], jobSets[][], traits[], diagnoses[], ask{...} }
 */
export function generatePatients(cfg) {
  const names = shuffle(cfg.nameSets), jobs = shuffle(cfg.jobSets), traits = shuffle(cfg.traits), diagnoses = shuffle(cfg.diagnoses)
  return cfg.ages.flatMap((age, g) => {
    const groupNames = shuffle(names[g]).slice(0, 3), groupJobs = shuffle(jobs[g]).slice(0, 3)
    return groupNames.map((name, i) => ({ name, age, job: groupJobs[i], trait: traits[g * 3 + i], diagnosis: diagnoses[g * 3 + i] }))
  })
}

// Which attribute is given and which is asked; the question texts live in cfg.ask under "<given>-<asked>".
const PAIRS = [['diagnosis', 'job'], ['name', 'diagnosis'], ['job', 'age'], ['trait', 'name'], ['diagnosis', 'trait'], ['name', 'job'], ['job', 'diagnosis'], ['trait', 'diagnosis'], ['diagnosis', 'age'], ['name', 'trait']]

/** Multiple-choice questions about the patients, in the shape of ordinary course questions. */
export function factQuestions(cfg, patients, count) {
  const order = shuffle(patients), questions = []
  for (let n = 0; n < count; n++) {
    const p = order[n % order.length], [given, asked] = PAIRS[n % PAIRS.length]
    const others = [...new Set(patients.map((x) => x[asked]).filter((v) => v !== p[asked]))]
    const opts = shuffle([p[asked], ...shuffle(others).slice(0, 4)])
    questions.push({
      id: `facts-${n}`, generated: true, cat: cfg.topic,
      q: cfg.ask[`${given}-${asked}`].replace('{x}', p[given]),
      opts, a: opts.indexOf(p[asked]), why: [],
      sol: `${p.name}, ${p.age}, ${p.job}, ${p.trait}, ${p.diagnosis}`,
    })
  }
  return shuffle(questions)
}
