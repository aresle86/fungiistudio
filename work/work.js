/* Fungii Studio · the readable site (work/), v2: the film roll, Saigon time, the version switch, NEW marks,
   the shelf filter, hover previews and the in-page player. The pages read fine without this file. */
(function(){
  var F=window.FUNGII||{},byId={};(F.work||[]).forEach(function(it){byId[it.id]=it;});
  var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));};
  var REDUCE=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FINE=window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)').matches;
  var pad=function(n){return (n<10?'0':'')+n;};
  var isNew=function(id){var it=byId[id];return !!(it&&F.isNew&&F.isNew(it));};
  var store=function(k,v){try{localStorage.setItem(k,v);}catch(e){}};

  // which version this visitor picked with the switch: the home page opens that one next time
  $$('[data-ver]').forEach(function(a){a.addEventListener('click',function(){store('fg-ver',a.getAttribute('data-ver'));});});

  // sent here because the 3D site could not run in this browser
  try{var why=sessionStorage.getItem('fg-lite');var lb=document.querySelector('.lite');if(why&&lb){lb.hidden=false;sessionStorage.removeItem('fg-lite');}}catch(e){}

  // studio time, Saigon (the bar) and today's date on the mail note
  var clock=document.querySelector('.clock'),day=document.querySelector('.day');
  var tick=function(){try{var parts={};new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Ho_Chi_Minh',weekday:'short',day:'numeric',month:'short',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).forEach(function(p){parts[p.type]=p.value;});
      if(clock)clock.textContent=parts.weekday+' '+parts.day+' '+parts.month+', Saigon, '+parts.hour+':'+parts.minute;
      if(day)day.innerHTML='<b>'+parts.weekday+'</b>'+parts.day;}catch(e){}};
  tick();setInterval(tick,20000);

  // NEW marks: anything added since this visitor's last visit (first visit: the last three weeks)
  $$('[data-id]').forEach(function(el){$$('.nw',el).forEach(function(n){n.hidden=!isNew(el.getAttribute('data-id'));});});
  var fresh=document.querySelector('.fresh');
  if(fresh){var list=(F.byNewest?F.byNewest(F.work||[]):(F.work||[])).filter(function(it){return F.isNew&&F.isNew(it);});
    if(list.length&&F.returning){fresh.hidden=false;var a=document.createElement('a');a.href=encodeURIComponent(list[0].id)+'.html';a.textContent=list[0].title;
      fresh.textContent=(list.length>1?list.length+' new films since your last visit, starting with ':'New since your last visit: ');fresh.appendChild(a);}}

  // 1 · the film roll: scroll (or click an empty spot) and the next film takes the screen
  var roll=document.querySelector('.roll');
  if(roll){
    var slides=$$('.slide',roll),items=$$('.names li',roll),now=roll.querySelector('.now'),ci=roll.querySelector('.ci'),ct=roll.querySelector('.ct'),N=slides.length,cur=-1,STEP=.62;
    roll.style.height='calc(100vh + '+(N*STEP*100)+'vh)';
    var vid=function(i){var s=slides[i];if(!s||REDUCE)return null;var v=s.querySelector('video');
      if(!v){v=document.createElement('video');v.muted=true;v.loop=true;v.playsInline=true;v.setAttribute('playsinline','');v.setAttribute('muted','');v.preload='auto';v.src=s.getAttribute('data-loop');s.appendChild(v);}return v;};
    var set=function(i){if(i===cur)return;var was=cur;cur=i;
      slides.forEach(function(s,k){s.classList.toggle('on',k===i);var v=s.querySelector('video');if(v&&k!==i)v.pause();});
      var v=vid(i);if(v){var p=v.play();if(p&&p.catch)p.catch(function(){});}
      vid(i+1);
      items.forEach(function(li,k){li.classList.toggle('past',k<=i);});
      var a=items[i].querySelector('a');now.textContent=a.textContent;now.href=a.getAttribute('href');
      if(was>=0){now.classList.remove('swap');void now.offsetWidth;now.classList.add('swap');}
      ci.textContent=pad(i+1)+' / '+pad(N);ct.textContent=a.getAttribute('data-cap')||'';};
    var top0=function(){return roll.getBoundingClientRect().top+scrollY;};
    var onScroll=function(){var r=roll.getBoundingClientRect(),p=-r.top/(innerHeight*STEP);set(Math.max(0,Math.min(N-1,Math.floor(p))));
      document.body.classList.toggle('onroll',r.bottom>60);};
    addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
    var pd=null;
    roll.addEventListener('pointerdown',function(e){pd={x:e.clientX,y:e.clientY,t:Date.now()};});
    roll.addEventListener('click',function(e){if(e.target.closest('a,button'))return;if(pd&&(Math.abs(e.clientX-pd.x)>8||Math.abs(e.clientY-pd.y)>8||Date.now()-pd.t>600))return;
      var y=cur+1<N?top0()+(cur+1)*innerHeight*STEP+2:top0()+roll.offsetHeight-innerHeight*.15;
      scrollTo({top:y,behavior:REDUCE?'auto':'smooth'});});
    roll.style.cursor='pointer';
  }

  // the name in the footer runs exactly edge to edge
  var mark=document.querySelector('.mark');
  var fit=function(){if(!mark)return;mark.style.fontSize='';var sp=mark.firstElementChild,w=sp?sp.getBoundingClientRect().width:0,W=mark.clientWidth;if(w&&W){var fs=parseFloat(getComputedStyle(mark).fontSize);mark.style.fontSize=(fs*W/w*.995)+'px';}};
  if(mark){fit();addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);}

  // 3 · shelf filter on the work feed
  var chips=$$('.chips button'),cards=$$('.grid > li');
  var setShelf=function(k){chips.forEach(function(c){c.setAttribute('aria-pressed',String(c.getAttribute('data-k')===k));});
    cards.forEach(function(li){var s=li.getAttribute('data-shelf');li.hidden=!(k==='all'||s===k);});};
  chips.forEach(function(c){c.addEventListener('click',function(){setShelf(c.getAttribute('data-k'));});});
  if(location.hash==='#client'||location.hash==='#originals')setShelf(location.hash==='#client'?'client':'orig');

  // hover a card to play its silent loop (mouse only, and not for people who asked for less motion)
  if(FINE&&!REDUCE)$$('.card[data-loop]').forEach(function(c){var v=null,th=c.querySelector('.th');
    c.addEventListener('mouseenter',function(){if(!v){v=document.createElement('video');v.muted=true;v.loop=true;v.playsInline=true;v.setAttribute('playsinline','');v.preload='auto';v.src=c.getAttribute('data-loop');th.insertBefore(v,th.querySelector('.flag'));}var p=v.play();if(p&&p.catch)p.catch(function(){});});
    c.addEventListener('mouseleave',function(){if(v)v.pause();});});

  // a film's page: the silent loop plays in place; Watch plays the full film from YouTube on our own site
  $$('.media video').forEach(function(v){if(REDUCE){v.removeAttribute('autoplay');v.pause();}});
  var OWN=/(^|\.)fungiistudio\.com$/.test(location.hostname)||/^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  $$('.media .watch[data-yt]').forEach(function(b){if(!OWN)return;b.addEventListener('click',function(e){e.preventDefault();var m=b.closest('.media'),fr=m.querySelector('.frame')||m,id=b.getAttribute('data-yt');
    var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(id)+'?autoplay=1&rel=0&playsinline=1&modestbranding=1';f.title=b.getAttribute('data-title')||'Film';
    f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;fr.innerHTML='';fr.appendChild(f);b.remove();});});
})();
