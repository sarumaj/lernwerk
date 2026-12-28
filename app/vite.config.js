import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { viteSingleFile } from 'vite-plugin-singlefile'
// Eine einzige HTML-Datei als Ergebnis: läuft per Doppelklick (file://) und auf jedem statischen Host.
export default defineConfig({ plugins: [react(), viteSingleFile()], build: { outDir: '../dist/app' , emptyOutDir: true } })
