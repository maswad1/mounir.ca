import { icon, photo, routes } from './components.mjs'
import { professional, personal, leadership, celebration, leaves, rides } from './media.js'
import { towers, laptop } from './illustrations.mjs'

const tiles = [
  ['career', 'briefcase-business', towers, 'Engineering · Software · Telecom'],
  ['leadership', 'compass', leadership, 'Principles · The Seven Habits'],
  ['meditation', 'flower-2', leaves, 'Mindfulness · Practice timer'],
  ['cycling', 'bike', rides[0][0], 'Freedom · Friendship · The road'],
  ['tech', 'laptop', laptop, 'Software · Automation · AI'],
  ['community', 'users-round', celebration[0][0], 'Volunteering · Syrian heritage'],
  ['about', 'person-standing', rides[1][0], 'Learning · Growth · Life']
]

function tile([id, symbol, visual, subtitle]) {
  const [url, title] = routes[id]
  return `<a class="tile ${id}" href="${url}">
    <div class="art">${typeof visual === 'function' ? visual() :
      photo(visual, '', '(max-width: 700px) 100vw, 34vw')}</div>
    <div class="tile-text">${icon(symbol)}<h2>${title}</h2>
      <span>${subtitle}</span>
    </div>
    <span class="round">${icon('arrow-right')}</span>
  </a>`
}

export function homepage() {
  return `<section class="hero" aria-labelledby="title">
    <div class="formal">${photo(professional, 'Mounir Aswad in a grey suit and purple tie', '(max-width: 700px) 75vw, 28vw', true)}</div>
    <div class="casual">${photo(personal, 'Mounir Aswad seated by a window, glasses in hand', '(max-width: 960px) 100vw, 50vw')}</div>
    <div class="intro">
      <h1 id="title">Mounir <span>Aswad</span></h1>
      <p class="topics">Leadership <i></i> Technology <i></i> Growth <i></i> Life</p>
      <blockquote>“It is not that we have a short time to live,<br> but that we waste a lot of it.”<cite>— Seneca</cite></blockquote>
      <a href="#explore" class="cta">Explore My World ${icon('arrow-right')}</a>
    </div>
  </section>
  <section id="explore" aria-label="Explore my world" tabindex="-1">${tiles.map(tile).join('')}</section>`
}
