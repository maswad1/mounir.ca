import { defineConfig } from '@playwright/test'
import { existsSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

export default defineConfig({
  testDir: fileURLToPath(new URL('../../tests/', import.meta.url)),
  outputDir: fileURLToPath(new URL('../output/test-results/', import.meta.url)),
  timeout: 90000,
  workers: 2,
  reporter: 'list',
  use: {
    baseURL: 'http://127.0.0.1:3000',
    launchOptions: {
      executablePath: process.env.CHROMIUM_PATH ||
        (!process.env.CI && existsSync('/usr/bin/chromium') ? '/usr/bin/chromium' : undefined)
    }
  },
  webServer: {
    command: 'npm run preview',
    cwd: fileURLToPath(new URL('./', import.meta.url)),
    url: 'http://127.0.0.1:3000',
    reuseExistingServer: !process.env.CI
  }
})
