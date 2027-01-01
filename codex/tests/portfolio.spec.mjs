import { createRequire } from 'node:module'
import { fileURLToPath } from 'node:url'
import { existsSync, readFileSync, readdirSync } from 'node:fs'
import { routes } from '../src/components.mjs'

// Shared tests resolve dependencies from the single tooling package.
const require = createRequire(new URL('../tooling/package.json', import.meta.url))
const { test, expect } = require('@playwright/test')
const { default: AxeBuilder } = require('@axe-core/playwright')

const dist = fileURLToPath(new URL('../output/dist', import.meta.url))
const widths = [390, 768, 1440]
async function audit(page) {
  const results = await new AxeBuilder({ page }).analyze()
  expect.soft(results.violations.map(v => [v.id, v.nodes.map(n => n.target)])).toEqual([])
}

test('artifact contains only website assets, valid internal links and domain', async ({ request }) => {
  const files = readdirSync(dist, { recursive: true })
  expect(files.filter(f => ['codex', 'myfolder', 'myfolders'].some(dir => f === dir || f.startsWith(dir + '/')))).toEqual([])
  expect(files.filter(f => /mockup|\.md$|\.mjs$|\.jpe?g$|\.png$|\.git|node_modules/i.test(f))).toEqual([])
  expect(files.filter(f => f.endsWith('.html'))).toHaveLength(12)
  expect(readFileSync(dist + '/CNAME', 'utf8').trim()).toBe('mounir.ca')
  // Keep both current and legacy owner paths unpublished.
  for (const path of [
    '/myfolder/', '/myfolders/', '/codex/',
    '/myfolder/project-management/standard/PROJECT_PLAN.md',
    '/myfolders/project-management/standard/PROJECT_PLAN.md',
    '/myfolder/project-management/standard/CODEX_PROGRESS.md',
    '/myfolders/project-management/standard/CODEX_PROGRESS.md',
    '/myfolder/assets/images/mockups/Mockup-03-Modern-Split-Photo-Left.png',
    '/myfolders/assets/images/mockups/Mockup-03-Modern-Split-Photo-Left.png',
    '/codex/tests/portfolio.spec.mjs', '/codex/src/site.mjs', '/codex/tooling/package.json'
  ]) {
    const response = await request.get(path)
    expect(response.status(), path).toBe(404)
  }
  for (const [route] of Object.values(routes)) {
    const html = readFileSync(`${dist}${route}index.html`, 'utf8')
    for (const [, url] of html.matchAll(/(?:src|href)="([^"]+)"/g)) {
      if (url.startsWith('#')) expect(html).toContain(`id="${url.slice(1)}"`)
      else if (url.startsWith('/')) expect(existsSync(dist + url), url).toBeTruthy()
      else expect(url).toBe('https://www.linkedin.com/in/mouniraswad')
    }
  }
})

for (const width of widths) {
  test.describe(`${width}px`, () => {
    test.use({ viewport: { width, height: 900 }, deviceScaleFactor: width === 390 ? 2 : 1 })
    test('homepage switch, keyboard, persistence, shared pages and contrast', async ({ page }) => {
      await page.goto('/')
      const pro = page.getByRole('button', { name: 'Professional' })
      const personal = page.getByRole('button', { name: 'Personal' })
      await expect(personal).toHaveAttribute('aria-pressed','true')
      await expect(page.locator('.casual img')).toBeVisible()
      expect(await page.evaluate(() => localStorage.getItem('homepage-style'))).toBeNull()
      await expect(page.locator('.tile')).toHaveCount(7)
      await expect(page.locator('blockquote')).toContainText('It is not that we have a short time to live, but that we waste a lot of it.')
      await audit(page)
      await personal.focus()
      await page.keyboard.press('Shift+Tab')
      await expect(pro).toBeFocused()
      expect(await pro.evaluate(el => getComputedStyle(el).outlineStyle)).toBe('solid')
      await page.keyboard.press('Space')
      await expect(pro).toHaveAttribute('aria-pressed','true')
      await expect(page.locator('.formal img')).toBeVisible()
      await expect(page.locator('.casual')).toBeHidden()
      await audit(page)
      await page.reload()
      await expect(pro).toHaveAttribute('aria-pressed','true')
      await page.locator('.tile.career').click()
      await expect(page.locator('.styles')).toHaveCount(0)
      await expect(page.locator('.timeline li')).toHaveCount(6)
      await page.locator('.oil-card').click()
      const video = page.locator('video')
      expect(await video.evaluate(v => v.controls && v.preload === 'none' && !v.autoplay && v.paused)).toBe(true)
      await page.locator('article .cta').click()
      await page.locator('.wordmark').click()
      await expect(pro).toHaveAttribute('aria-pressed','true')
      await page.locator('.hero .cta').click()
      await expect(page.locator('#explore')).toBeFocused()
      await personal.click()
      await page.reload()
      await expect(personal).toHaveAttribute('aria-pressed','true')
      expect(await page.evaluate(() => localStorage.getItem('homepage-style'))).toBe('personal')
      await page.locator('footer a[href="/privacy/"]').click()
      await expect(page.locator('main')).toContainText('homepage-style')
    })

    test('timer, count carry, correction, reset, animation and reduced motion', async ({ page }) => {
      await page.clock.install({ time: new Date('2026-01-01T09:00:00Z') })
      await page.goto('/meditation/')
      await page.clock.pauseAt(new Date('2026-01-01T09:05:00Z'))
      const time = page.getByRole('timer')
      await expect(time).toHaveText('20:00')
      await page.locator('#minutes').fill('0')
      await page.locator('#toggle').click()
      await expect(page.locator('#toggle')).toHaveText('Start')
      await page.locator('#minutes').fill('1')
      await page.locator('#motion').check()
      await page.locator('#toggle').press('Enter')
      await page.clock.fastForward(12500)
      await expect(time).toHaveText('00:48')
      await expect(page.locator('.clock')).toHaveClass(/animate/)
      await page.locator('#motion').uncheck()
      await expect(page.locator('.clock')).not.toHaveClass(/animate/)
      await page.locator('#motion').check()
      await page.emulateMedia({ reducedMotion: 'reduce' })
      await expect(page.locator('#motion')).toBeDisabled()
      await expect(page.locator('.clock')).not.toHaveClass(/animate/)
      await page.locator('#toggle').press('Space')
      await page.clock.fastForward(90000)
      await expect(time).toHaveText('00:48')
      await page.locator('#count').check()
      const count = page.locator('output')
      await expect(count).toHaveText('1-1')
      for (let i=0; i<10; i++) await page.locator('#plus').press('Enter')
      await expect(count).toHaveText('2-1')
      await page.locator('#minus').click()
      await expect(count).toHaveText('1-10')
      await page.locator('#set').fill('7')
      await page.locator('#breath').fill('6')
      await page.locator('#breath').press('Enter')
      await expect(count).toHaveText('7-6')
      await page.locator('#toggle').click()
      await page.clock.fastForward(48000)
      await expect(time).toHaveText('00:00')
      await expect(page.locator('.clock [role=status]')).toHaveText('Complete')
      await page.locator('#toggle').click()
      await page.clock.fastForward(13000)
      await page.locator('#reset').click()
      await expect(time).toHaveText('01:00')
      await expect(count).toHaveText('1-1')
      await expect(page.locator('#minutes')).toBeEnabled()
      expect(await page.evaluate(() => localStorage.length)).toBe(0)
    })
  })
}

