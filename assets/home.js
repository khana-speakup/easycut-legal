// Home page motion. Without this script the page still shows everything, standing still.
(function () {
  var root = document.documentElement;
  var calm = matchMedia('(prefers-reduced-motion: reduce)');
  var still = false;

  // Sections ease in the first time they are seen.
  var items = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px' });
    items.forEach(function (el) { seen.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Tool list: moves on by itself until someone picks a tool.
  var box = document.querySelector('.tools');
  var rows = [].slice.call(box.querySelectorAll('.tool'));
  var screens = [].slice.call(box.querySelectorAll('.tool-phone img'));
  var current = 0;
  var picked = false;
  var visible = false;

  function show(n) {
    rows.forEach(function (row, i) {
      row.classList.toggle('on', i === n);
      row.querySelector('button').setAttribute('aria-expanded', i === n ? 'true' : 'false');
    });
    screens.forEach(function (img, i) {
      img.classList.toggle('on', i === n);
      img.classList.toggle('was', i === current && i !== n);
    });
    current = n;
  }
  function update() {
    box.classList.toggle('auto', !picked && !calm.matches);
    box.classList.toggle('hold', still || !visible);
  }
  // The progress line is the clock: when it is full, the next tool opens.
  box.addEventListener('animationend', function (e) {
    if (e.animationName === 'fill') show((current + 1) % rows.length);
  });
  rows.forEach(function (row, i) {
    row.querySelector('button').addEventListener('click', function () { picked = true; update(); show(i); });
  });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      visible = entries[entries.length - 1].isIntersecting;
      update();
    }, { threshold: 0.3 }).observe(box);
  }
  if (calm.addEventListener) calm.addEventListener('change', update);
  update();

  // Pause button for everything that moves by itself.
  var button = document.querySelector('.motion');
  button.addEventListener('click', function () {
    still = !still;
    root.classList.toggle('still', still);
    button.setAttribute('aria-pressed', still ? 'true' : 'false');
    update();
  });

  // The hero follows the mouse a little.
  var stage = document.querySelector('.stage');
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelector('.hero-band').addEventListener('pointermove', function (e) {
      if (still || calm.matches) return;
      stage.style.setProperty('--px', ((e.clientX / innerWidth - 0.5) * 14).toFixed(1) + 'px');
      stage.style.setProperty('--py', ((e.clientY / innerHeight - 0.5) * 14).toFixed(1) + 'px');
    });
  }
})();
