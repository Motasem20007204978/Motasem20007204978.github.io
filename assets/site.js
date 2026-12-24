(function(){
  var d=document.documentElement; d.classList.add('js');
  // sticky header border once the page scrolls
  var nav=document.querySelector('.nav');
  if(nav){var f=function(){nav.classList.toggle('is-stuck',window.scrollY>8)};f();window.addEventListener('scroll',f,{passive:true});}
  // turn empty image placeholders into title covers
  document.querySelectorAll('.card .ph').forEach(function(ph){
    var card=ph.closest('.card'), h=card&&card.querySelector('h3'); if(!h) return;
    var stack=card.querySelector('div[style*="font-size:13px"]');
    var skip=['منصة','نظام','تطبيق','واجهة','مشاريع','إدارة','توثيق','platform','system','app','api','management','the'];
    var w=h.textContent.trim().split(/\s+/).filter(function(x){return skip.indexOf(x.toLowerCase())<0});
    var t=(w[0]||h.textContent.trim()).replace(/^ال(?=..)/,'');
    ph.setAttribute('aria-hidden','true');
    ph.innerHTML='<span class="cover"><i>'+t.charAt(0)+'</i><small></small></span>';
    if(stack) ph.querySelector('small').textContent=stack.textContent.trim();
  });
  // reveal sections as they enter the viewport
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var els=document.querySelectorAll('.card,.rv-wrap,h2');
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px'});
  els.forEach(function(el){ if(el.getBoundingClientRect().top>innerHeight){el.classList.add('reveal');io.observe(el);} });
})();
