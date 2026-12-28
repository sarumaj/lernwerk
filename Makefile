# Alles neu bauen: Aufgaben prüfen, App und PDF erzeugen.
all: content app pdf
content:
	python3 scripts/build_content.py
app: content
	cd app && npm install --no-audit --no-fund && npx vite build
# Nach dem App-Build, weil dieser dist/app leert und die Lernzettel dort abgelegt werden.
pdf: app
	python3 scripts/build_pdf.py tmsnat
.PHONY: all content app pdf
