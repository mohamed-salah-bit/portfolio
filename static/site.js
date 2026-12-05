(function(){
var d=document;d.documentElement.classList.remove('no-js');
var h=d.querySelector('.hdr');function sc(){h.classList.toggle('scrolled',window.scrollY>20)}sc();addEventListener('scroll',sc,{passive:true});
var mb=d.querySelector('.menu-btn'),nv=d.querySelector('.hdr nav');if(mb)mb.addEventListener('click',function(){var o=nv.classList.toggle('open');mb.setAttribute('aria-expanded',o)});
var rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
var els=[].slice.call(d.querySelectorAll('.rv'));
if(!('IntersectionObserver' in window)||rm){els.forEach(function(e){e.classList.add('in')})}
else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=els.indexOf(e.target);e.target.style.transitionDelay=((i%4)*70)+'ms';e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});els.forEach(function(e){io.observe(e)})}
// counters
d.querySelectorAll('[data-count]').forEach(function(el){var t=+el.dataset.count;
 if(rm||!('IntersectionObserver' in window)){el.textContent=t;return}
 el.textContent='0';var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){o.disconnect();var s=null;(function f(ts){s=s||ts;var p=Math.min((ts-s)/1400,1);el.textContent=Math.round(t*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)})(performance.now())}},{threshold:.6});o.observe(el)});
// lightbox
var tabs=d.querySelectorAll('.tab');tabs.forEach(function(t){t.addEventListener('click',function(){tabs.forEach(function(x){x.classList.remove('on')});t.classList.add('on');var f=t.dataset.f;d.querySelectorAll('.tile').forEach(function(e){e.classList.toggle('hide',f!=='all'&&e.dataset.cat!==f)})})});
var all=[].slice.call(d.querySelectorAll('[data-lb]')),items=all;
if(items.length){var lb=d.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');
 lb.innerHTML='<button class="x" aria-label="Close">&times;</button><button class="p" aria-label="Previous">&lsaquo;</button><button class="n" aria-label="Next">&rsaquo;</button><div class="ct"></div><figure><img alt=""><figcaption></figcaption></figure>';
 d.body.appendChild(lb);var im=lb.querySelector('img'),cp=lb.querySelector('figcaption'),ctr=lb.querySelector('.ct'),cur=0,last;
 function show(i){cur=(i+items.length)%items.length;var a=items[cur];im.src=a.dataset.lb;im.alt=a.dataset.cap||'';cp.innerHTML=(a.dataset.catname?'<small>'+a.dataset.catname+'</small>':'')+(a.dataset.cap||'');ctr.textContent=(cur+1)+' / '+items.length}
 function open(i){last=d.activeElement;show(i);lb.classList.add('open');d.body.style.overflow='hidden';lb.querySelector('.x').focus()}
 function close(){lb.classList.remove('open');d.body.style.overflow='';if(last)last.focus()}
 all.forEach(function(a){a.addEventListener('click',function(){items=all.filter(function(e){return !e.classList.contains('hide')});open(items.indexOf(a))})});
 lb.querySelector('.x').onclick=close;lb.querySelector('.p').onclick=function(){show(cur-1)};lb.querySelector('.n').onclick=function(){show(cur+1)};
 lb.addEventListener('click',function(e){if(e.target===lb)close()});
 addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)})}
})();
