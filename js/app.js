
document.documentElement.classList.add('js');
const c=document.getElementById('bubbles');
if(c){const x=c.getContext('2d');let W,H;const bs=[];
function rs(){W=c.width=innerWidth*devicePixelRatio;H=c.height=innerHeight*devicePixelRatio}
rs();addEventListener('resize',rs);
for(let i=0;i<42;i++)bs.push({x:Math.random(),y:Math.random(),r:3+Math.random()*20,s:.12+Math.random()*.45,w:Math.random()*6.28});
(function loop(t){x.clearRect(0,0,W,H);bs.forEach(b=>{b.y-=b.s/900;if(b.y<-.06){b.y=1.06;b.x=Math.random()}
const px=(b.x+Math.sin(t/950+b.w)*.012)*W,py=b.y*H,r=b.r*devicePixelRatio;
const g=x.createRadialGradient(px-r*.32,py-r*.32,r*.08,px,py,r);
g.addColorStop(0,'rgba(255,255,255,.9)');g.addColorStop(.35,'rgba(196,181,253,.32)');g.addColorStop(1,'rgba(124,58,237,.06)');
x.fillStyle=g;x.beginPath();x.arc(px,py,r,0,6.29);x.fill()});requestAnimationFrame(loop)})(0)}
const burger=document.querySelector('.burger'),panel=document.querySelector('.panel');
if(burger&&panel)burger.addEventListener('click',()=>{const o=panel.classList.toggle('open');burger.textContent=o?'×':'☰';burger.setAttribute('aria-expanded',o)});
let toots=parseInt(localStorage.getItem('inktoot-toots')||'0',10)||0;
const phrases=['TOOT TOOT!','LOUDER!','INK HEARS YOU!','BUBBLES EVERYWHERE!','ONE MORE!','CURATORS APPROVE!','SOUND RECORDED!'];
const ranks=[[50,'GRAND CURATOR OF NOISE'],[25,'TRUMPET SCHOLAR'],[10,'JUNIOR TOOTER'],[5,'BUBBLE WITNESS'],[1,'CURIOUS EAR'],[0,'SILENCE, FOR NOW']];
function paint(){
 const el=document.getElementById('tootcount');
 if(el)el.textContent=toots?('Toots recorded on your device: '+toots):'Tap INKTOOT. Sound on. Curiosity rewarded.';
 const rank=document.getElementById('rank');
 if(rank){const r=ranks.find(r=>toots>=r[0]);rank.textContent='RANK: '+r[1]+'  ·  '+toots+' TOOTS'}
 document.querySelectorAll('.meter i').forEach((bar,i)=>{
  const on=toots>0&&i<Math.min(12,1+Math.floor(Math.log2(toots+1)*2.4));
  bar.classList.toggle('on',!!on);bar.style.height=(14+i*3.4)+'px'});
 const hc=document.getElementById('holderCount');if(hc)hc.textContent=toots;
}
function burst(px,py){
 const t=document.createElement('div');t.className='burst';t.textContent='TOOT!';
 t.style.left=px+'px';t.style.top=py+'px';t.style.fontSize=(26+Math.random()*16)+'px';
 document.body.appendChild(t);setTimeout(()=>t.remove(),1050);
 for(let i=0;i<9;i++){const b=document.createElement('div');b.className='bubblebit';
  const s=10+Math.random()*26;b.style.width=s+'px';b.style.height=s+'px';
  b.style.left=px+'px';b.style.top=py+'px';
  b.style.setProperty('--dx',(Math.random()*220-110)+'px');
  b.style.setProperty('--dy',(-70-Math.random()*170)+'px');
  document.body.appendChild(b);setTimeout(()=>b.remove(),1200)}
}
function toot(ev){
 toots++;localStorage.setItem('inktoot-toots',String(toots));paint();
 document.querySelectorAll('.mascot,.holderimg,.lab img,.cta img').forEach(m=>{
  m.classList.remove('tooting');void m.offsetWidth;m.classList.add('tooting')});
 let px=innerWidth/2,py=innerHeight/2;
 if(ev&&ev.clientX){px=ev.clientX;py=ev.clientY}
 burst(px,py);pushFeed();
 try{const AC=window.AudioContext||window.webkitAudioContext;
  const a=toot.ctx||(toot.ctx=new AC());if(a.state==='suspended')a.resume();
  const t=a.currentTime,base=494+Math.min(toots,24)*7;
  [base,base*1.335].forEach((f,i)=>{const o=a.createOscillator(),g=a.createGain(),fl=a.createBiquadFilter();
   o.type='sawtooth';o.frequency.setValueAtTime(f,t+i*.17);
   o.frequency.exponentialRampToValueAtTime(f*1.16,t+i*.17+.15);
   fl.type='bandpass';fl.frequency.value=1150;fl.Q.value=1.1;
   g.gain.setValueAtTime(0,t+i*.17);g.gain.linearRampToValueAtTime(.15,t+i*.17+.03);
   g.gain.exponentialRampToValueAtTime(.001,t+i*.17+.22);
   o.connect(fl);fl.connect(g);g.connect(a.destination);
   o.start(t+i*.17);o.stop(t+i*.17+.24)})}catch(e){}
}
document.querySelectorAll('[data-toot]').forEach(b=>b.addEventListener('click',toot));
paint();
addEventListener('pointermove',e=>{document.querySelectorAll('.eyes i').forEach(eye=>{const r=eye.getBoundingClientRect();const dx=Math.max(-7,Math.min(7,(e.clientX-r.left)/28));const dy=Math.max(-6,Math.min(6,(e.clientY-r.top)/28));eye.style.transform='translate('+dx+'px,'+dy+'px)'})});
setInterval(()=>{const m=document.querySelector('.hero .mascot');if(m&&scrollY<700){const r=m.getBoundingClientRect();burst(r.right-24,r.top+r.height*.42)}},3800);
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
const copyBtn=document.getElementById('copylink');
if(copyBtn)copyBtn.addEventListener('click',async()=>{
 try{await navigator.clipboard.writeText('https://toot.ink');copyBtn.textContent='COPIED: toot.ink'}
 catch(e){copyBtn.textContent='toot.ink'}
 setTimeout(()=>copyBtn.textContent='COPY OFFICIAL LINK',2200)});
