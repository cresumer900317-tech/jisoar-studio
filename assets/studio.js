// 머리말: 지금 한국 시각과 작업실 불 켜짐 여부(새벽 2~7시는 꺼짐)
(function () {
  var el = document.getElementById('now');
  if (!el) return;
  function tick() {
    var k = new Date(Date.now() + 9 * 3600000), h = k.getUTCHours();
    var hh = String(h).padStart(2, '0') + ':' + String(k.getUTCMinutes()).padStart(2, '0');
    var off = h >= 2 && h < 7;
    el.textContent = '지금 한국 ' + hh + ' · 작업실 불 ' + (off ? '꺼짐' : '켜짐');
    el.classList.toggle('off', off);
    el.hidden = false;
  }
  tick();
  setInterval(tick, 30000);
})();
