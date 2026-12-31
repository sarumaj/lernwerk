# Rebuild everything: validate the content, build the app, render the PDFs.
all: content app pdf
# Validate the content and write app/src/data.json, dist/coverage.md and README.md's course counts.
content: scripts/markup/node_modules
	python3 scripts/build_content.py
# The build-time renderer of formulas and Markdown (KaTeX, markdown-it), installed once.
scripts/markup/node_modules: scripts/markup/package-lock.json
	npm ci --prefix scripts/markup --no-audit --no-fund
	touch $@
# Raise the coverage floors of targets.tsv to today's question counts (after adding questions).
ratchet: scripts/markup/node_modules
	python3 scripts/build_content.py --ratchet
app: content
	cd app && npm ci --no-audit --no-fund && npx vite build
# After the app build, because that build empties dist/app and the study sheets are placed there.
pdf: app
	python3 scripts/build_pdf.py tmsnat
# Render the app's icons (app/icons/*.svg) into app/public/; needs libvips (vips). The results are
# committed, so a normal build does not run this.
icons:
	python3 scripts/build_icons.py
# The app as one HTML file that works on its own (file://, no server): external figures inlined.
# Study sheets (PDF) are not part of it. Result: dist/offline/index.html. Afterwards make content
# (or make app) restores the hosted build's data.json. Mode offline: no compressed copies (.br, .gz,
# .zst), which only the app server sends.
offline: scripts/markup/node_modules
	python3 scripts/build_content.py --inline-figures
	cd app && npm ci --no-audit --no-fund && npx vite build --mode offline --outDir ../dist/offline --emptyOutDir
test: scripts/markup/node_modules
	python3 -m unittest discover -s tests
# Browser tests (e2e/) of the built app, in Playwright's image: headless Chromium, the app served
# inside the same container. Needs Docker (rootless is fine); Renovate keeps the image in step with
# e2e/package.json.
PLAYWRIGHT_IMAGE ?= mcr.microsoft.com/playwright:v1.66.1-noble@sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199
e2e: app
	docker run --rm --ipc=host -v "$(CURDIR)":/w -w /w/e2e $(PLAYWRIGHT_IMAGE) \
		sh -c '(cd ../server && npm ci --ignore-scripts --no-audit --no-fund) && npm ci --ignore-scripts --no-audit --no-fund && npx playwright test'
.PHONY: all content ratchet app pdf icons offline test e2e
