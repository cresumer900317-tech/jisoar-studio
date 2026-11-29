// 밤 창문: 지금 한국 시각 표시 + 분위기 영상(보일 때만, 동작 줄이기·데이터 절약·끄기면 사진만)
(function () {
  var img = document.getElementById('winImg');
  var now = document.getElementById('now');
  var btn = document.getElementById('still');
  if (!img) return;
  var motion = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  var conn = navigator.connection;
  var still = false;
  try { still = localStorage.getItem('studio-still') === '1'; } catch (e) {}
  var clip = null, seen = false;

  function korea() {
    var k = new Date(Date.now() + 9 * 3600000);
    var h = k.getUTCHours(), d = k.getUTCDay();
    var hh = String(h).padStart(2, '0') + ':' + String(k.getUTCMinutes()).padStart(2, '0');
    if (d >= 1 && d <= 5 && h >= 9 && h < 18) return '지금 한국 ' + hh + ' · 본업 중이에요';
    if (h >= 2 && h < 7) return '지금 한국 ' + hh + ' · 작업실 불 꺼짐';
    return '지금 한국 ' + hh + ' · 작업실 불 켜짐';
  }
  function canMove() { return !still && !motion.matches && !(conn && conn.saveData) && !document.hidden && seen; }
  function sync() {
    if (now) now.textContent = korea();
    if (btn) btn.hidden = motion.matches || !!(conn && conn.saveData);
    if (!canMove()) { if (clip) { clip.pause(); clip.hidden = true; } return; }
    if (!clip) {
      clip = document.createElement('video');
      clip.muted = clip.defaultMuted = clip.loop = clip.playsInline = true;
      clip.setAttribute('aria-hidden', 'true');
      clip.poster = img.src;
      clip.addEventListener('error', function () { clip.remove(); clip = null; }, { once: true });
      clip.src = img.src.replace(/\.jpg(\?.*)?$/, '.mp4');
      img.after(clip);
    }
    clip.hidden = false;
    var p = clip.play(); if (p && p.catch) p.catch(function () {});
  }
  if (btn) {
    btn.textContent = still ? '움직임 켜기' : '움직임 끄기';
    btn.addEventListener('click', function () {
      still = !still;
      try { localStorage.setItem('studio-still', still ? '1' : '0'); } catch (e) {}
      btn.textContent = still ? '움직임 켜기' : '움직임 끄기';
      sync();
    });
  }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { seen = es[0].isIntersecting; sync(); }).observe(img.parentNode);
  }
  sync();
  setInterval(sync, 60000);
  document.addEventListener('visibilitychange', sync);
  if (motion.addEventListener) motion.addEventListener('change', sync);
})();
