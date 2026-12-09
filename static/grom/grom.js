// Błękitny Grom: odliczanie do startu i sześciokątne pytania.
(function () {
  // Odliczanie liczy się w przeglądarce, żeby statyczna strona nie pokazywała starej liczby.
  document.querySelectorAll('[data-odliczanie]').forEach(function (el) {
    var p = el.dataset.odliczanie.split('-').map(Number);
    var dni = Math.ceil((new Date(p[0], p[1] - 1, p[2]) - new Date()) / 864e5);
    el.textContent = Math.max(0, dni);
  });

  // Pytania: bez JavaScriptu wszystkie odpowiedzi są widoczne pod sześciokątami,
  // z JavaScriptem pokazujemy tylko odpowiedź wybranego sześciokąta.
  var przyciski = Array.prototype.slice.call(document.querySelectorAll('.pytania .hx'));
  przyciski.forEach(function (p) {
    p.addEventListener('click', function () { wybierz(p); });
  });
  function wybierz(wybrany) {
    przyciski.forEach(function (p) {
      var otwarty = p === wybrany;
      p.setAttribute('aria-expanded', otwarty ? 'true' : 'false');
      document.getElementById(p.getAttribute('aria-controls')).hidden = !otwarty;
    });
  }
  if (przyciski.length) wybierz(przyciski[0]);
  // Progi cennika: przeminięte przekreślone, pierwszy nieprzeminięty podświetlony.
  document.querySelectorAll('table[data-progi]').forEach(function (tab) {
    var teraz = new Date();
    var biezacy = null;
    tab.querySelectorAll('thead th[data-do]').forEach(function (th) {
      var p = th.dataset.do.split('-').map(Number);
      var koniec = new Date(p[0], p[1] - 1, p[2], 23, 59, 59);
      var klasa = null;
      if (teraz > koniec) klasa = 'minal';
      else if (biezacy === null) { biezacy = th.dataset.prog; klasa = 'aktualny'; }
      if (klasa) tab.querySelectorAll('[data-prog="' + th.dataset.prog + '"]').forEach(function (c) { c.classList.add(klasa); });
    });
  });
})();
