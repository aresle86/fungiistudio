/* Fungii Studio · the readable site (work/), v2: the film roll, Saigon time, the version switch, NEW marks,
   the shelf filter, hover previews and the in-page player. The pages read fine without this file. */
(function(){
  document.documentElement.classList.add('js');
  var F=window.FUNGII||{},byId={};(F.work||[]).forEach(function(it){byId[it.id]=it;});
  var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));};
  var REDUCE=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FINE=window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)').matches;
  var pad=function(n){return (n<10?'0':'')+n;};
  var isNew=function(id){var it=byId[id];return !!(it&&F.isNew&&F.isNew(it));};
  var store=function(k,v){try{localStorage.setItem(k,v);}catch(e){}};
  // the full films are on YouTube; its player only plays inside our own site, elsewhere we show the silent clip
  var OWN=true;  // the full film always plays from YouTube in place
  var ytId=function(u){var m=/(?:youtu\.be\/|v=|shorts\/|embed\/)([\w-]{11})/.exec(u||'');return m?m[1]:'';};
  var ytSrc=function(id,mute){return 'https://www.youtube-nocookie.com/embed/'+encodeURIComponent(id)+'?autoplay=1&rel=0&playsinline=1&modestbranding=1'+(mute?'&mute=1':'');};
  // 0 · momentum, as on Bennett & Clive (the way Lenis does it): on a desktop the wheel moves a target and the
  // page glides after it; phones keep their own native momentum. The motion further down reads the glide's speed.
  var cl=function(x,a,b){return x<a?a:x>b?b:x;};
  var SMOOTH=!REDUCE&&FINE,GL={y:0,t:0,id:0,on:false};
  var maxY=function(){return Math.max(0,document.documentElement.scrollHeight-innerHeight);};
  // one beat for everything that moves with the page: the glide, the film roll, the type and the pictures are all
  // worked out in the same frame from the same scroll position, so nothing trails a frame behind anything else
  var SUBS=[],TK={run:false,last:-1,idle:0,t:0};
  var beat=function(now){var dt=TK.t?Math.min(50,now-TK.t):16.7;TK.t=now;
    if(GL.on){var d=GL.t-GL.y;if(Math.abs(d)<.5){GL.y=GL.t;GL.on=false;}else GL.y+=d*(1-Math.exp(-dt/140));scrollTo(0,GL.y);}
    var y=scrollY,busy=GL.on||y!==TK.last;TK.last=y;
    for(var i=0;i<SUBS.length;i++)if(SUBS[i](y,dt))busy=true;
    TK.idle=busy?0:TK.idle+1;
    if(TK.idle<3)requestAnimationFrame(beat);else{TK.run=false;TK.t=0;}};
  var kickBeat=function(){if(!TK.run){TK.run=true;TK.idle=0;requestAnimationFrame(beat);}};
  addEventListener('scroll',kickBeat,{passive:true});
  var glideTo=function(y){if(!SMOOTH){scrollTo({top:y,behavior:REDUCE?'auto':'smooth'});return;}
    if(!GL.on){GL.y=scrollY;GL.on=true;}GL.t=cl(y,0,maxY());kickBeat();};
  var glideStop=function(){GL.on=false;GL.y=GL.t=scrollY;};
  if(SMOOTH){
    addEventListener('wheel',function(e){if(e.ctrlKey||e.defaultPrevented)return;
      var t=e.target;if(t&&t.closest&&t.closest('.pl,.mnav,textarea,select'))return;
      if(Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
      e.preventDefault();var dy=e.deltaY*(e.deltaMode===1?32:e.deltaMode===2?innerHeight:1);
      if(!GL.on)GL.t=scrollY;glideTo(GL.t+dy);},{passive:false});
    addEventListener('keydown',function(e){if(/^(Arrow|Page|Home|End)/.test(e.key)||e.key===' ')glideStop();});
    addEventListener('pointerdown',function(e){if(e.clientX>=document.documentElement.clientWidth)glideStop();});  // the scrollbar
    addEventListener('resize',function(){if(GL.on)GL.t=cl(GL.t,0,maxY());});
    document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a||e.defaultPrevented)return;
      var id=a.getAttribute('href').slice(1),el=id&&document.getElementById(id);if(!el)return;
      e.preventDefault();glideTo(el.getBoundingClientRect().top+scrollY);if(history.replaceState)history.replaceState(null,'','#'+id);});
  }
  // phones: the top bar hides while scrolling down and comes back, on a black band, when scrolling up
  (function(){var bar=document.querySelector('.top'),mq=window.matchMedia&&matchMedia('(max-width:720px)');if(!bar||!mq)return;
    var last=scrollY,acc=0;
    SUBS.push(function(y){if(!mq.matches){if(bar.classList.contains('hid')||bar.classList.contains('solid')){bar.classList.remove('hid','solid');}last=y;return false;}
      var d=y-last;last=y;if(document.body.classList.contains('mopen')){bar.classList.remove('hid');return false;}
      if(y<40){bar.classList.remove('hid','solid');acc=0;return false;}
      acc=(acc>0)===(d>0)?acc+d:d;   // only a real change of direction counts, not a jitter
      if(acc>12)bar.classList.add('hid');else if(acc<-12){bar.classList.remove('hid');bar.classList.add('solid');}
      return false;});})();
  var COLORS=['#FF55BB','#F2FFA0','#6EE8FF','#2BD1B0','#FFB8B0','#FF4F33','#0096E8'];  // the Fungii palette: pink, lime, cyan, teal, salmon, red, blue

  // which version this visitor picked with the switch: the home page opens that one next time
  $$('[data-ver]').forEach(function(a){a.addEventListener('click',function(){store('fg-ver',a.getAttribute('data-ver'));});});

  // sent here because the 3D site could not run in this browser
  try{var why=sessionStorage.getItem('fg-lite');var lb=document.querySelector('.lite');if(why&&lb){lb.hidden=false;sessionStorage.removeItem('fg-lite');}}catch(e){}

  // studio time, Saigon (the bar) and today's date on the mail note
  var clocks=$$('.clock'),day=document.querySelector('.day');
  var tick=function(){try{var parts={};new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Ho_Chi_Minh',weekday:'short',day:'numeric',month:'short',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).forEach(function(p){parts[p.type]=p.value;});
      clocks.forEach(function(c){c.textContent=parts.weekday+' '+parts.day+' '+parts.month+' · Saigon · '+parts.hour+':'+parts.minute;});
      if(day)day.innerHTML='<b>'+parts.weekday+'</b>'+parts.day;}catch(e){}};
  tick();setInterval(tick,20000);

  // the top bar stays as it is and only turns white where it would be hard to read: over the films, the black bands,
  // or a film still whose top is dark; over a pale still it stays black
  var bar0=document.querySelector('.top');
  var toneAt=function(){if(!bar0)return;var y=Math.max(8,Math.round(bar0.offsetHeight/2)),dark=false,els=document.elementsFromPoint?document.elementsFromPoint(innerWidth/2,y):[];
    for(var i=0;i<els.length;i++){var el=els[i];if(bar0.contains(el))continue;var t=el.closest('[data-tone]');dark=!!t&&t.getAttribute('data-tone')==='dark';break;}
    bar0.classList.toggle('dark',dark);};
  var toneQ=false;var toneSoon=function(){if(toneQ)return;toneQ=true;setTimeout(function(){toneQ=false;toneAt();},90);};
  addEventListener('scroll',toneSoon,{passive:true});addEventListener('resize',toneSoon);toneSoon();
  // how light the top of a still is (0 to 255), read once from the picture itself
  var lightTop=function(img,cb){var go=function(){try{var c=document.createElement('canvas');c.width=24;c.height=6;var x=c.getContext('2d');
      x.drawImage(img,0,0,img.naturalWidth,img.naturalHeight*.16,0,0,24,6);var d=x.getImageData(0,0,24,6).data,sum=0;
      for(var i=0;i<d.length;i+=4)sum+=.2126*d[i]+.7152*d[i+1]+.0722*d[i+2];cb(sum/(d.length/4));}catch(e){}};
    if(img.complete&&img.naturalWidth)go();else img.addEventListener('load',go,{once:true});};

  // the phone menu
  var mbtn=document.querySelector('.mbtn'),mnav=document.getElementById('mnav');
  if(mbtn&&mnav){var setM=function(open){mnav.hidden=!open;document.body.classList.toggle('mopen',open);mbtn.setAttribute('aria-expanded',String(open));mbtn.setAttribute('aria-label',open?'Close menu':'Menu');};
    mbtn.addEventListener('click',function(){setM(mnav.hidden);});
    $$('a',mnav).forEach(function(a){a.addEventListener('click',function(){setM(false);});});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!mnav.hidden)setM(false);});}

  // the name in the footer runs exactly edge to edge
  var mark=document.querySelector('.mark');
  var fit=function(){if(!mark)return;mark.style.fontSize='';var sp=mark.firstElementChild,w=sp?sp.getBoundingClientRect().width:0,W=mark.clientWidth;if(w&&W){var fs=parseFloat(getComputedStyle(mark).fontSize);mark.style.fontSize=(fs*W/w*.995)+'px';}};
  if(mark){fit();addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);}

  // NEW marks: anything added since this visitor's last visit (first visit: the last three weeks)
  $$('[data-id]').forEach(function(el){$$('.nw',el).forEach(function(n){n.hidden=!isNew(el.getAttribute('data-id'));});});
  var fresh=document.querySelector('.fresh');
  if(fresh){var list=(F.byNewest?F.byNewest(F.work||[]):(F.work||[])).filter(function(it){return F.isNew&&F.isNew(it);});
    if(list.length&&F.returning){fresh.hidden=false;var a=document.createElement('a');a.href=encodeURIComponent(list[0].id)+'.html';a.textContent=list[0].title;
      fresh.textContent=(list.length>1?list.length+' new films since your last visit, starting with ':'New since your last visit: ');fresh.appendChild(a);}}

  // 1 · the film roll, as on a film reel: as the page scrolls, the next picture wipes up over the last,
  // the names slide past the middle of the screen, and the one in the middle is the film on screen
  var roll=document.querySelector('.roll');
  if(roll){
    var slides=$$('.slide',roll),items=$$('.names li',roll),list=roll.querySelector('.names'),ci=roll.querySelector('.ci'),ct=roll.querySelector('.ct'),
      bar=roll.querySelector('.bar i'),note=roll.querySelector('.note'),N=slides.length,STEP=.7,want=0,shown=0,on=-1,H=0;
    var INN=slides.map(function(s){return s.querySelector('.in');});
    roll.style.height='calc(100vh + '+Math.round(N*STEP*100)+'vh)';
    var clamp=function(x,a,b){return x<a?a:x>b?b:x;},ease=function(t){return t*t*(3-2*t);};
    var vid=function(i){var s=slides[i];if(!s||REDUCE||!s.getAttribute('data-loop'))return null;var v=s.querySelector('video');
      if(!v){v=document.createElement('video');v.muted=true;v.loop=true;v.playsInline=true;v.setAttribute('playsinline','');v.setAttribute('muted','');v.preload='auto';v.src=s.getAttribute('data-loop');s.querySelector('.in').appendChild(v);}return v;};
    var fitK=[];
    var B=0;  // names are set at their real size (never scaled as a picture, which makes type look jagged)
    var measure=function(){var W=list.clientWidth||innerWidth;items.forEach(function(li,k){var t=li.style.transform;li.style.transform='none';li.style.fontSize='';
        if(k===0){H=li.offsetHeight;B=parseFloat(getComputedStyle(li).fontSize)||0;}fitK[k]=Math.min(1,W/Math.max(1,li.scrollWidth));li.style.transform=t;
        if(B)li.style.fontSize=(B*fitK[k]).toFixed(2)+'px';});};
    // names still to come stay full size; once a film has gone by, its name settles at a smaller size above
    // (set as a real font size each frame, never scaled as a picture, so the type stays sharp)
    var SMALL=.42,size=function(d){return d>=0?1:Math.max(SMALL,1+d*(1-SMALL));};
    var now=function(i){if(i===on)return;var was=on;on=i;
      slides.forEach(function(s,k){var v=s.querySelector('video');if(v&&k!==i&&k!==i+1)v.pause();});
      var v=vid(i);if(v){var pr=v.play();if(pr&&pr.catch)pr.catch(function(){});}
      vid(i+1);
      var a=items[i].querySelector('a');ci.textContent=pad(i+1)+' / '+pad(N);ct.textContent=a.getAttribute('data-cap')||'';
      items.forEach(function(li,k){li.classList.toggle('hl',k===i);if(k===i)li.setAttribute('aria-current','true');else li.removeAttribute('aria-current');});
      document.body.style.setProperty('--hl',COLORS[i%COLORS.length]);
      if(note){var fill=function(){note.querySelector('.nno').textContent=pad(i+1);note.querySelector('.nnt').textContent=a.textContent;
          note.querySelector('.nl').textContent=a.getAttribute('data-line')||'';var np=note.querySelector('.np');np.href=a.getAttribute('href');np.setAttribute('data-id',a.getAttribute('data-id'));
          if(a.hasAttribute('data-story'))np.setAttribute('data-story','1');else np.removeAttribute('data-story');note.classList.remove('swap');};
        if(REDUCE||was<0)fill();else{note.classList.add('swap');clearTimeout(note._t);note._t=setTimeout(fill,180);}}};
    var draw=function(p){
      slides.forEach(function(s,k){var inn=INN[k];
        if(k>0){var e=ease(clamp(p-(k-1),0,1));s.style.clipPath='inset('+((1-e)*100).toFixed(2)+'% 0 0 0)';
          inn.style.transform='translateY('+((1-e)*18).toFixed(2)+'%) scale('+(1.08-.08*e).toFixed(4)+')';}
        var past=clamp(p-k,0,1);if(past>0)inn.style.transform='translateY('+(-past*8).toFixed(2)+'%) scale('+(1+past*.06).toFixed(4)+')';
        else if(k===0)inn.style.transform='none';});
      if(!H)measure();
      var b=Math.floor(p),Y=[],S=[];for(var k=0;k<N;k++)S[k]=size(k-p);
      var F2=function(k){return S[k]*(fitK[k]||1)*H;};
      if(b<N){Y[b]=-(p-b)*F2(b);for(k=b+1;k<N;k++)Y[k]=Y[k-1]+F2(k-1);for(k=b-1;k>=0;k--)Y[k]=Y[k+1]-F2(k);}
      items.forEach(function(li,k){if(B)li.style.fontSize=(B*(fitK[k]||1)*S[k]).toFixed(2)+'px';li.style.transform='translate3d(0,'+Y[k].toFixed(1)+'px,0)';});
      if(bar)bar.style.width=(N>1?p/(N-1)*100:100).toFixed(2)+'%';
      now(clamp(Math.round(p),0,N-1));};
    // where the roll sits on the page is read once (and again on resize), never while scrolling
    var R0=0,RH=0,onr=null,drawn=-1;
    var place=function(){R0=roll.getBoundingClientRect().top+scrollY;RH=roll.offsetHeight;};
    var target=function(y){var on=R0+RH-y>60;if(on!==onr){onr=on;document.body.classList.toggle('onroll',on);}
      return clamp((y-R0)/(innerHeight*STEP),0,N-1);};
    SUBS.push(function(y){want=target(y);var d=want-shown;
      shown=REDUCE||SMOOTH||Math.abs(d)<.0015?want:shown+d*.16;   // with the glide the page is already smooth: no second lag
      if(shown!==drawn){drawn=shown;draw(shown);}return shown!==want;});
    addEventListener('resize',function(){place();measure();drawn=-1;kickBeat();});
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){place();measure();drawn=-1;kickBeat();});
    items.forEach(function(li){li.style.top='0';});slides.forEach(function(s,k){s.style.zIndex=k;});
    place();want=shown=target(scrollY);draw(shown);drawn=shown;
    var top0=function(){return roll.getBoundingClientRect().top+scrollY;},pd=null;
    roll.addEventListener('pointerdown',function(e){pd={x:e.clientX,y:e.clientY,t:Date.now()};});
    roll.addEventListener('click',function(e){if(e.target.closest('a,button'))return;if(pd&&(Math.abs(e.clientX-pd.x)>8||Math.abs(e.clientY-pd.y)>8||Date.now()-pd.t>600))return;
      var nx=Math.floor(want+.02)+1,y=nx<N?top0()+nx*innerHeight*STEP+2:top0()+roll.offsetHeight-innerHeight*.15;
      glideTo(y);});
    roll.style.cursor='pointer';
  }

  // 3 · shelf filter on the work feed
  var chips=$$('.chips button'),cards=$$('.grid > li');
  var setShelf=function(k){chips.forEach(function(c){c.setAttribute('aria-pressed',String(c.getAttribute('data-k')===k));});
    cards.forEach(function(li){var s=li.getAttribute('data-shelf');li.hidden=!(k==='all'||s===k);});};
  chips.forEach(function(c){c.addEventListener('click',function(){setShelf(c.getAttribute('data-k'));});});

  // 3b · the type and the pictures move with that momentum: lines of the big headings drift sideways as they pass
  // and spread apart while the page is moving, the pictures sit a little deeper than their frames (parallax), and
  // the columns of the film grid trail one another, so the page settles like something with weight
  if(!REDUCE){
    // positions are measured once (and on resize, font load or a filter change); while scrolling nothing is measured
    var MO={last:null,v:0},drift=[],cells=[],ths=[],rows=[];
    var collect=function(){var y0=scrollY;drift=[];
      $$('[data-rv="lines"]').forEach(function(h){var k=0;$$(':scope > span',h).forEach(function(c){if(c.classList.contains('sub'))return;
        if(getComputedStyle(c).display==='inline')c.style.display='block';drift.push({el:c,dir:k%2?1:-1,k:k,say:!!c.closest('.sayh'),A:k===1?.08:.11});k++;});});
      $$('h2[data-rv]:not([data-rv="lines"])').forEach(function(h){drift.push({el:h,dir:-1,k:0});});
      // each line may only drift into the room it has, so nothing is ever cut at the edge of the page
      var cap=innerWidth*.06;drift.forEach(function(d){d.el.style.transform='';d.el.style.willChange='transform';});
      drift.forEach(function(d){var sec=d.el.closest('section')||document.body,sr=sec.getBoundingClientRect(),
        rg=document.createRange();rg.selectNodeContents(d.el);var tr=rg.getBoundingClientRect?rg.getBoundingClientRect():d.el.getBoundingClientRect(),br=d.el.getBoundingClientRect();
        d.L=cl(tr.left-sr.left-6,0,cap);d.R=cl(sr.right-tr.right-6,0,cap);d.top=br.top+y0;d.h=br.height;});
      var cs=$$('.grid > li').filter(function(li){return !li.hidden;}),xs=[];
      cs.forEach(function(li){li.style.transform='';var x=li.offsetLeft;if(xs.indexOf(x)<0)xs.push(x);});xs.sort(function(a,b){return a-b;});
      cells=cs.map(function(li){return {el:li,k:xs.indexOf(li.offsetLeft),y:null};});
      ths=$$('.th').filter(function(t){return t.offsetParent;}).map(function(t){var r=t.getBoundingClientRect();
        return {el:t,top:r.top+y0,h:r.height,p:null};});
      rows=$$('.does .drow').map(function(r){r.style.transform='';var b=r.parentNode.getBoundingClientRect();
        return {el:r,dir:+r.getAttribute('data-dir')||-1,top:b.top+y0,h:b.height,w:r.scrollWidth};});
      MO.last=null;};
    SUBS.push(function(y,dt){var vh=innerHeight,dv=MO.last===null?0:y-MO.last;MO.last=y;
      MO.v+=(cl(dv*16.7/dt,-80,80)-MO.v)*.18;if(Math.abs(MO.v)<.03)MO.v=0;var v=MO.v;
      drift.forEach(function(d){var top=d.top-y;if(top+d.h<-120||top>vh+120)return;var p=cl((top+d.h/2-vh/2)/vh,-1,1),q=d.dir*p,x=q>0?q*d.R:q*d.L;
        // 'AI film. Properly directed.' slides further and both ways, lines against each other, even past the edge of the page
        if(d.say)x=-q*d.A*innerWidth;
        d.el.style.transform='translate3d('+x.toFixed(1)+'px,'+cl(v*d.k*.7,-36,36).toFixed(1)+'px,0)';});
      cells.forEach(function(c){if(!c.k)return;var ty=Math.round(cl(v*c.k*.9,-60,60)*2)/2;if(ty===c.y)return;c.y=ty;
        c.el.style.transform=ty?'translate3d(0,'+ty+'px,0)':'';});
      ths.forEach(function(t){var top=t.top-y;if(top+t.h<0||top>vh)return;var p=(cl((top+t.h/2-vh/2)/vh,-1.2,1.2)*-5).toFixed(2);if(p===t.p)return;t.p=p;
        $$('img,video',t.el).forEach(function(m){m.style.translate='0 '+p+'%';});});
      // the two lines of what we do slide in opposite directions while the band crosses the screen
      rows.forEach(function(r){var pr=cl((y+vh-r.top)/(vh+r.h),0,1),span=Math.max(0,r.w-innerWidth)*.5,
        x=r.dir<0?-pr*span:-(1-pr)*span;r.el.style.transform='translate3d('+x.toFixed(1)+'px,0,0)';});
      return v!==0;});
    var remeasure=function(){collect();kickBeat();};
    remeasure();
    addEventListener('resize',remeasure);
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(remeasure);
    addEventListener('load',remeasure);
    chips.forEach(function(c){c.addEventListener('click',remeasure);});
  }
  if(location.hash==='#client'||location.hash==='#originals')setShelf(location.hash==='#client'?'client':'orig');

  // hover a card to play its silent loop (mouse only, and not for people who asked for less motion)
  if(FINE&&!REDUCE)$$('.card[data-loop]').forEach(function(c){var v=null,th=c.querySelector('.th');
    c.addEventListener('mouseenter',function(){if(!v){v=document.createElement('video');v.muted=true;v.loop=true;v.playsInline=true;v.setAttribute('playsinline','');v.preload='auto';v.src=c.getAttribute('data-loop');th.insertBefore(v,th.querySelector('.flag'));}var p=v.play();if(p&&p.catch)p.catch(function(){});});
    c.addEventListener('mouseleave',function(){if(v)v.pause();});});

  // letters roll on hover (each letter slides up and its copy follows from below)
  var rollText=function(el){if(!el||el.querySelector('.rl'))return;var tx=el.textContent;if(!tx.trim()||el.children.length)return;
    var w=document.createElement('span');w.className='rl';w.setAttribute('aria-hidden','true');
    Array.prototype.forEach.call(tx,function(ch,i){var c=document.createElement('span');c.textContent=ch;c.setAttribute('data-ch',ch);c.style.setProperty('--i',i);w.appendChild(c);});
    if(!el.getAttribute('aria-label'))el.setAttribute('aria-label',tx.trim());el.textContent='';el.appendChild(w);};
  var ROLL='.nav a,.ver a,.chips button,.pill,.np,.ext,.fgrid a,.pl .row a,.pl .row button,.pl .x,.watch';
  if(!REDUCE)$$(ROLL).forEach(rollText);

  // big type rises out of its own line as it comes into view
  var rv=$$('[data-rv]');
  rv.forEach(function(el){var n=0,wrap=function(node){var m=document.createElement('span');m.className='mk';var i=document.createElement('i');i.style.setProperty('--i',n++);m.appendChild(i);node.parentNode.insertBefore(m,node);i.appendChild(node);};
    if(el.getAttribute('data-rv')==='lines'){$$(':scope > *',el).forEach(function(c){var m=document.createElement('span');m.className='mk ln';var i=document.createElement('i');i.style.setProperty('--i',n++);while(c.firstChild)i.appendChild(c.firstChild);m.appendChild(i);c.appendChild(m);});return;}
    Array.prototype.slice.call(el.childNodes).forEach(function(node){
      if(node.nodeType===3){var parts=node.nodeValue.split(/(\s+)/);var frag=document.createDocumentFragment();
        parts.forEach(function(t){if(!t)return;if(/^\s+$/.test(t))frag.appendChild(document.createTextNode(t));else{var m=document.createElement('span');m.className='mk';var i=document.createElement('i');i.style.setProperty('--i',n++);i.textContent=t;m.appendChild(i);frag.appendChild(m);}});
        el.replaceChild(frag,node);}
      else if(node.nodeType===1)wrap(node);});});
  // a heading set with display:contents has no box of its own, so it is measured by its first line
  var pending=rv.slice();
  var reveal=function(){pending=pending.filter(function(el){var box=getComputedStyle(el).display==='contents'?el.firstElementChild:el;
      var r=box?box.getBoundingClientRect():{top:0};if(r.top<innerHeight*.9){el.classList.add('in');return false;}return true;});
    if(!pending.length)removeEventListener('scroll',reveal);};
  if(REDUCE)rv.forEach(function(el){el.classList.add('in');});else{addEventListener('scroll',reveal,{passive:true});addEventListener('resize',reveal);reveal();setTimeout(reveal,400);}

  // a film's page: the film itself starts at once (muted, as browsers ask); YouTube's own button turns the sound on
  $$('.media video').forEach(function(v){if(REDUCE){v.removeAttribute('autoplay');v.pause();}});
  $$('.media .frame[data-yt]').forEach(function(fr){var id=fr.getAttribute('data-yt');if(!OWN||!id)return;
    var f=document.createElement('iframe');f.src=ytSrc(id,true);f.referrerPolicy='strict-origin-when-cross-origin';f.title=fr.getAttribute('data-title')||'Film';
    f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;fr.innerHTML='';fr.appendChild(f);fr.closest('.media').classList.add('live');});

  // a film inside a write-up plays in place when pressed, with sound
  $$('.ytf .ytb').forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-yt');if(!id||b.querySelector('iframe'))return;
    var f=document.createElement('iframe');f.src=ytSrc(id,false);f.title=b.getAttribute('aria-label')||'Film';f.referrerPolicy='strict-origin-when-cross-origin';
    f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;b.innerHTML='';b.appendChild(f);b.style.cursor='auto';});});

  // the player: pick a film anywhere on the home page and it plays right there, with sound; arrow keys for the next one
  var films=(F.byNewest?F.byNewest(F.work||[]):(F.work||[])).filter(function(it){return it.youtube||it.loop;});
  if(document.body.classList.contains('home')&&films.length){
    var pl=null,at=0,back=null;
    var build=function(){pl=document.createElement('div');pl.className='pl';pl.hidden=true;pl.setAttribute('role','dialog');pl.setAttribute('aria-modal','true');pl.setAttribute('aria-label','Film player');
      pl.innerHTML='<button class="x" type="button">Close ✕</button><div class="scr"><span class="side l" aria-hidden="true">←</span><div class="box"></div><span class="side r" aria-hidden="true">→</span></div><span class="cur" hidden></span><div class="inf"><p class="pno"></p><h2></h2><p class="pli"></p><p class="tip" hidden></p><p class="row"><button type="button" class="pv">← Prev</button><button type="button" class="nx">Next →</button><a class="ab">About the film</a><a class="yt" target="_blank" rel="noopener">YouTube ↗</a></p></div>';
      document.body.appendChild(pl);if(!REDUCE)$$('.row a,.row button,.x',pl).forEach(rollText);
      pl.querySelector('.x').addEventListener('click',close);
      pl.querySelector('.pv').addEventListener('click',function(){show(at-1);});
      pl.querySelector('.nx').addEventListener('click',function(){show(at+1);});
      // click anywhere around the film: the left half goes back, the right half goes on, round and round
      var cur=pl.querySelector('.cur'),free=function(t){return !(t.closest('.box,a,button,.inf'));};
      pl.addEventListener('mousemove',function(e){if(!free(e.target)){cur.hidden=true;return;}cur.hidden=false;cur.textContent=e.clientX<innerWidth/2?'← Prev':'Next →';cur.style.left=e.clientX+'px';cur.style.top=e.clientY+'px';});
      pl.addEventListener('mouseleave',function(){cur.hidden=true;});
      pl.addEventListener('click',function(e){if(!free(e.target))return;show(e.clientX<innerWidth/2?at-1:at+1);if(!cur.hidden)cur.textContent=e.clientX<innerWidth/2?'← Prev':'Next →';});};
    var show=function(i){at=(i+films.length)%films.length;var it=films[at],id=ytId(it.youtube),box=pl.querySelector('.box'),tip=pl.querySelector('.tip');
      pl.style.setProperty('--hl',COLORS[at%COLORS.length]);pl.classList.toggle('v',!!it.vertical);
      pl.querySelector('.pno').textContent=pad(at+1)+' / '+pad(films.length)+' · '+(it.client||'');
      pl.querySelector('h2').textContent=it.title;pl.querySelector('.pli').textContent=it.line||'';
      pl.querySelector('.ab').href=encodeURIComponent(it.id)+'.html';
      var yt=pl.querySelector('.yt');yt.hidden=!it.youtube;if(it.youtube)yt.href=it.youtube;
      box.innerHTML='';box.classList.toggle('gr',!!it.grain);
      if(OWN&&id){var f=document.createElement('iframe');f.src=ytSrc(id,false);f.title=it.title;f.referrerPolicy='strict-origin-when-cross-origin';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;box.appendChild(f);tip.hidden=true;}
      else{var v=document.createElement('video');v.src='../'+it.loop;v.poster='../'+it.poster;v.muted=true;v.loop=true;v.autoplay=true;v.playsInline=true;v.setAttribute('playsinline','');v.controls=true;box.appendChild(v);
        var pr=v.play();if(pr&&pr.catch)pr.catch(function(){});tip.hidden=false;tip.textContent='A silent clip here. The full film plays in this spot on fungiistudio.com, or on YouTube.';}};
    var open=function(id){if(!pl)build();var i=0;films.forEach(function(it,k){if(it.id===id)i=k;});back=document.activeElement;
      pl.hidden=false;document.body.classList.add('plon');show(i);pl.querySelector('.x').focus();};
    function close(){if(!pl||pl.hidden)return;pl.querySelector('.box').innerHTML='';pl.hidden=true;document.body.classList.remove('plon');if(back&&back.focus)back.focus();}
    document.addEventListener('keydown',function(e){if(!pl||pl.hidden)return;if(e.key==='Escape')close();else if(e.key==='ArrowRight')show(at+1);else if(e.key==='ArrowLeft')show(at-1);});
    document.addEventListener('click',function(e){if(e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
      var a=e.target.closest&&e.target.closest('.grid .card,.names a,.np');if(!a)return;
      if(a.hasAttribute('data-story'))return;  // a film with a write-up: go to its page, the film plays on top and the write-up follows
      var host=a.closest('[data-id]'),id=a.getAttribute('data-id')||(host&&host.getAttribute('data-id'));if(!id||!byId[id])return;
      e.preventDefault();e.stopPropagation();open(id);},true);
  }

  // ---------- the playground: one project at a time, side by side ----------
  // the rooms sit in a row that snaps; the tabs and arrows step through it, and the count follows a swipe
  (function(){
    var row=document.querySelector('.rooms');if(!row)return;
    var rooms=$$('.room',row),tabs=$$('.ptabs button'),cnt=document.querySelector('.pcount'),n=rooms.length,cur=0;
    var mark=function(i){cur=i;tabs.forEach(function(t,k){t.setAttribute('aria-pressed',k===i?'true':'false');});
      if(cnt)cnt.textContent=pad(i+1)+' / '+pad(n);};
    var left=function(i){return rooms[i].offsetLeft-rooms[0].offsetLeft;};
    var go=function(i){i=(i+n)%n;row.scrollTo({left:left(i),behavior:REDUCE?'auto':'smooth'});mark(i);};
    tabs.forEach(function(t,k){t.addEventListener('click',function(){go(k);});});
    var pv=document.querySelector('.pprev'),nx=document.querySelector('.pnext');
    if(pv)pv.addEventListener('click',function(){go(cur-1);});if(nx)nx.addEventListener('click',function(){go(cur+1);});
    var q=0;row.addEventListener('scroll',function(){if(q)return;q=setTimeout(function(){q=0;
      var b=0;for(var i=1;i<n;i++)if(Math.abs(left(i)-row.scrollLeft)<Math.abs(left(b)-row.scrollLeft))b=i;if(b!==cur)mark(b);},90);},{passive:true});
    addEventListener('resize',function(){row.scrollLeft=left(cur);});
  })();
  // VIVERA: scattered like the gallery page of its own site, afresh on every visit; the loops play only while seen
  (function(){
    var room=document.querySelector('.rv'),gal=room&&room.querySelector('.vgal');if(!gal)return;
    var cards=$$('.vc',gal),COLS=['#F2FFA0','#6EE8FF','#0096E8','#FFB8B0','#2BD1B0'],strands=[];
    for(var s=0;s<26;s++){var el=document.createElement('i');gal.appendChild(el);
      strands.push({el:el,x:Math.random(),y:Math.random(),a:Math.random()*360,w:8+Math.random()*26,c:COLS[s%COLS.length]});}
    var seed=Math.random();
    var lay=function(){var W=gal.clientWidth,H=gal.clientHeight;if(!W||!H)return;
      var narrow=W<700,cols=narrow?3:5,rows=narrow?4:3,cw=W/cols,ch=H/rows,slots=[],R=seed;
      var rnd=function(){R=(R*9301+49297)%233280/233280+.0001;R=R%1;return R;};
      for(var j=0;j<rows;j++)for(var i=0;i<cols;i++){if(!narrow&&j===1&&i>0&&i<cols-1)continue;slots.push([i,j]);}
      for(var k=slots.length-1;k>0;k--){var m=Math.floor(rnd()*(k+1)),t=slots[k];slots[k]=slots[m];slots[m]=t;}
      cards.forEach(function(c,k){var sl=slots[k];if(!sl){c.style.display='none';return;}c.style.display='';
        var dp=k<4?0:k<9?1:2,sc=[.86,.62,.4][dp]+rnd()*.1,w=Math.min(cw*sc,ch*.92*.75),h=w*4/3,x=sl[0]*cw+rnd()*(cw-w),f=rnd(),
          // above and below the name, keep clear of it: top-row pictures hang high, bottom-row ones sit low
          mid=!narrow&&sl[0]>0&&sl[0]<cols-1,y=sl[1]*ch+(ch-h)*(mid?(sl[1]===0?f*.15:.85+f*.15):f);
        c.className='vc d'+dp;
        c.style.cssText='left:'+x.toFixed(0)+'px;top:'+y.toFixed(0)+'px;width:'+w.toFixed(0)+'px;height:'+h.toFixed(0)+'px;z-index:'+(30-dp*10)+
          ';--big:'+cl(H*.5/h,1.15,2.6).toFixed(2)+';transform-origin:'+(100*x/Math.max(1,W-w)).toFixed(0)+'% '+(100*y/Math.max(1,H-h)).toFixed(0)+'%'+
          ';animation-duration:'+(5+rnd()*3).toFixed(1)+'s;animation-delay:-'+(rnd()*6).toFixed(1)+'s';});
      strands.forEach(function(o){o.el.style.cssText='left:'+(o.x*W).toFixed(0)+'px;top:'+(o.y*H).toFixed(0)+'px;width:'+o.w.toFixed(0)+'px;background:'+o.c+';transform:rotate('+o.a.toFixed(0)+'deg)';});};
    lay();addEventListener('resize',lay);
    if(FINE)cards.forEach(function(c){c.addEventListener('pointerenter',function(){gal.classList.add('has-focus');room.classList.add('has-focus');c.classList.add('focus');});
      c.addEventListener('pointerleave',function(){c.classList.remove('focus');gal.classList.remove('has-focus');room.classList.remove('has-focus');});});
    var vids=$$('video',gal);
    if('IntersectionObserver' in window&&vids.length){var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;
        if(e.isIntersecting&&!REDUCE){v.preload='auto';var pr=v.play();if(pr&&pr.catch)pr.catch(function(){});}else v.pause();});});
      vids.forEach(function(v){io.observe(v);});}
  })();
  // ---------- the studio: tiles ----------
  // little square tiles, as in Ares's reference: solid, bow-tie, half, outline, corner, checker, cross.
  // They draw Ares's flame and Nou's sword in front of the names, and trail after the pointer across the section.
  (function(){
    var sec=document.querySelector('.studio');if(!sec)return;
    var DPR=Math.min(2,window.devicePixelRatio||1),INK='#0E0E0E',TS=6;  // one tile size for the flame, the sword and the trail
    var tile=function(x,c,X,Y,s,t){var h=s/2,cx=X+h,cy=Y+h;c&&(x.fillStyle=c,x.strokeStyle=c);x.lineWidth=Math.max(1,s/8);
      switch(t){
        case 0:x.fillRect(X,Y,s,s);break;
        case 1:x.beginPath();x.moveTo(X,Y);x.lineTo(X+s,Y);x.lineTo(cx,cy);x.closePath();x.moveTo(X,Y+s);x.lineTo(X+s,Y+s);x.lineTo(cx,cy);x.closePath();x.fill();break;
        case 2:x.beginPath();x.moveTo(X,Y);x.lineTo(X,Y+s);x.lineTo(cx,cy);x.closePath();x.moveTo(X+s,Y);x.lineTo(X+s,Y+s);x.lineTo(cx,cy);x.closePath();x.fill();break;
        case 3:x.beginPath();x.moveTo(X,Y);x.lineTo(X,Y+s);x.lineTo(X+s,Y+s);x.closePath();x.fill();break;
        case 4:x.strokeRect(X+x.lineWidth/2,Y+x.lineWidth/2,s-x.lineWidth,s-x.lineWidth);break;
        case 5:x.beginPath();x.moveTo(X+x.lineWidth/2,Y);x.lineTo(X+x.lineWidth/2,Y+s-x.lineWidth/2);x.lineTo(X+s,Y+s-x.lineWidth/2);x.stroke();break;
        case 6:x.fillRect(X,Y,h,h);x.fillRect(cx,cy,h,h);break;
        case 7:x.beginPath();x.moveTo(X,Y);x.lineTo(X+s,Y+s);x.moveTo(X+s,Y);x.lineTo(X,Y+s);x.stroke();break;}};

    // 1 · the flame and the sword, small, in front of each name; they shimmer, and the flame flickers
    var SHAPE={
      sword:function(u,v){var a=Math.abs(v);
        if(u>=0&&u<.64){var w=.11*Math.min(1,u/.14);if(a<w)return a<w*.3&&u>.12?2:1;return 0;}
        if(u>=.64&&u<.71)return a<.3?3:0;
        if(u>=.71&&u<.88)return a<.06?4:0;
        var du=u-.92;return du*du+v*v<.075*.075?3:0;},
      flame:function(u,v,t){return drop(1-u,v,.25,t,0)||(drop(1-u+.1,v+.17,.11,t,1.7)||drop(1-u+.16,v-.16,.1,t,3.1)?1:0);}};
    var drop=function(y,v,R,t,ph){if(y<0||y>1)return 0;var w,k=0;
      if(y<.3)w=R*Math.sqrt(Math.max(0,1-Math.pow((.3-y)/.3,2)));else{k=(y-.3)/.7;w=R*Math.pow(1-k,1.25);}
      var lean=.36*(1+.25*Math.sin(t*1.3+ph))*Math.pow(k,1.5),
        sway=lean+(.05*Math.sin(k*4.2-t*3.3+ph)+.02*Math.sin(k*11+t*6+ph))*k*(R/.25),a=Math.abs(v-sway);
      w*=1+.1*Math.sin(y*19-t*8+ph);if(a>=w)return 0;return (a<w*.32&&y>.06&&y<.32)?3:(a<w*.6&&y>.04&&y<.6)?2:1;};
    // which tiles each part is made of, and its colour
    var KIND={flame:[[1,2,3,4,6],[0,0,6,1],[0,0,0]],sword:[[0,1,2,6],[0,0,3],[0,6,2],[0]]};
    var COL={flame:['#FF4F33','#FFB8B0','#F2FFA0'],sword:['#FF55BB','#F2FFA0','#FF55BB','#FF55BB']};
    var G=$$('canvas.glyph').map(function(c){
      return {c:c,x:c.getContext('2d'),art:c.getAttribute('data-art'),w:0,h:0,t:Math.random()*9,acc:0,seed:Math.random()*1e3|0,hot:0,parts:[],pa:null,lt:null};});
    var gsize=function(g){g.w=g.c.clientWidth;g.h=g.c.clientHeight;g.c.width=Math.round(g.w*DPR);g.c.height=Math.round(g.h*DPR);};
    var ease=function(q){return q<.5?2*q*q:1-Math.pow(-2*q+2,2)/2;};
    // the sword's stroke: draw back slowly, hold, cut down toward the name, rest; angle in radians, + is the tip toward the name
    var slash=function(t){var p=(t/2.8)%1,BACK=-.28,REST=.42;
      if(p<.4)return REST+(BACK-REST)*ease(p/.4);
      if(p<.52)return BACK+.015*Math.sin(t*40);
      if(p<.62){var q=(p-.52)/.1;return BACK+(REST+.1-BACK)*(1-Math.pow(1-q,3));}
      return REST+.1*Math.max(0,1-(p-.62)/.12);};
    var gdraw=function(g){var x=g.x,f=SHAPE[g.art];if(!f||!g.w)return;x.setTransform(DPR,0,0,DPR,0,0);x.clearRect(0,0,g.w,g.h);
      var sw=g.art==='sword',s=TS,n=Math.ceil(g.w/s),rows=Math.ceil(g.h/s),L=Math.min(g.h*.66,g.w*1.15),k=0,tick=Math.floor(g.t*(g.hot?9:2.2)),
        tk2=Math.floor(g.t*(g.hot?7:3)),pc=COL[g.art],grid=[];
      // the flame stands upright; the sword turns on its grip
      var ang=sw?slash(g.t):0,pu=sw?.8:.5,px=g.w*(sw?.42:.34),py=g.h*.6+(pu-.5)*L,co=Math.cos(-ang),si=Math.sin(-ang);
      var at=function(i,j){var X=(i+.5)*s-px,Y=(j+.5)*s-py,lx=X*co-Y*si,ly=X*si+Y*co;return f(ly/L+pu,lx/L*1.25,g.t);};
      for(var j=0;j<rows;j++)for(var i=0;i<n;i++)grid.push(at(i,j));
      var inside=function(i,j){return i>=0&&j>=0&&i<n&&j<rows&&grid[j*n+i];};
      var shift=Math.floor(g.t*6);
      for(j=0;j<rows;j++)for(i=0;i<n;i++,k++){var z=grid[k],h=((i*73856093)^(j*19349663)^(g.seed*83492791)^tick*(k%5===0?1:0))>>>0;
        if(z){var ks=KIND[g.art][z-1];tile(x,pc[z-1],i*s,j*s,s,ks[h%ks.length]);continue;}
        if(sw)continue;
        // the flame's sparks go one way only, blown toward the name: to the right and a little up, drifting as they go
        var d=0;for(var r=1;r<=9&&!d;r++)if(inside(i-r,j)||inside(i-r,j+Math.ceil(r*.45))||(r<3&&inside(i,j+r)))d=r;
        if(!d)continue;var h2=(((i-shift)*2654435761)^(j*40503)^(g.seed*97))>>>0;
        if((h2%1000)/1000<.42*Math.exp(-(d-1)*.24))tile(x,pc[h2%pc.length],i*s,j*s,s,[0,1,2,3,6,7][(h2>>>10)%6]);}
      if(!sw)return;
      // the sword's sparks: thrown off the blade while it cuts, flying the way the cut goes
      var dt=g.lt===null?0:Math.min(.1,g.t-g.lt),w=g.pa===null||!dt?0:(ang-g.pa)/dt;g.lt=g.t;g.pa=ang;
      if(w>2.5&&!REDUCE)for(var m=0;m<7;m++){var uu=Math.random()*.6,lx0=(Math.random()-.5)*.1*L,ly0=(uu-pu)*L,
          X0=px+lx0*co+ly0*si,Y0=py-lx0*si+ly0*co,sp=.55+Math.random()*.5;
        g.parts.push({x:X0,y:Y0,vx:-(Y0-py)*w*sp+(Math.random()-.5)*30,vy:(X0-px)*w*sp+(Math.random()-.5)*30,age:0,life:.35+Math.random()*.35,
          c:pc[Math.random()<.5?0:1],t:[0,1,2,3,6,7][Math.floor(Math.random()*6)]});}
      g.parts=g.parts.filter(function(o){o.age+=dt;if(o.age>o.life)return false;o.x+=o.vx*dt;o.y+=o.vy*dt;o.vx*=1-2.5*dt;o.vy=o.vy*(1-2.5*dt)+60*dt;
        x.globalAlpha=1-Math.max(0,(o.age-o.life*.5)/(o.life*.5));tile(x,o.c,Math.round(o.x/s)*s,Math.round(o.y/s)*s,s,o.t);return true;});
      x.globalAlpha=1;};
    G.forEach(function(g){gsize(g);
      if(FINE&&!REDUCE){g.c.addEventListener('pointerenter',function(){g.hot=1;kickBeat();});g.c.addEventListener('pointerleave',function(){g.hot=0;});}});

    // 2 · the trail: wherever the pointer passes over the section, tiles pop up in Fungii colours, turn over and fade
    var cv=document.createElement('canvas');cv.className='tiles';cv.setAttribute('aria-hidden','true');sec.insertBefore(cv,sec.firstChild);
    var tx=cv.getContext('2d'),T={w:0,h:0,top:0},S=TS,live={},nlive=0,last=null;
    // only the colours of the flame and the sword, so the trail stays in the same key
    var PAL=['#FF55BB','#FF55BB','#FF4F33','#FF4F33','#FFB8B0','#F2FFA0'];
    var tsize=function(){T.w=sec.clientWidth;T.h=sec.clientHeight;cv.width=Math.round(T.w*DPR);cv.height=Math.round(T.h*DPR);
      T.top=sec.getBoundingClientRect().top+scrollY;live={};nlive=0;};
    var put=function(i,j,c){var key=i+','+j;if(!live[key])nlive++;
      live[key]={i:i,j:j,t:Math.floor(Math.random()*8),c:c,age:0,life:450+Math.random()*450,flip:140+Math.random()*200};};
    var drop2=function(px,py){var i=Math.floor(px/S),j=Math.floor(py/S),c=PAL[Math.floor(Math.random()*PAL.length)];
      put(i,j,c);for(var d=0;d<4;d++)if(Math.random()<.45)put(i+Math.round((Math.random()-.5)*4),j+Math.round((Math.random()-.5)*4),Math.random()<.6?c:PAL[0]);};
    if(!REDUCE)sec.addEventListener('pointermove',function(e){var r=sec.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top;
      if(last){var dx=px-last[0],dy=py-last[1],d=Math.sqrt(dx*dx+dy*dy),st=Math.max(1,Math.floor(d/S));for(var q=1;q<=st;q++)drop2(last[0]+dx*q/st,last[1]+dy*q/st);}
      else drop2(px,py);last=[px,py];kickBeat();});
    sec.addEventListener('pointerleave',function(){last=null;});

    var again=function(){G.forEach(gsize);tsize();G.forEach(gdraw);kickBeat();};
    addEventListener('resize',again);addEventListener('load',again);
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(again);
    tsize();G.forEach(gdraw);
    SUBS.push(function(y,dt){var vh=innerHeight,busy=false,top=T.top-y;if(top>vh||top+T.h<0)return false;
      G.forEach(function(g){if(REDUCE)return;g.acc+=dt;if(g.acc>(g.art==='sword'?33:g.hot?60:90)){g.t+=g.acc/1000;g.acc=0;gdraw(g);}});busy=!REDUCE;
      if(nlive){tx.setTransform(DPR,0,0,DPR,0,0);tx.clearRect(0,0,T.w,T.h);
        for(var key in live){var o=live[key];o.age+=dt;if(o.age>o.life){delete live[key];nlive--;continue;}
          if(o.age>o.flip){o.flip+=140+Math.random()*200;o.t=(o.t+1+Math.floor(Math.random()*3))%8;}
          var a=1-Math.max(0,(o.age-o.life*.6)/(o.life*.4));tx.globalAlpha=a;tile(tx,o.c,o.i*S,o.j*S,S,o.t);}
        tx.globalAlpha=1;if(!nlive)tx.clearRect(0,0,T.w,T.h);busy=true;}
      return busy;});
    kickBeat();
  })();
})();
