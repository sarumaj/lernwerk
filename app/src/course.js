import data from './data.json'

// An offline file the server made for one person (GET /api/offline) carries the protected courses
// they may see as data, with their name and the date (shown in the app). The bundle itself holds
// the public courses alone.
const extra = (() => {
  try { return JSON.parse(globalThis.document?.getElementById('lernwerk-extra')?.textContent || 'null') } catch { return null }
})()
export const OFFLINE = extra ? { name: String(extra.exportedFor || ''), at: String(extra.exportedAt || '') } : null

export const COURSES = [...data.courses, ...(Array.isArray(extra?.courses) ? extra.courses : [])]

/**
 * The course that is currently open. Only one course is active at a time and the course view is
 * rebuilt on every switch (key = course id), so a shared object is enough and no context is needed.
 */
export const K = {}

export function setCourse(course) {
  Object.assign(K, {
    course,
    CAT: course.catalog,
    QUESTIONS: course.questions,
    PASSAGES: course.passages || {},
    LESSONS: course.lessons,
    SOURCES: course.sources,
    PRIMARY: course.sources.find((s) => s.primary) || course.sources[0],
    SUBJECTS: course.subjects.map((s) => s.name),
    // Background reading beyond the exam: lessons only, no questions.
    BACKGROUND: course.subjects.filter((s) => s.background).map((s) => s.name),
    ICON: Object.fromEntries(course.subjects.map((s) => [s.name, s.icon])),
    COLOR: Object.fromEntries(course.subjects.map((s) => [s.name, s.color])),
    // Learning path: topics in the subject order of course.json, within a subject in catalog order.
    PATH: course.subjects.flatMap((s) => Object.keys(course.catalog).filter((k) => course.catalog[k].subject === s.name)),
    EXAMS: course.exams,
    SHEETS: course.sheets,
    TESTDAY: course.testDay || [],
    FACTS: course.facts || null,
  })
}

/** Inline style that exposes the subject colour as the CSS variable --f. */
export const subjectStyle = (subject) => ({ '--f': K.COLOR[subject] })

export const subjectOf = (q) => K.CAT[q.cat].subject

/** Exam format a subject belongs to (first match), used for pacing. */
export const examOf = (subject) => K.EXAMS.find((e) => e.subjects.includes(subject)) || K.EXAMS[0]

/** Target time in seconds for one question, derived from the exam format of its subject. */
export const targetSecs = (q) => {
  const exam = examOf(subjectOf(q))
  return (exam.minutes * 60) / exam.count
}
