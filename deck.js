const pages = [...document.querySelectorAll('section')]
const prev = document.querySelector('#prev')
const next = document.querySelector('#next')
let current
function show() {
  current = Math.min(pages.length, Math.max(1, parseInt(location.hash.slice(1), 10) || 1))
  pages.forEach((page, i) => page.hidden = i !== current - 1)
  document.querySelector('output').textContent = current + ' / ' + pages.length
  prev.disabled = current === 1
  next.disabled = current === pages.length
  window.scrollTo(0, 0)
}
prev.onclick = () => location.hash = current - 1
next.onclick = () => location.hash = current + 1
window.onhashchange = show
window.onkeydown = event => {
  if (event.altKey || event.ctrlKey || event.metaKey) return
  if (event.key === 'ArrowRight') next.click()
  if (event.key === 'ArrowLeft') prev.click()
  if (event.key === 'Home') location.hash = 1
  if (event.key === 'End') location.hash = pages.length
}
show()
