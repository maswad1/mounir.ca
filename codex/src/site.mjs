import { routes, href, icon, images, link } from './components.mjs'
import { homepage } from './home.mjs'
import { pages } from './pages.mjs'

function header(page) {
  const item = (id, label = routes[id][1]) =>
    `<a href="${href(id)}" ${id === page ? 'aria-current="page"' : ''}>${label}</a>`
  const group = (label, ids) => `<details>
    <summary class="${ids.includes(page) ? 'current' : ''}">${label} ${icon('chevron-down')}</summary>
    <div>${ids.map(id => item(id)).join('')}</div>
  </details>`
  return `<a class="skip" href="#main">Skip to content</a>
    <header><div class="bar">
      <a class="wordmark" href="/">Mounir.ca</a>
      <button class="round menu js" aria-label="Menu" aria-expanded="false" aria-controls="nav">${icon('menu')}</button>
      <nav id="nav" aria-label="Main">
        ${item('home')} ${item('about', 'About')}
        ${group('Work', ['career', 'leadership'])}
        ${item('tech', 'Projects')}
        ${group('Interests', ['meditation', 'cycling', 'community'])}
        ${item('contact')}
      </nav>
      <button class="round search js" aria-label="Search site">${icon('search')}</button>
      ${page === 'home' ? `<div class="styles js" role="group" aria-label="Homepage style">
        <button data-layout="professional" aria-pressed="false">Professional</button>
        <button data-layout="personal" aria-pressed="true">Personal</button>
      </div>` : ''}
    </div></header>
    <dialog id="search" aria-label="Search site">
      <form method="dialog"><label for="query">Search this site</label>
        <button class="round" aria-label="Close search">${icon('x')}</button></form>
      <input type="search" id="query" placeholder="Search pages and topics" autofocus>
      <p role="status" hidden>No matching pages. Try another word.</p>
      <div>${Object.entries(routes).map(([key, [url, name, description]]) =>
        `<a href="${url}">${name}<small>${description}</small></a>`).join('')}</div>
    </dialog>`
}

function layout(id, content) {
  const home = id === 'home'
  const [, name, description] = routes[id]
  return `<!doctype html>
<html lang="en" ${home ? 'data-style="personal"' : ''}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>${home ? 'Mounir Aswad · Leadership, Technology, Growth &amp; Life' : name + ' · Mounir Aswad'}</title>
  <meta name="description" content="${description} — Mounir Aswad’s personal portfolio.">
  <link rel="icon" href="/favicon.svg">
  <script>
    document.documentElement.classList.add('enhanced')
    ${home ? `try {
      const savedStyle = localStorage.getItem('homepage-style')
      if (savedStyle === 'professional' || savedStyle === 'personal') document.documentElement.dataset.style = savedStyle
    } catch {}` : ''}
  </script>
  <link rel="stylesheet" href="/site.css">
  ${home ? '<link rel="stylesheet" href="/home.css">' : ''}
  <script defer src="/site.js"></script>
  ${id === 'meditation' ? '<script defer src="/practice.js"></script>' : ''}
</head>
<body>
  ${header(id)}
  <main id="main" class="${home ? 'home' : 'page'}">${content}</main>
  <footer><div>© Mounir Aswad</div>
    ${link('contact')} ${link('privacy')}
  </footer>
</body>
</html>`
}

export function render(media) {
  Object.assign(images, media)
  const content = { home: homepage(), ...pages() }
  return Object.keys(routes).map(id => {
    if (!content[id]) throw new Error('Missing page ' + id)
    return [href(id), layout(id, content[id])]
  })
}