/* holder feed + curator notes */
const feedEl=document.getElementById('tootFeed');
let feed=[];try{feed=JSON.parse(localStorage.getItem('inktoot-feed')||'[]')}catch(e){feed=[]}
function renderFeed(){
 if(!feedEl)return;
 if(!feed.length){feedEl.innerHTML='<li><span>Silence, awaiting first witness.</span><b>READY</b></li>';return}
 feedEl.innerHTML=feed.slice(0,6).map(f=>'<li><span>'+f.phrase+' · '+f.time+'</span><b>TOOT Nº '+f.n+'</b></li>').join('');
}
function pushFeed(){
 const time=new Date().toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'});
 feed.unshift({n:toots,phrase:phrases[Math.min(toots-1,phrases.length-1)],time:time});
 feed=feed.slice(0,12);
 try{localStorage.setItem('inktoot-feed',JSON.stringify(feed))}catch(e){}
 renderFeed();
}
renderFeed();
const notes=['Silence observed. Trumpet remains suspiciously ready.','Cheek inflation classified as pre-arrival weather.','Bubbles accepted as evidence in three imaginary journals.','Curators deny smiling. Photographs disagree.','Two syllables outperformed a forty slide deck.'];
let noteI=0;const noteEl=document.getElementById('curatorNote');
if(noteEl)setInterval(()=>{noteI=(noteI+1)%notes.length;noteEl.textContent=notes[noteI]},4200);
/* v6 living hero reactions */
(function(){const stage=document.getElementById('heroStage'),speech=document.getElementById('heroSpeech');if(!stage)return;
const lines=['TOOT TOOT!','HEHE! TOOT!','BUBBLES!','LOUDER?','INK HEARS ME!','ONE MORE!','CURATORS SMILED!','TRUMPET GO BRRR!'];
const stickers=['/img/sticker-laugh.webp','/img/sticker-giggle.webp','/img/sticker-star.webp','/img/sticker-shock.webp'];
const glyphs=['♪','♫','✦','TOOT!','🫧'];let li=0,last=0;
function particles(n){const r=stage.getBoundingClientRect(),px=r.left+r.width*.86,py=r.top+r.height*.46;
for(let i=0;i<n;i++){let el;const kind=i%4;
if(kind===0){el=document.createElement('div');el.className='particle';const im=document.createElement('img');im.src=stickers[i%4];im.alt='';el.appendChild(im);const sz=42+Math.random()*30;el.style.width=sz+'px';el.style.height=sz+'px'}
else if(kind===1){el=document.createElement('div');el.className='inkdrop';const sz=12+Math.random()*24;el.style.width=sz+'px';el.style.height=(sz*1.25)+'px'}
else{el=document.createElement('div');el.className='particle';el.textContent=glyphs[i%glyphs.length];el.style.fontSize=(24+Math.random()*26)+'px'}
el.style.left=px+'px';el.style.top=py+'px';const ang=-2.7+Math.random()*2.5,dist=110+Math.random()*230;
el.style.setProperty('--dx',(Math.cos(ang)*dist)+'px');el.style.setProperty('--dy',(Math.sin(ang)*dist-70)+'px');el.style.setProperty('--rot',(Math.random()*260-130)+'deg');
document.body.appendChild(el);setTimeout(()=>el.remove(),1350)}}
function celebrate(big){const now=Date.now();if(now-last<180)return;last=now;stage.classList.remove('mega');void stage.offsetWidth;stage.classList.add('mega');
li=(li+1)%lines.length;if(speech){speech.textContent=lines[li];speech.classList.remove('pop');void speech.offsetWidth;speech.classList.add('pop')}
particles(big?26:12);setTimeout(()=>stage.classList.remove('mega'),1180)}
stage.addEventListener('pointerdown',()=>celebrate(true));
document.querySelectorAll('[data-toot]').forEach(b=>{if(!stage.contains(b))b.addEventListener('click',()=>{if(scrollY<800)celebrate(false)})});
addEventListener('pointermove',e=>{const r=stage.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height*.42;
const dx=Math.max(-1,Math.min(1,(e.clientX-cx)/(r.width*.9))),dy=Math.max(-1,Math.min(1,(e.clientY-cy)/(r.height*.9)));
stage.querySelectorAll('.glint').forEach(g=>g.style.transform='translate('+(dx*9)+'px,'+(dy*7)+'px)')},{passive:true});
setInterval(()=>{if(scrollY<700&&!document.hidden){li=(li+1)%lines.length;if(speech)speech.textContent=lines[li];particles(7)}},3600)})();

