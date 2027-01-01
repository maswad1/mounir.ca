const field = id => document.getElementById(id)
const minutes = field('minutes')
const toggle = field('toggle')
const clock = document.querySelector('.clock')
const timer = clock.querySelector('[role=timer]')
const statusText = clock.querySelector('[role=status]')
const motion = field('motion')
const reduced = matchMedia('(prefers-reduced-motion: reduce)')
let remaining, deadline, interval
let position = 0

function animation() {
  motion.disabled = reduced.matches
  field('reduced').hidden = !reduced.matches
  clock.classList.toggle('animate', Boolean(interval) && motion.checked && !reduced.matches)
}
reduced.addEventListener('change', animation)
motion.onchange = animation

function display() {
  const seconds = Math.ceil(remaining / 1000)
  timer.textContent = [Math.floor(seconds / 60), seconds % 60].map(n => String(n).padStart(2, '0')).join(':')
}
function stop(label, action) {
  clearInterval(interval)
  interval = null
  statusText.textContent = label
  toggle.textContent = action
  animation()
  display()
}
// Recompute against a deadline so background-tab throttling doesn't extend a session.
function tick() {
  remaining = Math.max(0, deadline - Date.now())
  if (remaining === 0) {
    minutes.disabled = false
    stop('Complete', 'Start again')
  } else display()
}
function resetTimer() {
  minutes.disabled = false
  remaining = minutes.validity.valid ? minutes.valueAsNumber * 60000 : 0
  stop('Ready', 'Start')
}
minutes.oninput = resetTimer
field('duration').onsubmit = event => {
  event.preventDefault()
  if (interval) {
    tick()
    if (remaining) stop('Paused', 'Resume')
  } else {
    if (!remaining) {
      resetTimer()
      setPosition(0)
    }
    minutes.disabled = true
    deadline = Date.now() + remaining
    interval = setInterval(tick, 250)
    toggle.textContent = 'Pause'
    statusText.textContent = 'In practice'
    animation()
  }
}
document.addEventListener('visibilitychange', () => { if (interval) tick() })
field('reset').onclick = () => {
  if (!minutes.validity.valid && !minutes.disabled) minutes.value = 20
  resetTimer()
  setPosition(0)
}
function setPosition(value) {
  position = value
  const set = Math.floor(position / 10) + 1
  const breath = position % 10 + 1
  field('set').value = set
  field('breath').value = breath
  field('counter').querySelector('output').value = `${set}-${breath}`
  field('minus').disabled = position === 0
  field('plus').disabled = position === field('set').max * 10 - 1
}
field('count').onchange = () => { field('counter').hidden = !field('count').checked }
field('minus').onclick = () => setPosition(position - 1)
field('plus').onclick = () => setPosition(position + 1)
field('correct').onsubmit = event => {
  event.preventDefault()
  setPosition((field('set').valueAsNumber - 1) * 10 + field('breath').valueAsNumber - 1)
}
setPosition(0)
resetTimer()
