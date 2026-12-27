// The clock at the end shows the time now. The line under the address says whether the shop is open.
(function () {
  var hh = document.querySelector('.hh'), mh = document.querySelector('.mh'), line = document.querySelector('[data-open]');
  var days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  function set() {
    var n = new Date(), h = n.getHours(), m = n.getMinutes(), d = n.getDay(), shop = d > 2;
    hh.style.transform = 'rotate(' + (h % 12 * 30 + m / 2) + 'deg)';
    mh.style.transform = 'rotate(' + m * 6 + 'deg)';
    var open = shop && h >= 10 && h < 18;
    line.textContent = open ? 'Open now, until 6'
      : shop && h < 10 ? 'Opens today at 10'
      : d > 1 && d < 6 ? 'Opens tomorrow at 10'
      : 'Opens Wednesday at 10';
    document.querySelectorAll('tr[data-d]').forEach(function (r) {
      if (r.dataset.d.split(' ').indexOf(String(d)) > -1) r.setAttribute('aria-current', 'date'); else r.removeAttribute('aria-current');
    });
  }
  set();
  setInterval(set, 10000);
})();