/* toot card */
const cardCv=document.getElementById('cardCanvas');
if(cardCv){
 const cx=cardCv.getContext('2d');
 const faces=[['MAESTRO','/img/sticker-main.webp'],['LAUGH','/img/sticker-laugh.webp'],['GIGGLE','/img/sticker-giggle.webp'],['STAR','/img/sticker-star.webp'],['SHOCK','/img/sticker-shock.webp'],['SLEEP','/img/sticker-sleep.webp']];
 const imgs=faces.map(f=>{const im=new Image();im.src=f[1];return im});
 let faceI=Math.floor(Math.random()*faces.length),seed=Math.random()*1e9;
 const nameEl=document.getElementById('cardName'),walEl=document.getElementById('cardWallet'),stEl=document.getElementById('cardStatus');
 function hash(str){let h=2166136261;for(let i=0;i<str.length;i++){h^=str.charCodeAt(i);h=Math.imul(h,16777619)}return Math.abs(h)}
 function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
 function shortW(w){w=w.trim();return w.length>14?w.slice(0,6)+'...'+w.slice(-4):w}
 function cardData(){
  const name=(nameEl.value.trim()||'ANONYMOUS TOOTER').slice(0,28);
  const wal=walEl.value.trim();
  const num=String(1+hash((name+wal).toLowerCase())%9999).padStart(4,'0');
  return {name:name,wal:wal,num:num};
 }
 function draw(){
  const d=cardData(),R=rng(seed);
  const g=cx.createLinearGradient(0,0,1920,1080);
  g.addColorStop(0,'#3b1478');g.addColorStop(.55,'#240b57');g.addColorStop(1,'#150838');
  cx.fillStyle=g;cx.fillRect(0,0,1920,1080);
  const glow=cx.createRadialGradient(1450,480,60,1450,480,620);
  glow.addColorStop(0,'rgba(167,139,250,.55)');glow.addColorStop(1,'rgba(167,139,250,0)');
  cx.fillStyle=glow;cx.fillRect(0,0,1920,1080);
  for(let i=0;i<70;i++){const x=R()*1920,y=R()*1080,r=4+R()*42;
   const bg=cx.createRadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r);
   bg.addColorStop(0,'rgba(255,255,255,.85)');bg.addColorStop(.4,'rgba(196,181,253,.28)');bg.addColorStop(1,'rgba(124,58,237,.05)');
   cx.fillStyle=bg;cx.beginPath();cx.arc(x,y,r,0,6.29);cx.fill()}
  cx.strokeStyle='rgba(250,204,21,.8)';cx.lineWidth=5;cx.setLineDash([18,16]);
  cx.beginPath();cx.arc(1450,500,400,0,6.29);cx.stroke();cx.setLineDash([]);
  const im=imgs[faceI];
  cx.save();cx.beginPath();cx.arc(1450,500,365,0,6.29);cx.clip();
  if(im.complete&&im.naturalWidth)cx.drawImage(im,1085,135,730,730);
  cx.restore();
  cx.lineWidth=12;cx.strokeStyle='#a78bfa';cx.beginPath();cx.arc(1450,500,365,0,6.29);cx.stroke();
  cx.textAlign='left';
  cx.fillStyle='#facc15';cx.font='900 40px system-ui,sans-serif';
  cx.fillText('FIELD RECORD · INK CHAIN',110,150);
  cx.fillStyle='#ffffff';cx.font='1000 168px system-ui,sans-serif';
  cx.fillText('INKTOOT',100,330);
  cx.fillStyle='#facc15';cx.font='1000 120px system-ui,sans-serif';
  cx.fillText('$TOOT',104,462);
  cx.fillStyle='#ffffff';cx.font='900 64px system-ui,sans-serif';
  let nm=d.name;while(cx.measureText(nm).width>880&&nm.length>4)nm=nm.slice(0,-1);
  cx.fillText(nm,110,592);
  if(d.wal){cx.fillStyle='#c4b5fd';cx.font='700 44px ui-monospace,monospace';cx.fillText(shortW(d.wal),110,664)}
  cx.fillStyle='rgba(21,8,56,.8)';
  cx.beginPath();cx.roundRect(110,724,760,118,59);cx.fill();
  cx.strokeStyle='#facc15';cx.lineWidth=4;cx.stroke();
  cx.fillStyle='#facc15';cx.font='1000 56px system-ui,sans-serif';
  cx.fillText('TOOT Nº '+d.num+' · '+faces[faceI][0],160,800);
  cx.fillStyle='#e9d5ff';cx.font='650 42px system-ui,sans-serif';
  cx.fillText('Arrival music, bubbles as evidence.',110,930);
  cx.fillStyle='#facc15';cx.beginPath();cx.roundRect(110,962,300,72,36);cx.fill();
  cx.fillStyle='#2a1065';cx.font='1000 42px system-ui,sans-serif';cx.fillText('@toootink',140,1012);
  // funny sticker chorus + speech bubble
  imgs.forEach((im,i)=>{if(im.complete&&im.naturalWidth){const a=i/6*6.28;const x=1450+Math.cos(a)*455,y=500+Math.sin(a)*455;cx.save();cx.beginPath();cx.arc(x,y,72,0,6.29);cx.clip();cx.drawImage(im,x-72,y-72,144,144);cx.restore();cx.lineWidth=7;cx.strokeStyle='#fff';cx.beginPath();cx.arc(x,y,72,0,6.29);cx.stroke()}});
  cx.fillStyle='#ffffff';cx.beginPath();cx.roundRect(1210,72,430,112,56);cx.fill();
  cx.fillStyle='#2a1065';cx.font='1000 64px system-ui,sans-serif';cx.textAlign='center';cx.fillText('TOOT TOOT!',1425,146);cx.textAlign='left';
  cx.fillStyle='#facc15';for(let i=0;i<26;i++){const x=R()*1920,y=R()*1080;cx.save();cx.translate(x,y);cx.rotate(R()*3);cx.fillRect(-18,-5,36,10);cx.restore()}
  const post=document.getElementById('cardPost');
  if(post)post.href='https://twitter.com/intent/tweet?text='+encodeURIComponent(caption());
 }
 function caption(){const d=cardData();
  return 'Toot toot. '+d.name+' arrived before explanation.\nINKTOOT $TOOT is live on Ink.\nToot Nº '+d.num+' · toot.ink\n@toootink @inkonchain @hookitfun\nCA: 0x68DD0479A34124ea4AAC7106b7c0c371BF28D9A8';}
 function status(t){if(stEl)stEl.textContent=t}
 imgs.forEach(im=>im.addEventListener('load',draw));
 draw();
 [nameEl,walEl].forEach(el=>el.addEventListener('input',draw));
 document.getElementById('cardGen').addEventListener('click',()=>{seed=Math.random()*1e9;draw();status('Card generated. Expression: '+faces[faceI][0]+'. Download or share it.');});
 document.getElementById('cardShuffle').addEventListener('click',()=>{faceI=(faceI+1+Math.floor(Math.random()*(faces.length-1)))%faces.length;seed=Math.random()*1e9;draw();status('New face: '+faces[faceI][0]+'. Curators approve.');});
 document.getElementById('cardDownload').addEventListener('click',()=>{
  const a=document.createElement('a');a.download='inktoot-card-'+cardData().num+'.png';
  a.href=cardCv.toDataURL('image/png');a.click();status('PNG downloaded, 1920 by 1080. Ready for X.');});
 document.getElementById('cardCaption').addEventListener('click',async()=>{
  try{await navigator.clipboard.writeText(caption());status('Caption copied. Attach your PNG on X.')}
  catch(e){status(caption())}});
 document.getElementById('cardShare').addEventListener('click',()=>{
  cardCv.toBlob(async blob=>{
   const file=new File([blob],'inktoot-card-'+cardData().num+'.png',{type:'image/png'});
   try{
    if(navigator.canShare&&navigator.canShare({files:[file]})){await navigator.share({files:[file],text:caption()});status('Shared. Bubbles everywhere.')}
    else if(navigator.share){await navigator.share({text:caption(),url:'https://toot.ink'});status('Caption shared. Download PNG for image post.')}
    else{const a=document.createElement('a');a.download=file.name;a.href=URL.createObjectURL(blob);a.click();status('Share unavailable here. PNG downloaded instead.')}
   }catch(e){if(e.name!=='AbortError')status('Share cancelled or unavailable. Download PNG instead.')}
  },'image/png');});
}

