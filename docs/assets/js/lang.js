// Opens the French or Italian page when the browser asks for it.
// Only English pages redirect. A visitor who picks a language with the
// switcher keeps that choice (stored in localStorage), and no redirect runs.
(function () {
  var KEY = 'hashwall-lang';
  var current = document.documentElement.getAttribute('lang');

  function stored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }

  // Remember the choice made with the language switcher.
  document.addEventListener('click', function (event) {
    var link = event.target.closest ? event.target.closest('a[data-lang-choice]') : null;
    if (!link) return;
    try { localStorage.setItem(KEY, link.getAttribute('data-lang-choice')); } catch (e) {}
  });

  if (current !== 'en' || stored()) return;

  // Walk the browser's language list in order. English first means stay here.
  var langs = (navigator.languages && navigator.languages.length)
    ? navigator.languages
    : [navigator.language || ''];
  var wanted = null;
  for (var i = 0; i < langs.length; i++) {
    var code = String(langs[i] || '').slice(0, 2).toLowerCase();
    if (code === 'en') break;
    if (code === 'fr' || code === 'it') { wanted = code; break; }
  }
  if (!wanted) return;

  var alt = document.querySelector('link[rel="alternate"][hreflang="' + wanted + '"]');
  if (alt) window.location.replace(alt.href);
})();
