/* Fungii Studio · site data, shared by the 3D site (index.html) and the readable pages in work/.
   One place for every film, concept, bio and contact detail: change it here and both update.

   To add a film: copy one block in "work", put it at the top, upload name.jpg / name-loop.mp4 to media/,
   then run  python3 tools/build-work.py  to rebuild work/index.html and the film's own page.
     date   the month shown on the site (YYYY-MM or YYYY-MM-DD)
     added  the day it went on the site (YYYY-MM-DD): films added after a visitor's last visit get a NEW mark
     shelf  "client" puts it under Client work; anything else is a Fungii original
   A longer write-up for a film goes in work/stories/<id>.md (see work/stories/README.md).
   The block between the two markers must stay strict JSON (double quotes, no trailing commas). */
window.FUNGII = /*DATA*/{
 "work": [
  {
   "id": "thelitter",
   "date": "2026-12-25",
   "added": "2026-12-25",
   "title": "May All Your Problems Disappear — Ep. 2: The Litter",
   "short": "The Litter",
   "client": "Fungii original",
   "year": "2026",
   "format": "AI comedy short · 16:9 · 0:53",
   "line": "A quiet walk. A stray plastic cup. A button that makes it all go away. Almost.",
   "desc": "Episode 2: The Litter. A story that sat on the shelf longer than it should have, because we couldn’t find an ending for it.",
   "tags": [
    "Idea",
    "Script",
    "Direction",
    "AI generation"
   ],
   "youtube": "https://youtu.be/Xj9Kx2zAXwA",
   "loop": "media/thelitter-loop.mp4",
   "poster": "media/thelitter.jpg",
   "vertical": false
  },
  {
   "id": "xmasgift",
   "date": "2026-12-21",
   "added": "2026-12-21",
   "title": "Xmas Gift",
   "short": "Xmas Gift",
   "client": "Fungii original",
   "year": "2026",
   "format": "AI short film · 9:16 · 0:52",
   "line": "Christmas, seen through the Fungii lens.",
   "desc": "A Christmas short from Fungii, made with AI as a holiday gift from the studio. Fungii took it from the idea and script all the way to the final film.",
   "tags": [
    "Idea",
    "Script",
    "Direction",
    "AI generation"
   ],
   "youtube": "https://www.youtube.com/shorts/KQXaX-G8Oxg",
   "loop": "media/xmasgift-loop.mp4",
   "poster": "media/xmasgift.jpg",
   "vertical": true
  },
  {
   "id": "saree",
   "date": "2026-12-21",
   "added": "2026-12-21",
   "title": "World Saree Day Anthem",
   "short": "World Saree Day",
   "client": "Laxmipati · with DO · World Saree Day",
   "year": "2026",
   "format": "AI film · 16:9 · 1:35",
   "shelf": "client",
   "line": "Five thousand years of the saree, worn by the women moving India forward.",
   "desc": "For Laxmipati’s World Saree Day, with the agency DO, Fungii turned DO’s anthem script into an AI film about the saree’s 5,000-year story: a mother’s postcard to her daughter opens onto farmland, a classroom, an army line, ISRO mission control, a news studio and the Red Fort, where women in saree raise the flag together. Fungii built the treatment and visual script, twelve environments and twenty-eight shots, then cut and graded the film.",
   "tags": [
    "Storyboard",
    "Art direction",
    "Direction",
    "AI generation"
   ],
   "youtube": "https://www.youtube.com/watch?v=ciE3TGbCHVI",
   "loop": "media/saree-loop.mp4",
   "poster": "media/saree.jpg",
   "grain": true,
   "vertical": false
  },
  {
   "id": "noa",
   "date": "2026-12-04",
   "added": "2026-12-04",
   "title": "Noa’s Merry-verse",
   "short": "Noa’s Merry-verse",
   "client": "JUNO · new product launch",
   "year": "2026",
   "format": "AI VFX · 9:16 · 0:50",
   "shelf": "client",
   "line": "A little magic, a little sparkle, and a whole universe of festive wonder.",
   "desc": "For JUNO’s new product launch, Fungii took the still images JUNO provided and brought Noa’s Merry-verse to life with AI VFX: snow globes, hot-air balloons and a carousel, a touch of imagination for the most magical season of the year.",
   "tags": [
    "VFX"
   ],
   "youtube": "https://youtube.com/shorts/lga3jgb_trM",
   "loop": "media/noa-loop.mp4",
   "poster": "media/noa.jpg",
   "vertical": true
  },
  {
   "id": "extreme",
   "date": "2026-12-04",
   "added": "2026-12-04",
   "title": "Extreme Places",
   "short": "Extreme Places",
   "client": "Fungii original",
   "year": "2026",
   "format": "AI short film · 16:9 · 1:24",
   "line": "Our journey through imagination is finally complete.",
   "desc": "A test of how much control 3D blocking gives us over setting and shot timing. We picked the most complex, hardest-to-read sequences, the ones that needed razor-tight timing, and pushed them all the way: a burning cockpit, a folding city, a train that ends up in orbit.",
   "tags": [
    "Idea",
    "Direction",
    "3D blocking",
    "AI generation"
   ],
   "youtube": "https://youtu.be/RqJg4zJuhac",
   "loop": "media/extreme-loop.mp4",
   "poster": "media/extreme.jpg",
   "vertical": false
  },
  {
   "id": "fashion",
   "date": "2026-12-04",
   "added": "2026-12-04",
   "title": "Fashion ICON",
   "short": "Fashion ICON",
   "client": "Fungii original",
   "year": "2026",
   "format": "AI fashion film · 9:16 · 0:18",
   "line": "One chair, two orange clogs and a dangerous amount of unearned confidence.",
   "desc": "A tiny fashion film: one chair, one spotlight, two orange clogs. Made with AI, directed by humans.",
   "tags": [
    "Idea",
    "Direction",
    "AI generation"
   ],
   "youtube": "https://youtube.com/shorts/5_uhCB8Ppok",
   "loop": "media/fashion-loop.mp4",
   "poster": "media/fashion.jpg",
   "vertical": true
  },
  {
   "id": "vivera",
   "date": "2026-10-20",
   "added": "2026-10-20",
   "title": "VIVERA",
   "short": "VIVERA",
   "client": "Fungii original · product concept",
   "year": "2026",
   "format": "AI product film · vertical · 0:59",
   "line": "Not another world. Infinite ways to experience this one.",
   "desc": "A fictional eyewear piece containing an essence purely extracted from imagination. Life flows; imagination unfolds.",
   "tags": [
    "Idea",
    "Product design",
    "AI generation"
   ],
   "youtube": "https://youtube.com/shorts/bsBTVXQ70Qk",
   "loop": "media/vivera-loop.mp4",
   "poster": "media/vivera.jpg",
   "vertical": true
  },
  {
   "id": "mientay",
   "date": "2026-10-02",
   "added": "2026-10-02",
   "title": "Mekong Delta Morning Run",
   "short": "Mekong Delta Morning Run",
   "client": "Fungii original",
   "year": "2026",
   "format": "AI short film · 16:9 · 1:06",
   "line": "Morning walks with your dog: hectic, exhausting, unexpectedly magical.",
   "desc": "Morning walks with your dog can be hectic, exhausting, and unexpectedly magical. Where should we race next?",
   "tags": [
    "Idea",
    "Direction",
    "AI generation"
   ],
   "youtube": "https://youtu.be/kcDxsCBXkqA",
   "loop": "media/mientay-loop.mp4",
   "poster": "media/mientay.jpg",
   "vertical": false
  },
  {
   "id": "clog",
   "date": "2026-10-02",
   "added": "2026-10-02",
   "title": "A Giant Clog Falls From the Sky",
   "short": "Giant Clog",
   "client": "Fungii experiment",
   "year": "2026",
   "format": "AI VFX short · 9:16 · 0:42",
   "line": "Arrival. Crash. Drop. Release.",
   "desc": "An AI VFX short: a giant clog arrives over the city, crashes, drops and releases, all in one compact sequence.",
   "tags": [
    "Idea",
    "VFX"
   ],
   "youtube": "https://youtube.com/shorts/l8XKYtHaxtA",
   "loop": "media/clog-loop.mp4",
   "poster": "media/clog.jpg",
   "vertical": true
  },
  {
   "id": "testrun",
   "date": "2026-10-02",
   "added": "2026-10-02",
   "title": "A test run.",
   "short": "A test run.",
   "client": "Fungii experiment",
   "year": "2026",
   "format": "Live action + AI VFX test · 9:16 · 0:19",
   "line": "Shot for real. Restyled in post.",
   "desc": "A test in blending real footage with AI post-production: filmed for real, then wardrobe and scenery swapped with AI. A fast little chase of movement, timing and playful visual energy.",
   "tags": [
    "Direction",
    "Shoot",
    "VFX"
   ],
   "youtube": "https://youtube.com/shorts/5SJ2yWSOei8",
   "loop": "media/testrun-loop.mp4",
   "poster": "media/testrun.jpg",
   "vertical": true
  },
  {
   "id": "thefly",
   "date": "2026-09-29",
   "added": "2026-09-29",
   "title": "May All Your Problems Disappear — Ep. 1: The Flies",
   "short": "The Flies",
   "client": "Fungii original",
   "year": "2026",
   "format": "AI comedy short · 16:9 · 1:27",
   "line": "A quiet coffee. A small nuisance. An unexpectedly simple solution.",
   "desc": "Episode 1: The Flies. An AI-made comedy short about wishing a problem away.",
   "tags": [
    "Idea",
    "Script",
    "Direction",
    "AI generation"
   ],
   "youtube": "https://youtu.be/aA589JAMHjY",
   "loop": "media/thefly-loop.mp4",
   "poster": "media/thefly.jpg",
   "vertical": false
  },
  {
   "id": "fantasyball",
   "date": "2026-09-29",
   "added": "2026-09-29",
   "title": "FantasyBall",
   "short": "FantasyBall",
   "client": "Fungii original",
   "year": "2026",
   "format": "AI fantasy sports film · 16:9 · 1:35",
   "line": "An ordinary court. A less ordinary imagination.",
   "desc": "FantasyBall transforms a sports setting into a playful fantasy world through AI filmmaking.",
   "tags": [
    "Idea",
    "Art direction",
    "Direction",
    "AI generation"
   ],
   "youtube": "https://youtu.be/lPwJLjQ7Ogo",
   "loop": "media/fantasyball-loop.mp4",
   "poster": "media/fantasyball.jpg",
   "vertical": false
  },
  {
   "id": "minice",
   "date": "2026-09-29",
   "added": "2026-09-29",
   "title": "Mì Nice",
   "short": "Mì Nice",
   "client": "Self-initiated · an old pitch, reimagined",
   "year": "2026",
   "format": "AI product film · 16:9 · 0:28",
   "line": "Some ideas spend years in a folder called “failed pitches.” This one finally got a film.",
   "desc": "We revisited an old storyboard that never made it to production and made a full AI film, exploring visual treatments, product sequences and how consistently AI can hold product details across shots. A self-initiated revisit, not an official brand advertisement.",
   "tags": [
    "Idea",
    "Storyboard",
    "Direction",
    "AI generation"
   ],
   "youtube": "https://youtu.be/qZ1rU-GTnlE",
   "loop": "media/minice-loop.mp4",
   "poster": "media/minice.jpg",
   "vertical": false
  },
  {
   "id": "lemonup",
   "date": "2026-09-29",
   "added": "2026-09-29",
   "title": "LemonUP",
   "short": "LemonUP",
   "client": "Fungii experiment",
   "year": "2026",
   "format": "AI product film · 9:16 · 0:36",
   "line": "A character. A cursor. A change of scene.",
   "desc": "A playful approach to an AI product film, with character, wardrobe, product and environment moving under one creative direction.",
   "tags": [
    "Idea",
    "Art direction",
    "AI generation"
   ],
   "youtube": "https://youtube.com/shorts/0aAXEBq8u8I",
   "loop": "media/lemonup-loop.mp4",
   "poster": "media/lemonup.jpg",
   "vertical": true
  },
  {
   "id": "trungthu",
   "date": "2026-09-29",
   "added": "2026-09-29",
   "title": "Trung Thu Rất Khả Thi",
   "short": "Trung Thu Rất Khả Thi",
   "client": "Fungii original",
   "year": "2026",
   "format": "AI short film · 9:16 · 4:03",
   "line": "A journey home for Mid-Autumn Festival, through a world of giant lanterns.",
   "desc": "An AI-made short film exploring character, atmosphere and a little festive imagination.",
   "tags": [
    "Idea",
    "Script",
    "Direction",
    "AI generation",
    "Sound"
   ],
   "youtube": "https://youtu.be/NmTx9bEm7Vs",
   "loop": "media/trungthu-loop.mp4",
   "poster": "media/trungthu.jpg",
   "vertical": true
  }
 ],
 "services": ["AI Production", "Advertising", "Treatment", "Concept", "Scriptwriting", "Storyboard", "Art Direction", "Key Visual", "Animation", "AI VFX"],
 "roll": [
  "saree",
  "thelitter",
  "xmasgift",
  "extreme",
  "fashion",
  "mientay"
 ],
 "moved": {
  "lantern": "trungthu"
 },
 "play": [
  {
   "id": "vivera",
   "name": "VIVERA",
   "year": "2026",
   "line": "Not another world. Infinite ways to experience this one.",
   "about": "A fictional eyewear piece containing an essence purely extracted from imagination.",
   "tags": [
    "Product concept",
    "AI film",
    "Website"
   ],
   "note": "Concept by Fungii · not for sale",
   "youtube": "https://youtube.com/shorts/bsBTVXQ70Qk",
   "film": "vivera/media/film.mp4",
   "poster": "vivera/media/film.jpg",
   "backdrop": "vivera/media/lily.jpg",
   "site": "vivera/"
  },
  {
   "id": "shotlab",
   "name": "SHOT LAB",
   "year": "2026",
   "model": "toy",
   "line": "Call the shot before you write the prompt.",
   "about": "A free, hands-on lesson in camera language for AI video. Pick the moment, the shot size, the lens and one of 27 camera moves, watch vinyl toys act it out in a tiny film plaza, then copy a camera block ready for Seedance.",
   "tags": [
    "Learning tool",
    "Web app",
    "Free"
   ],
   "note": "Made by Fungii · free to use",
   "backLogo": "shotlab/logo.png",
   "backKick": "FUNGII LAB · CAMERA LANGUAGE",
   "backColor": "#F5F5F3",
   "backStripe": true,
   "site": "shotlab/"
  },
  {
   "id": "mietvuon",
   "name": "MIỆT VƯỜN 2.0",
   "year": "2026",
   "model": "house",
   "line": "Go home to the Mekong. Keep a garden with Grandma.",
   "about": "A cosy browser game set in a Mekong Delta garden. Plant, compost, pickle, and trade with the neighbours and the boats that drift by, to a đàn tranh soundtrack. Plays on phone and desktop.",
   "tags": [
    "Game",
    "Web",
    "Free"
   ],
   "note": "Made by Fungii · free to play",
   "backdrop": "media/mietvuon-card.jpg",
   "site": "mietvuon2/"
  }
 ],
 "reel": {
  "title": "Fungii Showreel 2026",
  "format": "Showreel · 16:9 · 2:40",
  "youtube": "https://www.youtube.com/watch?v=CMhOCwsxznA",
  "poster": "media/showreel.jpg",
  "loop": "media/showreel-loop.mp4",
  "full": "media/showreel.mp4"
 },
 "studio": {
  "title": "Everything starts with a scribble.",
  "kicker": "TWO HEADS · ONE STUDIO",
  "ares": {
   "name": "ARES",
   "role": "Creative Director",
   "quote": "“I love turning a good idea into something great.”",
   "points": [
    "15+ years across Ogilvy, BBDO, Publicis, TBWA, Y&R and Climax",
    "Co-founder & Creative Director, XYZ Saigon",
    "13 MMA SMARTIES and BSI honours, 2022–2024",
    "Pepsi, Coca-Cola, Nestlé, Milo, Maybelline, Kotex, AIA, Vinamilk, VPBank"
   ]
  },
  "nou": {
   "name": "NOU",
   "role": "Art Director",
   "quote": "“And making great look good.”",
   "points": [
    "From designer to art director since 2017",
    "Maybelline: 3 MMA SMARTIES, Global, APAC and Vietnam",
    "Gold, Diversity & Inclusion, SMARTIES Global",
    "Art direction, AI visual development, edit"
   ]
  }
 },
 "contact": {
  "title": [
   "Got",
   "a",
   "brief?"
  ],
  "lead": "Write to us. We answer within a day.",
  "email": "hello@fungiistudio.com",
  "instagram": "fungii.studio",
  "whatsapp": "+84 913 823 864",
  "place": "Fungii studio · Saigon · 10.7769° N 106.7009° E"
 }
}/*END*/;

