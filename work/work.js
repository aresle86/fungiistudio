/* Fungii Studio · readable pages (work/): NEW marks, shelf filter, hover previews, the film player.
   The pages are complete without this file; it only adds the live parts. */
(function(){
  var F=window.FUNGII||{},byId={};(F.work||[]).forEach(function(it){byId[it.id]=it;});
  var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));};
  var REDUCE=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FINE=window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)').matches;
  var isNew=function(id){var it=byId[id];return !!(it&&F.isNew&&F.isNew(it));};

  // sent here because the 3D site could not run in this browser
  try{var why=sessionStorage.getItem('fg-lite');var b=document.querySelector('.lite');if(why&&b){b.hidden=false;sessionStorage.removeItem('fg-lite');}}catch(e){}

  // NEW marks: anything added since this visitor's last visit (first visit: the last three weeks)
  $$('[data-id]').forEach(function(el){var n=el.querySelector('.nw');if(n)n.hidden=!isNew(el.getAttribute('data-id'));});
  var fresh=document.querySelector('.fresh');
  if(fresh){var list=(F.byNewest?F.byNewest(F.work||[]):(F.work||[])).filter(function(it){return F.isNew&&F.isNew(it);});
    if(list.length&&F.returning){fresh.hidden=false;var a=document.createElement('a');a.href=encodeURIComponent(list[0].id)+'.html';a.textContent=list[0].title;
      fresh.textContent=(list.length>1?list.length+' new films since your last visit, starting with ':'New since your last visit: ');fresh.appendChild(a);}}

  // shelf filter on the work page
  var chips=$$('.chips button'),cards=$$('.grid > li');
  var setShelf=function(k){chips.forEach(function(c){c.setAttribute('aria-pressed',String(c.getAttribute('data-k')===k));});
    cards.forEach(function(li){var s=li.getAttribute('data-shelf');li.hidden=!(k==='all'||s===k);});};
  chips.forEach(function(c){c.addEventListener('click',function(){setShelf(c.getAttribute('data-k'));});});
  if(location.hash==='#client'||location.hash==='#originals')setShelf(location.hash==='#client'?'client':'orig');

  // hover a card to play its silent loop (mouse only, and not for people who asked for less motion)
  if(FINE&&!REDUCE)$$('.card[data-loop]').forEach(function(c){var v=null,th=c.querySelector('.th');
    c.addEventListener('mouseenter',function(){if(!v){v=document.createElement('video');v.muted=true;v.loop=true;v.playsInline=true;v.setAttribute('playsinline','');v.preload='auto';v.src=c.getAttribute('data-loop');th.insertBefore(v,th.querySelector('.nw'));}var p=v.play();if(p&&p.catch)p.catch(function(){});});
    c.addEventListener('mouseleave',function(){if(v)v.pause();});});

  // a film's page: the silent loop plays in place; Watch plays the full film from YouTube on our own site
  $$('.media video').forEach(function(v){if(REDUCE){v.removeAttribute('autoplay');v.pause();}});
  var OWN=/(^|\.)fungiistudio\.com$/.test(location.hostname)||/^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  $$('.media .btn[data-yt]').forEach(function(b){if(!OWN)return;b.addEventListener('click',function(e){e.preventDefault();var m=b.closest('.media'),id=b.getAttribute('data-yt');
    var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(id)+'?autoplay=1&rel=0&playsinline=1&modestbranding=1';f.title=b.getAttribute('data-title')||'Film';
    f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;m.innerHTML='';m.appendChild(f);});});
})();
