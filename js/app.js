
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
 const sp=document.querySelector('.speech');
 if(sp&&toots)sp.textContent=phrases[Math.min(toots-1,phrases.length-1)];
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
 document.querySelectorAll('.mascot,.lab img,.cta img').forEach(m=>{
  m.classList.remove('tooting');void m.offsetWidth;m.classList.add('tooting')});
 let px=innerWidth/2,py=innerHeight/2;
 if(ev&&ev.clientX){px=ev.clientX;py=ev.clientY}
 burst(px,py);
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
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
const copyBtn=document.getElementById('copylink');
if(copyBtn)copyBtn.addEventListener('click',async()=>{
 try{await navigator.clipboard.writeText('https://toot.ink');copyBtn.textContent='COPIED: toot.ink'}
 catch(e){copyBtn.textContent='toot.ink'}
 setTimeout(()=>copyBtn.textContent='COPY OFFICIAL LINK',2200)});
