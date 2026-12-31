// The hosted page's loader (inlined into index.html by app/vite.config.js, loader): fetches the
// app's files (its script and style sheet, content-hashed, cached for good) with a progress bar in
// the loading indicator, then starts the app from them, now in the browser's cache. FILES is
// [{ url, size, kind: 'script' | 'style' | 'fetch' }] ('fetch': a chunk the script imports, only
// fetched ahead), size the uncompressed bytes (what a response's body
// yields; Content-Length is the compressed size). A failed load, or one that stalls, offers a retry.
// Plain script, no module: it runs at once and needs nothing the app brings.
(function () {
  var FILES = __LERNWERK_FILES__
  var STALLED = 15000
  // Opened as a file (dist/app/index.html), where a browser fetches and imports nothing: the build's
  // single file next to it instead.
  if (location.protocol === 'file:') { location.replace('offline.html' + location.hash); return }
  var boot = document.querySelector('#root > .boot')
  if (!boot) return
  var total = FILES.reduce(function (n, f) { return n + f.size }, 0)
  var done = 0, last = Date.now(), failed = false, drawn = false

  var bar = document.createElement('span')
  bar.className = 'boot-bar'
  bar.setAttribute('role', 'progressbar')
  bar.setAttribute('aria-valuemin', '0')
  bar.setAttribute('aria-valuemax', '100')
  bar.setAttribute('aria-label', 'Lernwerk')
  bar.appendChild(document.createElement('span'))
  var count = document.createElement('span')
  count.className = 'boot-count'
  count.setAttribute('aria-hidden', 'true')
  boot.appendChild(bar)
  boot.appendChild(count)

  var mb = function (n) { return (n / 1e6).toFixed(1).replace('.', ',') }
  function draw() {
    drawn = false
    var share = total ? Math.min(1, done / total) : 0
    var percent = Math.floor(share * 100)
    bar.firstChild.style.width = share * 100 + '%'
    bar.setAttribute('aria-valuenow', String(percent))
    count.textContent = mb(Math.min(done, total)) + ' / ' + mb(total) + ' MB · ' + percent + ' %'
  }
  function progress(n) {
    done += n
    last = Date.now()
    if (!drawn) { drawn = true; requestAnimationFrame(draw) }
  }

  // The note with a retry: a reload, which takes what has arrived from the cache.
  function trouble(slow) {
    if (boot.querySelector('.boot-retry')) return
    var box = document.createElement('span')
    box.className = 'boot-retry'
    box.setAttribute('role', 'alert')
    var text = document.createElement('span')
    text.textContent = slow
      ? 'Das Laden dauert ungewöhnlich lange. · Loading is taking unusually long.'
      : 'Lernwerk konnte nicht geladen werden. · Lernwerk could not be loaded.'
    var button = document.createElement('button')
    button.type = 'button'
    button.textContent = 'Erneut versuchen · Try again'
    button.addEventListener('click', function () { location.reload() })
    box.appendChild(text)
    box.appendChild(button)
    boot.appendChild(box)
  }
  // Until the app has replaced the indicator: a failure, or no progress for STALLED (also after the
  // files arrived, while the app starts), offers the retry; an error of the app's script too.
  var gone = function () { return !document.contains(boot) }
  function fail() {
    if (gone()) return
    failed = true
    clearInterval(watch)
    trouble(false)
  }
  var watch = setInterval(function () {
    if (gone()) { clearInterval(watch); removeEventListener('error', fail) }
    else if (Date.now() - last > STALLED) trouble(true)
  }, 1000)
  addEventListener('error', fail)

  function fetchOne(file) {
    return fetch(file.url).then(function (res) {
      if (!res.ok) throw new Error(file.url + ': ' + res.status)
      if (!res.body || !res.body.getReader) return res.arrayBuffer().then(function (b) { progress(b.byteLength) })
      var reader = res.body.getReader()
      var pump = function () {
        return reader.read().then(function (r) {
          if (r.done) return
          progress(r.value.byteLength)
          return pump()
        })
      }
      return pump()
    })
  }
  // The fetched files are in the cache now: the style sheets first (so the app never shows
  // unstyled), then the script, which mounts the app into #root and so replaces the indicator.
  function add(file) {
    return new Promise(function (resolve) {
      var el
      if (file.kind === 'style') { el = document.createElement('link'); el.rel = 'stylesheet'; el.href = file.url }
      else { el = document.createElement('script'); el.type = 'module'; el.src = file.url }
      el.addEventListener('load', resolve)
      el.addEventListener('error', function () { fail() })
      document.head.appendChild(el)
    })
  }
  function start() {
    last = Date.now()
    var kind = function (k) { return FILES.filter(function (f) { return f.kind === k }) }
    Promise.all(kind('style').map(add)).then(function () { kind('script').forEach(add) })
  }
  draw()
  Promise.all(FILES.map(fetchOne)).then(function () { if (!failed) { done = total; draw(); start() } }, fail)
})()
