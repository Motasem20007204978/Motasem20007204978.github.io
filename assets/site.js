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

(function(){
  var set=[],i=0,box=null,img;
  function show(n){i=(n+set.length)%set.length;img.src=set[i];}
  function close(){if(box){box.remove();box=null;}}
  document.addEventListener('click',function(e){
    var t=e.target.closest&&e.target.closest('img.zoom,.pj figure img'); if(!t) return;
    var scope=t.closest('article,.wide,.shots')||document;
    set=[];scope.querySelectorAll(scope.querySelector('.gal')?'.gal img':'img').forEach(function(x){var u=x.getAttribute('src');if(set.indexOf(u)<0)set.push(u);});
    var src=t.getAttribute('src'); if(set.indexOf(src)<0)set=[src];
    box=document.createElement('div');box.className='lb';box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');
    box.innerHTML='<button class="pv" aria-label="Previous">‹</button><img alt=""><button class="nx" aria-label="Next">›</button>';
    img=box.querySelector('img');show(set.indexOf(src));
    box.onclick=function(ev){var c=ev.target.className;if(c==='pv')show(i-1);else if(c==='nx')show(i+1);else close();};
    document.body.appendChild(box);
  });
  document.addEventListener('keydown',function(e){if(!box)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1);});
})();