/* ---------- shared helpers (no data below this line) ---------- */
(function(F){
  var KEY='fg-visit',DAY=864e5,now=Date.now(),base=null;
  // the visit before this one, kept for the whole tab session so every page agrees on what counts as new
  try{var s=sessionStorage.getItem(KEY);
    if(s!==null)base=s?+s:null;
    else{var l=localStorage.getItem(KEY);base=l?+l:null;sessionStorage.setItem(KEY,l||'');}
    localStorage.setItem(KEY,String(now));}catch(e){}
  var parse=function(s){var m=String(s||'').match(/^(\d{4})-(\d{2})(?:-(\d{2}))?/);return m?new Date(+m[1],+m[2]-1,+(m[3]||1)).getTime():0;};
  var day=function(t){var d=new Date(t);return d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate();};
  F.returning=base!==null;
  // new = added on a later day than the last visit; on a first visit, added in the last 21 days
  F.isNew=function(it){var t=parse(it.added);if(!t)return false;return base!==null?day(t)>day(base):now-t<21*DAY;};
  F.when=function(it){var t=parse(it.date||it.added);return t?new Date(t).toLocaleDateString('en-GB',{month:'short',year:'numeric'}):(it.year||'');};
  // newest first; films added the same day keep their order in the list
  F.byNewest=function(a){return a.map(function(it,i){return [it,i];}).sort(function(x,y){return (parse(y[0].added)-parse(x[0].added))||(x[1]-y[1]);}).map(function(p){return p[0];});};
})(window.FUNGII);
