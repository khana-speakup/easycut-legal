(function () {
  var root = document.documentElement;
  var saved = null;
  try { saved = localStorage.getItem('lang'); } catch (e) {}
  function set(l) {
    root.setAttribute('data-lang', l);
    root.lang = l;
    try { localStorage.setItem('lang', l); } catch (e) {}
    document.querySelectorAll('.lang button').forEach(function (b) {
      b.setAttribute('aria-pressed', b.dataset.l === l ? 'true' : 'false');
    });
  }
  var fromUrl = /[?&]lang=(th|en)/.exec(location.search);
  var l = fromUrl ? fromUrl[1] : saved || ((navigator.language || '').toLowerCase().indexOf('th') === 0 ? 'th' : 'en');
  set(l);
  document.querySelectorAll('.lang button').forEach(function (b) {
    b.addEventListener('click', function () { set(b.dataset.l); });
  });
})();
