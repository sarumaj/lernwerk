import data from './data.json'

export const KURSE = data.kurse

/**
 * Der gerade geöffnete Kurs. Es ist immer nur ein Kurs aktiv; die Kursansicht wird beim Wechsel
 * neu aufgebaut (key = Kurs-ID), deshalb genügt ein gemeinsames Objekt statt eines Kontexts.
 */
export const K = {}

export function setKurs(kurs) {
  Object.assign(K, {
    kurs,
    KAT: kurs.katalog,
    FRAGEN: kurs.fragen,
    LERNEN: kurs.lernen,
    QUELLEN: kurs.quellen,
    NACHLERNEN: kurs.quellen.find((q) => q.nachlernen) || kurs.quellen[0],
    FAECHER: kurs.faecher.map((f) => f.name),
    ICON: Object.fromEntries(kurs.faecher.map((f) => [f.name, f.icon])),
    FARBE: Object.fromEntries(kurs.faecher.map((f) => [f.name, f.farbe])),
    // Lernpfad: Themen in der Reihenfolge der Fächer aus kurs.json, innerhalb des Fachs wie im Katalog.
    PFAD: kurs.faecher.flatMap((f) => Object.keys(kurs.katalog).filter((k) => kurs.katalog[k].fach === f.name)),
    EXAMS: kurs.pruefungen,
    ZETTEL: kurs.zettel,
    TESTTAG: kurs.testtag || [],
  })
}
/** Inline-Style, der die Fachfarbe als CSS-Variable --f setzt. */
export const css = (fach) => ({ '--f': K.FARBE[fach] })

/** Richtzeit in Sekunden für eine Aufgabe, aus dem Prüfungsformat ihres Fachs. */
export const soll = (q) => {
  const ex = K.EXAMS.find((e) => e.faecher.includes(K.KAT[q.cat].fach)) || K.EXAMS[0]
  return (ex.minuten * 60) / ex.anzahl
}
