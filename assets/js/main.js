// Мандрівник UA — інтерактив сайту
(function () {
  // Мобільне меню
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Плавна поява блоків під час прокрутки
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Анімовані лічильники
  var counters = document.querySelectorAll('[data-count]');
  function run(el) {
    var target = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    var start = null, dur = 1600;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var v = Math.round(target * (1 - Math.pow(1 - p, 3)));
      el.textContent = v.toLocaleString('uk-UA') + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { run(e.target); co.unobserve(e.target); } });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { co.observe(el); });
  }

  // Форма заявки → лист на пошту
  var form = document.querySelector('#lead-form');
  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var d = new FormData(form);
      var body = 'Ім\'я: ' + d.get('name') + '\nТелефон: ' + d.get('phone') +
        '\nНапрям: ' + d.get('topic') + '\n\n' + d.get('message');
      location.href = 'mailto:hello@mandrivnyk.ua?subject=' +
        encodeURIComponent('Заявка з сайту — ' + d.get('topic')) + '&body=' + encodeURIComponent(body);
    });
  }

  // Рік у футері
  var y = document.querySelector('[data-year]');
  if (y) y.textContent = new Date().getFullYear();
})();
