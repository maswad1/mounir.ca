const root = document.documentElement
const styles = document.querySelectorAll('[data-layout]')
function selectStyle(style) {
  root.dataset.style = style
  for (const button of styles) button.setAttribute('aria-pressed', button.dataset.layout === style)
}

if (styles.length) {
  selectStyle(root.dataset.style)
  for (const button of styles) {
    button.onclick = () => {
      selectStyle(button.dataset.layout)
      try { localStorage.setItem('homepage-style', root.dataset.style) } catch {}
    }
  }
  window.addEventListener('storage', event => {
    if (event.key === 'homepage-style' || event.key === null) {
      selectStyle(event.newValue === 'professional' ? 'professional' : 'personal')
    }
  })
}

const nav = document.querySelector('#nav')
const menu = document.querySelector('.menu')
const groups = nav.querySelectorAll('details')
function closeNav() {
  for (const group of groups) group.open = false
  menu.setAttribute('aria-expanded', 'false')
}
menu.onclick = () => {
  if (menu.getAttribute('aria-expanded') === 'true') closeNav()
  else menu.setAttribute('aria-expanded', 'true')
}
for (const group of groups) {
  group.addEventListener('toggle', () => {
    if (group.open) for (const other of groups) if (other !== group) other.open = false
  })
}
for (const type of ['click', 'focusin']) {
  document.addEventListener(type, event => {
    if (!nav.contains(event.target) && !menu.contains(event.target)) closeNav()
    else for (const group of groups) if (!group.contains(event.target)) group.open = false
  })
}
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return
  const group = nav.querySelector('details[open]')
  if (group) {
    group.open = false
    group.querySelector('summary').focus()
  } else if (menu.getAttribute('aria-expanded') === 'true') {
    closeNav()
    menu.focus()
  }
})

const search = document.querySelector('#search')
const input = search.querySelector('input')
input.oninput = () => {
  const term = input.value.trim().toLowerCase()
  const matches = Array.from(search.querySelectorAll('a')).filter(a => {
    a.hidden = !a.textContent.toLowerCase().includes(term)
    return !a.hidden
  })
  search.querySelector('p').hidden = Boolean(matches.length)
}
input.onkeydown = e => {
  if (e.key === 'Enter') search.querySelector('a:not([hidden])')?.click()
}
document.querySelector('.search').onclick = () => {
  closeNav()
  input.value = ''
  input.oninput()
  search.showModal()
}
for (const dialog of document.querySelectorAll('dialog')) {
  dialog.onclick = e => {
    if (e.target === dialog) dialog.close()
  }
}

const viewer = document.querySelector('#viewer')
if (viewer) {
  const links = [...document.querySelectorAll('.snapshot')]
  let index
  function show(i) {
    index = (i + links.length) % links.length
    const link = links[index]
    const image = viewer.querySelector('img')
    image.src = link.href
    image.alt = link.querySelector('img').alt
    viewer.querySelector('figcaption').textContent = link.querySelector('span').textContent
  }
  links.forEach((link, i) => link.onclick = event => {
    event.preventDefault()
    show(i)
    viewer.showModal()
  })
  viewer.querySelector('.close').onclick = () => viewer.close()
  viewer.querySelector('.previous').onclick = () => show(index - 1)
  viewer.querySelector('.following').onclick = () => show(index + 1)
  viewer.onkeydown = e => {
    if (e.key === 'ArrowRight') show(index + 1)
    if (e.key === 'ArrowLeft') show(index - 1)
  }
}
window.addEventListener('pagehide', () => {
  closeNav()
  document.querySelector('dialog[open]')?.close()
})
