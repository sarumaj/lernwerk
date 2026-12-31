// Browser tests of the built app. Build first (make app), then run them (make e2e runs both in
// containers). The app is served by the real server (server/server.mjs, with its CSP): once without
// accounts (guest mode, port 4173) and once in header mode as behind a forward-auth proxy (4174),
// where each test sets the proxy's headers (and its shared secret) itself, and once in header mode
// with an optional sign-in (4175), a public app whose proxy protects /api/ alone: the guest tests
// run there too, and public.spec.js plays that proxy. The header-mode server also serves the
// protected test course (e2e/fixtures/packs, encrypted to a key committed for the tests alone) to
// the group testers (protected.spec.js). Install server/ first (npm ci).
import { defineConfig, devices } from '@playwright/test'
import { PROXY_SECRET } from './tests/helpers.js'

export default defineConfig({
  testDir: './tests',
  outputDir: './test-results',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: 0,
  reporter: [['list']],
  timeout: 60_000,
  use: {
    baseURL: 'http://127.0.0.1:4173',
    locale: 'en-GB',
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] }, testIgnore: /accounts|public|protected|share|header/ },
    { name: 'phone', use: { ...devices['Pixel 7'] }, testMatch: /smoke/ },
    { name: 'accounts', use: { ...devices['Desktop Chrome'], baseURL: 'http://127.0.0.1:4174' }, testMatch: /accounts|protected|share|header/ },
    { name: 'public', use: { ...devices['Desktop Chrome'], baseURL: 'http://127.0.0.1:4175' }, testMatch: /public|smoke|learn|exams/ },
  ],
  webServer: [
    { command: 'node ../server/server.mjs', url: 'http://127.0.0.1:4173/healthz', env: { PORT: '4173', AUTH_MODE: 'none' } },
    {
      command: 'node ../server/server.mjs',
      url: 'http://127.0.0.1:4174/healthz',
      env: {
        PORT: '4174', AUTH_MODE: 'header', TRUSTED_PROXY: '127.0.0.1', AUTH_PROXY_SECRET: PROXY_SECRET, DATA_DIR: './test-results/server-data',
        COURSE_PACKS_DIR: './fixtures/packs', COURSE_PACKS_KEY_FILE: './fixtures/packs/test-key.txt',
      },
    },
    {
      command: 'node ../server/server.mjs',
      url: 'http://127.0.0.1:4175/healthz',
      env: { PORT: '4175', AUTH_MODE: 'header', AUTH_OPTIONAL: 'true', TRUSTED_PROXY: '127.0.0.1', AUTH_PROXY_SECRET: PROXY_SECRET, DATA_DIR: './test-results/server-data-public' },
    },
  ],
})
