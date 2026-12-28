// Nur Quellen, die bei der Recherche (Stand 28.12.2026) auffindbar waren. kosten: frei | konto | bezahlt.
export const QUELLEN = [
  { titel: 'Geplante Zusammensetzung des TMSnat', wer: 'TMS-Koordinationsstelle (tms-info.org)', url: 'https://www.tms-info.org/wp-content/uploads/geplante-TMSnat-Aufgaben.pdf', kosten: 'frei', fuer: 'Struktur', text: 'Offizielle Tabelle aller Aufgabengruppen mit Aufgabenzahl und Zeit.' },
  { titel: 'Beispielaufgaben zur Vorbereitung (ITB-Broschüre)', wer: 'ITB Consulting / tms-info.org', url: 'https://www.tms-info.org/wp-content/uploads/informationsbroschuere_tms.pdf', kosten: 'frei', fuer: 'MedNat, Quanti, Text, Diagramme, Fakten', text: 'Originalnahe Aufgaben zu den aus dem TMS übernommenen Gruppen.' },
  { titel: 'viaMINT: HAM-Nat-Altfragen und Lernmodule', wer: 'HAW Hamburg', url: 'https://viamint.haw-hamburg.de', kosten: 'konto', fuer: 'NaWi, Mathematik', text: 'Echte Altfragen unter „Auswahltests“; kostenloses Konto nötig.' },
  { titel: 'Themenkatalog HAM-Nat', wer: 'Auswahltestzentrale', url: 'https://www.auswahltestzentrale.de/medicine2026F/dokuments/Themenkatalog_HAM_Nat_2024_Herbst_20240612.pdf', kosten: 'frei', fuer: 'NaWi-Stoffabgrenzung', text: 'Grundlage der Themenabdeckung in diesem Trainer.' },
  { titel: 'TMSnat-Übungstest (online)', wer: 'Profiling Institut', url: 'https://www.profiling-institut.de/medizinertest/', kosten: 'frei', fuer: 'alle Gruppen', text: 'Übungsrunden und komplette Simulation im Browser, ohne Anmeldung.' },
  { titel: 'Übungsaufgaben Naturwissenschaften (PDF)', wer: 'Profiling Institut', url: 'https://www.profiling-institut.de/wp-content/uploads/tmsnat/tmsnat-uebungsaufgaben-1-naturwissenschaften.pdf', kosten: 'frei', fuer: 'NaWi', text: 'Kurzes Aufgabenset zum Drucken, eher Einstiegsniveau.' },
  { titel: 'TMSnat-Probetest auf Papier (PDF)', wer: 'Profiling Institut', url: 'https://www.profiling-institut.de/wp-content/uploads/tmsnat/tmsnat-probetest-papier.pdf', kosten: 'frei', fuer: 'alle Gruppen', text: 'Kompakter Probetest zum Ausdrucken.' },
]
// Wohin zum Nachlernen, je Fach.
export const NACHLERNEN = {
  Biologie: QUELLEN[2], Chemie: QUELLEN[2], Physik: QUELLEN[2], Mathematik: QUELLEN[2],
}
