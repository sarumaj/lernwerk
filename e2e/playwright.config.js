// Browser tests of the built app. Build first (make app), then run them (make e2e runs both in
// containers). The app is served by the real server (server/server.mjs, with its CSP): once without
// accounts (guest mode, port 4173) and once in header mode as behind a forward-auth proxy (4174),
// where each test sets the proxy's headers (and its shared secret) itself. Install server/ first (npm ci).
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
    { name: 'chromium', use: { ...devices['Desktop Chrome'] }, testIgnore: /accounts/ },
    { name: 'phone', use: { ...devices['Pixel 7'] }, testMatch: /smoke/ },
    { name: 'accounts', use: { ...devices['Desktop Chrome'], baseURL: 'http://127.0.0.1:4174' }, testMatch: /accounts/ },
  ],
  webServer: [
    { command: 'node ../server/server.mjs', url: 'http://127.0.0.1:4173/healthz', env: { PORT: '4173', AUTH_MODE: 'none' } },
    {
      command: 'node ../server/server.mjs',
      url: 'http://127.0.0.1:4174/healthz',
      env: { PORT: '4174', AUTH_MODE: 'header', TRUSTED_PROXY: '127.0.0.1', AUTH_PROXY_SECRET: PROXY_SECRET, ADMIN_GROUP: 'admins', COURSES: 'tmsnat', DATA_DIR: './test-results/server-data' },
    },
  ],
})
