// Rückweg der Handy-Anmeldung. Authelia leitet nach der Anmeldung auf diese Seite.
// Der Knopf "Zur App" ist ein schlichter Link mit dem Schema der App, genau wie ihn
// Telegram (tg:) auf t.me nutzt. Firefox führt so einen Link nach dem Tippen aus.
// Ein zweiter Link in der intent-Form ist der Ausweg für Browser, die das Schema nicht
// kennen. Die Seite enthält kein Geheimnis, sie reicht nur die Abfrage (code, state, iss)
// an die App weiter.
(function () {
  var APP = 'com.breathworkspace.notizen';
  var abfrage = location.search || '';
  var knopf = document.getElementById('zurueck');
  var andere = document.getElementById('andere');
  var hinweis = document.getElementById('hinweis');
  if (!/[?&](code|error)=/.test(abfrage)) {
    knopf.hidden = true;
    andere.hidden = true;
    hinweis.textContent = 'Diese Seite ist nur der Rückweg nach der Anmeldung in der App.';
    return;
  }
  var schema = APP + '://oauthredirect/' + abfrage;
  var intent = 'intent://oauthredirect/' + abfrage +
    '#Intent;scheme=' + APP + ';package=' + APP + ';end';
  knopf.setAttribute('href', schema);
  andere.setAttribute('href', intent);
  // Wie t.me: erst der Versuch von selbst, danach bleibt der Knopf.
  setTimeout(function () { location.href = schema; }, 300);
})();
