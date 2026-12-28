// Browser tests of the built app. Build first (make app), then run them (make e2e runs both in
// containers). The app is served by serve.mjs from dist/app, in guest mode (no config.json).
import { defineConfig, devices } from '@playwright/test'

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
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'phone', use: { ...devices['Pixel 7'] }, testMatch: /smoke/ },
  ],
  webServer: { command: 'node serve.mjs', url: 'http://127.0.0.1:4173/', reuseExistingServer: false },
})
