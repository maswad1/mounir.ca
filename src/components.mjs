import { readFileSync } from 'node:fs'

export const routes = {
  home: ['/', 'Home', 'Leadership, technology, growth and life'],
  about: ['/about/', 'About Me', 'Learning, work and life in Canada'],
  career: ['/professional-journey/', 'Professional Journey', 'Engineering, software and telecom'],
  oil: ['/professional-journey/oilfield-engineering/', 'My Oilfield Engineering Years', 'Wireline field work at Schlumberger'],
  leadership: ['/leadership/', 'Leadership', 'Character, direction and teamwork'],
  habits: ['/leadership/seven-habits/', 'The Seven Habits', 'How I apply Stephen Covey’s ideas'],
  tech: ['/technology/', 'Technology &amp; Projects', 'Software, automation and AI'],
  meditation: ['/meditation/', 'Meditation', 'The Journey Within · Practice timer'],
  cycling: ['/cycling/', 'Cycling &amp; Fitness', 'The Road to Freedom'],
  community: ['/community/', 'Community', 'Volunteering and Syrian heritage'],
  contact: ['/contact/', 'Contact', 'Connecting with Mounir'],
  privacy: ['/privacy/', 'Privacy', 'Your data and preferences']
}
export const href = id => routes[id][0]
export const link = (id, label = routes[id][1]) => `<a href="${href(id)}">${label}</a>`
export const icon = name => readFileSync(new URL(`../codex/tooling/node_modules/lucide-static/icons/${name}.svg`, import.meta.url), 'utf8')
  .replace('<svg', '<svg aria-hidden="true"')
export const next = (id, label = routes[id][1]) =>
  `<a class="cta" href="${href(id)}">${label} ${icon('arrow-right')}</a>`

export const images = {}
export const large = key => images[key].variants.at(-1).url
export function photo(key, alt, sizes = '(max-width: 760px) 100vw, 540px', eager = false) {
  const { width, height, variants } = images[key]
  const srcset = variants.map(v => `${v.url} ${v.size}w`).join(', ')
  return `<img src="${variants[0].url}" srcset="${srcset}" sizes="${sizes}" width="${width}" height="${height}"
    alt="${alt}" ${eager ? 'fetchpriority="high"' : 'loading="lazy"'}>`
}

export function gallery(items) {
  return `<div class="gallery">${items.map(([key, caption, alt]) => `
    <a href="${large(key)}" class="snapshot">
      ${photo(key, alt, '(max-width: 640px) 95vw, 420px')}
      <span>${caption} ${icon('maximize-2')}</span>
    </a>`).join('')}</div>
    <dialog id="viewer" aria-label="Photo viewer">
      <button class="round close" aria-label="Close photo" autofocus>${icon('x')}</button>
      <figure><img alt=""><figcaption></figcaption></figure>
      <button class="round previous" aria-label="Previous photo">${icon('arrow-left')}</button>
      <button class="round following" aria-label="Next photo">${icon('arrow-right')}</button>
    </dialog>`
}
