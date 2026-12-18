'use strict';
(()=>{
const hdr=document.getElementById('bar');
const solid=()=>hdr.classList.toggle('solid',scrollY>40);solid();addEventListener('scroll',solid,{passive:true});
// 폰 메뉴
const mbtn=document.getElementById('menu-btn'),shut=()=>{hdr.classList.remove('open');mbtn.setAttribute('aria-expanded','false');mbtn.setAttribute('aria-label','메뉴 열기')};
mbtn.addEventListener('click',e=>{const on=hdr.classList.toggle('open');mbtn.setAttribute('aria-expanded',on);mbtn.setAttribute('aria-label',on?'메뉴 닫기':'메뉴 열기');if(on&&e.detail===0)document.querySelector('#menu a').focus()});
document.getElementById('menu').addEventListener('click',e=>{if(e.target.closest('a'))shut()});
addEventListener('keydown',e=>{if(e.key==='Escape'&&hdr.classList.contains('open')){shut();mbtn.focus()}});
const away=e=>{if(hdr.classList.contains('open')&&!hdr.contains(e.target))shut()};document.addEventListener('pointerdown',away);document.addEventListener('click',away);
matchMedia('(min-width:861px)').addEventListener('change',shut);

const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const hero=document.querySelector('.film'),film=hero.querySelector('video'),deck=document.getElementById('deck'),mb=document.getElementById('motion');
const cards=[...deck.querySelectorAll('.card')],ticks=[...deck.querySelectorAll('.ticks button')];
const autos=[...document.querySelectorAll('video[data-auto]')],inview=new Set();
const DUR=4600;let at=0,timer=0,seen=false;
const still=()=>document.body.classList.contains('still');
const hold=()=>still()||document.hidden||!seen||!!deck.querySelector(':focus-visible');
const play=v=>v.play().catch(()=>{});
function setStill(on){document.body.classList.toggle('still',on);mb.setAttribute('aria-pressed',on);mb.textContent=on?'움직임 다시 재생':'움직임 멈추기'}
function show(i){
  const prev=cards[at];at=(i+cards.length)%cards.length;
  cards.forEach((c,k)=>{c.classList.remove('on','was');c.tabIndex=k===at?0:-1});if(prev!==cards[at])prev.classList.add('was');
  cards[at].classList.add('on');
  ticks.forEach((t,k)=>{t.classList.toggle('done',k<at);t.classList.remove('on');if(k===at)t.setAttribute('aria-current','true');else t.removeAttribute('aria-current')});
  void ticks[at].offsetWidth;ticks[at].classList.add('on');
  sync()}
// 지금 상태에 맞춰 영상·타이머를 한곳에서 맞춘다
function sync(){
  clearTimeout(timer);const off=still()||document.hidden;
  if(off||!seen)film.pause();else play(film);
  cards.forEach((c,k)=>{const v=c.querySelector('video');if(!v)return;if(k===at&&!off&&seen)play(v);else v.pause()});
  autos.forEach(v=>{if(!off&&inview.has(v))play(v);else v.pause()});
  if(!hold())timer=setTimeout(()=>show(at+1),DUR)}
deck.style.setProperty('--dur',DUR+'ms');
ticks.forEach((t,k)=>t.addEventListener('click',()=>show(k)));
deck.addEventListener('focusin',sync);deck.addEventListener('focusout',()=>setTimeout(sync,0));
new IntersectionObserver(es=>{const was=seen;seen=es[es.length-1].isIntersecting;if(seen&&!was&&!still())show(at);else sync()}).observe(hero);
const vo=new IntersectionObserver(es=>{es.forEach(e=>{if(e.intersectionRatio>=.5)inview.add(e.target);else inview.delete(e.target)});sync()},{threshold:[0,.5,1]});
autos.forEach(v=>vo.observe(v));
document.addEventListener('visibilitychange',sync);
if(calm){film.removeAttribute('autoplay');setStill(true)}
show(0);
mb.addEventListener('click',()=>{const on=!still();setStill(on);if(on)sync();else show(at)});
})();
