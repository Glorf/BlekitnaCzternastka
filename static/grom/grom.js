// Błękitny Grom: odliczanie do startu i przełącznik dyscyplin.
(function () {
  // Odliczanie liczy się w przeglądarce, żeby statyczna strona nie pokazywała starej liczby.
  document.querySelectorAll('[data-odliczanie]').forEach(function (el) {
    var p = el.dataset.odliczanie.split('-').map(Number);
    var dni = Math.ceil((new Date(p[0], p[1] - 1, p[2]) - new Date()) / 864e5);
    el.textContent = Math.max(0, dni);
  });

  // Klik w dyscyplinę pokazuje jej zdjęcie w dużym kadrze.
  var przyciski = Array.prototype.slice.call(document.querySelectorAll('.lista button'));
  var zdjecia = document.querySelectorAll('.ekran img');
  przyciski.forEach(function (p, i) {
    p.addEventListener('click', function () {
      przyciski.forEach(function (x, j) { x.setAttribute('aria-pressed', i === j ? 'true' : 'false'); });
      zdjecia.forEach(function (z, j) { z.classList.toggle('on', i === j); });
    });
  });
})();
