
const c=document.getElementById('bubbles');
if(c){const x=c.getContext('2d');let W,H,bs=[];
function rs(){W=c.width=c.offsetWidth*devicePixelRatio;H=c.height=c.offsetHeight*devicePixelRatio}
rs();addEventListener('resize',rs);
for(let i=0;i<46;i++)bs.push({x:Math.random(),y:Math.random(),r:4+Math.random()*22,s:.15+Math.random()*.5,w:Math.random()*6.28});
(function loop(t){x.clearRect(0,0,W,H);bs.forEach(b=>{b.y-=b.s/H*devicePixelRatio*2;if(b.y<-.05){b.y=1.05;b.x=Math.random()}
const px=(b.x+Math.sin(t/900+b.w)*.012)*W,py=b.y*H,r=b.r*devicePixelRatio;
const g=x.createRadialGradient(px-r*.3,py-r*.3,r*.1,px,py,r);g.addColorStop(0,'rgba(255,255,255,.85)');g.addColorStop(.35,'rgba(196,181,253,.35)');g.addColorStop(1,'rgba(124,58,237,.08)');
x.fillStyle=g;x.beginPath();x.arc(px,py,r,0,6.29);x.fill()});requestAnimationFrame(loop)})(0)}
let toots=0;const words=['TOOT!','TOOT TOOT!','LOUDER!','INK HEARS YOU!','BUBBLES EVERYWHERE!','ONE MORE!'];
function toot(){toots++;const m=document.querySelector('.mascot');if(m){m.classList.remove('tooting');void m.offsetWidth;m.classList.add('tooting')}
const el=document.getElementById('tootcount');if(el)el.textContent=words[Math.min(toots-1,words.length-1)]+'  x'+toots;
try{const AC=window.AudioContext||window.webkitAudioContext;const a=toot.ctx||(toot.ctx=new AC());const t=a.currentTime;
[523,659].forEach((f,i)=>{const o=a.createOscillator(),g=a.createGain();o.type='sawtooth';o.frequency.setValueAtTime(f,t+i*.16);o.frequency.exponentialRampToValueAtTime(f*1.18,t+i*.16+.14);
const fl=a.createBiquadFilter();fl.type='bandpass';fl.frequency.value=1100;fl.Q.value=1.2;
g.gain.setValueAtTime(0,t+i*.16);g.gain.linearRampToValueAtTime(.16,t+i*.16+.03);g.gain.exponentialRampToValueAtTime(.001,t+i*.16+.2);
o.connect(fl).connect(g).connect(a.destination);o.start(t+i*.16);o.stop(t+i*.16+.22)})}catch(e){}}
document.querySelectorAll('[data-toot]').forEach(b=>b.addEventListener('click',toot));
