const preview = document.querySelector('#preview')
if (preview && typeof preview.showModal === 'function') {
  const image = preview.querySelector('img')
  document.querySelectorAll('.screen').forEach(link => {
    link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
      event.preventDefault()
      image.src = link.href
      image.alt = link.querySelector('img').alt
      preview.setAttribute('aria-label', image.alt)
      preview.showModal()
    })
  })
  preview.addEventListener('click', event => {
    if (event.target === preview || event.target === image) preview.close()
  })
}
