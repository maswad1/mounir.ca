// Run after npm run build. Keep generated previews outside Git and the Pages build.
import { execFileSync } from 'node:child_process'
import { cpSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { basename, resolve, sep } from 'node:path'
import { chromium } from '@playwright/test'
import config from './playwright.config.js'
import { fileURLToPath } from 'node:url'

process.chdir(fileURLToPath(new URL('../../', import.meta.url)))
const dist = 'codex/output/dist'

mkdirSync('codex/output/review', { recursive: true })
const output = mkdtempSync(resolve('codex/output/review/portfolio-'))
const site = resolve(output, 'Mounir.ca')
cpSync(dist, site, {
  recursive: true,
  filter: file => !['CNAME', '.nojekyll'].includes(basename(file))
})

// Use explicit index files and relative asset URLs for the extracted copy.
const files = readdirSync(site, { recursive: true }).map(file => file.split(sep).join('/'))
for (const file of files.filter(name => /\.(html|css)$/.test(name))) {
  const prefix = '../'.repeat(file.split('/').length - 1) || './'
  const html = readFileSync(resolve(site, file), 'utf8')
    .replace(/(href="|src="|url\()\/([^")]*)(?=["\)])/g, (_, attr, path) =>
      attr + prefix + path + (!path || path.endsWith('/') ? 'index.html' : ''))
    .replace(/srcset="[^"]*"/g, value => value.replaceAll('/media/', prefix + 'media/'))
  writeFileSync(resolve(site, file), html)
}

const browser = await chromium.launch(config.use.launchOptions)
try {
  const page = await browser.newPage({ reducedMotion: 'reduce' })
  const origin = 'http://review.invalid/'
  // Serve only the generated files inside the browser, with no public listener.
  await page.route('**/*', route => {
    const url = route.request().url()
    const file = url.slice(origin.length)
    return url.startsWith(origin) && files.includes(file)
      ? route.fulfill({ path: resolve(site, file) })
      : route.abort()
  })
  async function capture(name) {
    await page.evaluate(async () => {
      await document.fonts.ready
      await Promise.all([...document.images].filter(img => img.offsetWidth).map(img => {
        img.loading = 'eager'
        return img.decode()
      }))
    })
    await page.screenshot({ path: resolve(output, name + '.jpg'), fullPage: true, quality: 93 })
  }
  await page.goto(origin + 'index.html')
  for (const [size, width] of Object.entries({ mobile: 390, tablet: 768, desktop: 1440 })) {
    await page.setViewportSize({ width, height: 925 })
    for (const style of ['professional', 'personal']) {
      await page.locator('[data-layout=' + style + ']').click()
      await capture(style + '-' + size)
    }
  }
  for (const file of files.filter(name => name.endsWith('/index.html'))) {
    await page.goto(origin + file)
    await capture(file.replace('/index.html', '').replaceAll('/', '-'))
  }
} finally {
  await browser.close()
}
execFileSync('zip', ['-qr', resolve(output, 'Mounir.ca-dist.zip'), '.'], { cwd: dist })
execFileSync('zip', ['-qr', 'Mounir.ca-review.zip', 'Mounir.ca'], { cwd: output })
console.log('Review files saved in', output)
