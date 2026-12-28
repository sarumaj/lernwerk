# Alles neu bauen: Aufgaben prüfen, App und PDF erzeugen.
all: content app pdf
content:
	python3 scripts/build_content.py
app: content
	cd app && npm install --no-audit --no-fund && npx vite build
pdf: content
	python3 scripts/build_pdf.py tmsnat 1
.PHONY: all content app pdf
