/* 카드뉴스 자동 넘김: 화면에 보이면 시작, 멈춤·이전·다음 버튼, 손으로 넘기면 멈춤 */
document.querySelectorAll('.cards').forEach(function (box) {
  var im = box.querySelectorAll('img'), n = im.length, i = 0, timer, seen = false;
  var playing = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  var bar = document.createElement('div'); bar.className = 'card-ctl';
  bar.innerHTML = '<button type="button" data-a="prev" aria-label="이전 카드">‹</button><button type="button" data-a="play"></button><button type="button" data-a="next" aria-label="다음 카드">›</button><span></span>';
  box.after(bar);
  var hint = bar.nextElementSibling; if (hint && hint.className === 'hint') hint.remove();
  var play = bar.querySelector('[data-a=play]'), num = bar.querySelector('span');
  function show() { num.textContent = (i + 1) + ' / ' + n; play.textContent = playing ? '멈춤' : '자동 넘김'; }
  function go(k, smooth) { i = (k + n) % n; box.scrollTo({ left: im[i].offsetLeft - im[0].offsetLeft, behavior: smooth && i ? 'smooth' : 'auto' }); show(); }
  function next() { clearTimeout(timer); if (!playing || !seen) return; timer = setTimeout(function () { go(i + 1, true); next(); }, Number(im[i].dataset.s || 5.5) * 1000); }
  function stop() { playing = false; clearTimeout(timer); show(); }
  bar.addEventListener('click', function (e) {
    var a = e.target.dataset.a; if (!a) return;
    if (a === 'play') { playing = !playing; show(); next(); } else { stop(); go(i + (a === 'next' ? 1 : -1), true); }
  });
  ['touchstart', 'wheel', 'keydown'].forEach(function (t) { box.addEventListener(t, function (e) { if (t === 'wheel' && Math.abs(e.deltaX) < Math.abs(e.deltaY)) return; stop(); }, { passive: true }); });
  box.addEventListener('scroll', function () { if (playing) return; i = Math.round(box.scrollLeft / im[0].offsetWidth); show(); }, { passive: true });
  new IntersectionObserver(function (x) { seen = x[0].isIntersecting; next(); }, { threshold: .5 }).observe(box);
  show();
});
