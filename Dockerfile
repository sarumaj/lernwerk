# syntax=docker/dockerfile:1@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183
# Lernwerk: the built app (one HTML file, study sheets, figures) served by the app server
# (server/), which also stores progress under /data. Build: docker build -t lernwerk .
# The figures are Git LFS objects: check out with LFS (git lfs pull) before building.

# ---- content: validate the courses, write app/src/data.json, markup.css and the figures ---------
# Node's full image brings Python 3 too: the build renders formulas and Markdown with Node
# (scripts/markup/) and is driven by Python.
FROM docker.io/library/node:26-bookworm@sha256:46b1474ea201f33d5e7e48161021d9951de265d886ec0e638ebfb430ac3e84be AS content
WORKDIR /src
COPY scripts/markup/package.json scripts/markup/package-lock.json scripts/markup/
RUN npm ci --prefix scripts/markup --no-audit --no-fund
COPY scripts/ scripts/
# Without the background music and Mito's audio: only the runtime stage serves them (copied there).
COPY --exclude=content/music --exclude=content/voice/files content/ content/
RUN mkdir -p app/src app/public && python3 -I scripts/build_content.py
# The protected courses' packs alone (ciphertext), for the server; their index stays out.
RUN mkdir -p /packs && find content/packs -maxdepth 1 -name '*.age' -exec cp {} /packs/ \;

# ---- app: the single-file bundle --------------------------------------------------------------
FROM docker.io/library/node:26-bookworm-slim@sha256:91800df00693b328158b9ed5ed77eb28d63afdba500fed37789eed57dc17e214 AS app
WORKDIR /src/app
COPY app/package.json app/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY app/ ./
# The voices and the list of spoken lines (Mito's mouth follows their loudness); not the audio.
COPY content/voice/voices.json content/voice/lines.json ../content/voice/
COPY --from=content /src/app/src/data.json src/data.json
COPY --from=content /src/app/src/markup.css src/markup.css
COPY --from=content /src/app/public/figures/ public/figures/
# KaTeX's and highlight.js's licences for the bundle's third-party notices (their style sheet
# and fonts reach the bundle through markup.css).
COPY --from=content /src/scripts/markup/node_modules/ ../scripts/markup/node_modules/
# The version (app/vite.config.js): the newest release of CHANGELOG.md unless LERNWERK_VERSION says
# otherwise; the commit and the source repository's address only from the build arguments (there
# is no .git here). CI passes all three; a plain docker build shows the version alone.
COPY CHANGELOG.md ../CHANGELOG.md
ARG LERNWERK_VERSION="" LERNWERK_COMMIT="" LERNWERK_SOURCE_URL=""
RUN npx vite build

# ---- pdf: study sheets (into dist/app/sheets) and booklets, printed by Playwright's Chromium ----
# The same image and release as the browser tests (Makefile, e2e); the Python package of the
# same release (requirements.txt) uses the image's browsers.
FROM mcr.microsoft.com/playwright:v1.66.1-noble@sha256:6e51ecafc37cbc4a35e851b5610767561f89e7f0de7d2e91032b74a24f854199 AS pdf
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends python3 python3-pip >/dev/null \
 && rm -rf /var/lib/apt/lists/*
WORKDIR /src
COPY requirements.txt ./
RUN pip3 install --no-cache-dir --break-system-packages -r requirements.txt
COPY scripts/ scripts/
COPY --exclude=content/music --exclude=content/voice/files content/ content/
COPY --from=content /src/app/src/data.json app/src/data.json
COPY --from=content /src/app/src/markup.css app/src/markup.css
# KaTeX for the formulas' placeholders, which build_pdf.py has rendered (render.mjs --expand).
COPY --from=content /src/scripts/markup/node_modules/ scripts/markup/node_modules/
COPY --from=app /src/dist/app/ dist/app/
RUN python3 -I scripts/build_pdf.py tmsnat

# ---- runtime: the app server as a non-root user ---------------------------------------------------
FROM docker.io/library/node:26-bookworm-slim@sha256:91800df00693b328158b9ed5ed77eb28d63afdba500fed37789eed57dc17e214
WORKDIR /srv/lernwerk
COPY server/package.json server/package-lock.json server/
RUN cd server && npm ci --omit=dev --ignore-scripts --no-audit --no-fund && npm cache clean --force
COPY server/*.mjs server/
COPY app/src/progress.js app/src/progress.js
# The protected courses' packs: ciphertext, as public as the repository; the server decrypts them
# with COURSE_PACKS_KEY(_FILE), a secret of the deployment (docs/DESIGN-protected-courses.md).
# Only the packs: their index (the canaries the image is checked for) is in no layer.
COPY --from=content /packs/ content/packs/
# The background music (server/music.mjs): tracks.json, the credits and the audio, streamed to the
# app on request; never part of the single-file bundle.
COPY content/music/ content/music/
# Mito's spoken lines (server/voice.mjs): lines.json and the audio, fetched when Mito says a line.
COPY content/voice/ content/voice/
COPY --from=pdf /src/dist/app/ dist/app/
RUN mkdir -p /data && chown node:node /data
ENV NODE_ENV=production \
    PORT=8080 \
    APP_DIR=/srv/lernwerk/dist/app \
    DATA_DIR=/data
USER node
VOLUME ["/data"]
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD ["node", "-e", "fetch('http://127.0.0.1:' + process.env.PORT + '/healthz').then((r) => r.json()).then((h) => process.exit(h.ready ? 0 : 1), () => process.exit(1))"]
CMD ["node", "server/server.mjs"]
