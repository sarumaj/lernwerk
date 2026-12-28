# Rebuild everything: validate the content, build the app, render the PDFs.
all: content app pdf
content:
	python3 scripts/build_content.py
app: content
	cd app && npm install --no-audit --no-fund && npx vite build
# After the app build, because that build empties dist/app and the study sheets are placed there.
pdf: app
	python3 scripts/build_pdf.py tmsnat
.PHONY: all content app pdf
