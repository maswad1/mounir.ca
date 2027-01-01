import { mkdir, rm, writeFile, copyFile } from 'node:fs/promises'
import sharp from 'sharp'
import { fileURLToPath } from 'node:url'
import { sources, clip } from '../src/media.js'

// Resolve repository inputs independently of the caller's working directory.
process.chdir(fileURLToPath(new URL('../../', import.meta.url)))
const dist = 'codex/output/dist'

await rm(dist, { recursive: true, force: true })
await mkdir(dist + '/media', { recursive: true })
await mkdir(dist + '/fonts')
await copyFile('codex/deployment/CNAME', dist + '/CNAME')
await writeFile(dist + '/.nojekyll', '')
await copyFile(`myfolders/assets/videos/portfolio/${clip}`, `${dist}/media/${clip}`)
for (const file of ['site.css', 'home.css', 'site.js', 'practice.js', 'favicon.svg']) {
  await copyFile(`codex/src/${file}`, `${dist}/${file}`)
}
for (const font of ['source-serif-4', 'dm-sans']) {
  const root = `codex/tooling/node_modules/@fontsource-variable/${font}`
  for (const style of font === 'dm-sans' ? ['normal'] : ['normal', 'italic']) {
    await copyFile(`${root}/files/${font}-latin-wght-${style}.woff2`, `${dist}/fonts/${font}-${style}.woff2`)
  }
  await copyFile(`${root}/LICENSE`, `${dist}/fonts/${font}-LICENSE.txt`)
}
await copyFile('codex/tooling/node_modules/lucide-static/LICENSE', dist + '/lucide-LICENSE.txt')

// Decode one source at a time, honor camera orientation and strip private metadata.
const images = {}
for (const [key, file] of Object.entries(sources)) {
  // The large sky photo has a non-standard JPEG scan header but decodes fully.
  const photo = sharp(`myfolders/assets/images/${file}`, { failOn: 'error' }).autoOrient()
  const { width, height } = (await photo.metadata()).autoOrient
  const max = Math.min(1800, width)
  const variants = []
  for (const size of [420, 840, 1280, max].filter(n => n === max || n < max * 0.88)) {
    const url = `/media/${key}-${size}.webp`
    await photo.clone().resize(size).webp({ quality: 86 }).toFile(dist + url)
    variants.push({ url, size })
  }
  images[key] = { width, height, variants }
}

const { render } = await import('../src/site.mjs')
for (const [route, html] of render(images)) {
  await mkdir(dist + route, { recursive: true })
  await writeFile(dist + route + 'index.html', html)
  console.log(route)
}
