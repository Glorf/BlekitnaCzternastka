// Wspólne dla makiet: odliczanie do startu i przełączanie podstron (#/nazwa).
const dni = Math.max(0, Math.ceil((new Date(2027, 3, 10) - new Date()) / 864e5));
document.querySelectorAll('[data-dni]').forEach(e => e.textContent = dni);

function pokaz() {
  const widoki = [...document.querySelectorAll('[data-widok]')];
  const nazwa = location.hash.startsWith('#/') ? location.hash.slice(2) : 'start';
  const jest = widoki.some(w => w.dataset.widok === nazwa) ? nazwa : 'start';
  widoki.forEach(w => w.hidden = w.dataset.widok !== jest);
  document.querySelectorAll('nav a').forEach(a => a.classList.toggle('on', jest !== 'start' && a.getAttribute('href') === '#/' + jest));
  scrollTo(0, 0);
}
addEventListener('hashchange', () => { if (location.hash.startsWith('#/')) pokaz(); });
pokaz();