test('all routes load, fit narrow and wide viewports and pass accessibility checks', async ({ page }) => {
  test.setTimeout(180000)
  const errors = []
  page.on('pageerror', error => errors.push(error.message))
  page.on('response', response => { if (response.status() >= 400) errors.push(response.url()) })
  for (const [route] of Object.values(routes)) {
    await page.goto(route)
    await expect(page.locator('h1')).toHaveCount(1)
    await page.evaluate(async () => {
      await document.fonts.ready
      await Promise.all([...document.images].filter(i => i.offsetWidth).map(i => {
        i.loading = 'eager'
        return i.decode()
      }))
    })
    for (const width of [320, 700, 768, 1024, 1121, 1440]) {
      await page.setViewportSize({ width, height: 810 })
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)
      expect.soft(overflow, route + width).toBe(0)
    }
    if (route !== '/') await audit(page)
  }
  expect(errors).toEqual([])
})

test('mobile menus, gallery controls, search and keyboard return', async ({ page }) => {
  await page.setViewportSize({width:375,height:780})
  await page.goto('/')
  await page.locator('.menu').press('Enter')
  await page.getByText('Interests', {exact:true}).press('Enter')
  await page.locator('nav a[href="/cycling/"]').press('Enter')
  for (const [route, size] of [['cycling', 9], ['community', 3]]) {
    await expect(page).toHaveURL(`/${route}/`)
    const links = page.locator('.snapshot')
    await expect(links).toHaveCount(size)
    await links.first().press('Enter')
    await expect(page.locator('#viewer')).toBeVisible()
    await page.keyboard.press('ArrowLeft')
    await expect(page.locator('#viewer img')).toHaveAttribute('src', await links.last().evaluate(a => a.href))
    await page.locator('.following').click()
    await expect(page.locator('#viewer img')).toHaveAttribute('src', await links.first().evaluate(a => a.href))
    await page.keyboard.press('Escape')
    await expect(links.first()).toBeFocused()
    await page.locator('.search').click()
    await page.locator('#query').fill('nonexistent')
    await expect(page.locator('#search p')).toBeVisible()
    await page.locator('#query').fill(route === 'cycling' ? 'community' : 'seven habits')
    await page.keyboard.press('Enter')
  }
  await expect(page.locator('.lessons li')).toHaveCount(7)
})

test('blocked browser storage still permits switching', async ({ page }) => {
  await page.addInitScript(() => Object.defineProperty(window, 'localStorage', {get(){throw new Error('blocked')}}))
  await page.goto('/')
  await expect(page.locator('.casual img')).toBeVisible()
  await page.locator('[data-layout=professional]').click()
  await expect(page.locator('.formal img')).toBeVisible()
  await page.reload()
  await expect(page.locator('.casual img')).toBeVisible()
})

test('existing saved choices survive the default change and clearing storage restores Personal', async ({ page, context }) => {
  await page.goto('/privacy/')
  const settingsTab = await context.newPage()
  await settingsTab.goto('/privacy/')
  for (const style of ['professional', 'personal']) {
    await settingsTab.evaluate(style => localStorage.setItem('homepage-style', style), style)
    await page.goto('/')
    await expect(page.locator('html')).toHaveAttribute('data-style', style)
    await expect(page.locator(`[data-layout=${style}]`)).toHaveAttribute('aria-pressed', 'true')
  }
  await settingsTab.evaluate(() => localStorage.setItem('homepage-style', 'professional'))
  await expect(page.locator('html')).toHaveAttribute('data-style', 'professional')
  await settingsTab.evaluate(() => localStorage.clear())
  await expect(page.locator('html')).toHaveAttribute('data-style', 'personal')
  await settingsTab.evaluate(() => localStorage.setItem('homepage-style', 'invalid'))
  await page.reload()
  await expect(page.locator('html')).toHaveAttribute('data-style', 'personal')
})
