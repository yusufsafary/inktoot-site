import os
ROOT=os.path.dirname(os.path.abspath(__file__)); V=3
CSS=r"""
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:ui-rounded,system-ui,-apple-system,'Segoe UI',sans-serif;background:#150838;color:#fff;overflow-x:hidden;line-height:1.5}
body::before{content:"";position:fixed;inset:0;z-index:-2;background:radial-gradient(70% 50% at 50% 0%,#4c1d95 0%,#240b57 48%,#150838 100%)}
#bubbles{position:fixed;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none;opacity:.85}
a{color:inherit;text-decoration:none}img{max-width:100%;height:auto;display:block}
button{font:inherit}
.wrap{width:min(1120px,100% - 36px);margin-inline:auto}
/* nav */
nav{position:fixed;top:10px;left:12px;right:12px;z-index:60;background:rgba(36,11,87,.86);backdrop-filter:blur(16px);border:2px solid #7c3aed;border-radius:26px;box-shadow:0 16px 44px rgba(0,0,0,.45)}
.navrow{display:flex;align-items:center;gap:10px;padding:8px 8px 8px 12px}
.brand{display:flex;align-items:center;gap:9px;font-weight:1000;letter-spacing:.05em;font-size:17px}
.brand img{width:40px;height:40px;border-radius:50%;object-fit:cover;border:2px solid #facc15}
.brand small{display:block;font-size:9px;letter-spacing:.28em;color:#c4b5fd;font-weight:800}
.links{display:none}
.navtoot{margin-left:auto;background:#facc15;color:#2a1065;font-weight:1000;padding:11px 18px;border-radius:999px;border:0;cursor:pointer;box-shadow:0 5px 0 #a16207}
.navtoot:active{transform:translateY(4px);box-shadow:0 1px 0 #a16207}
.burger{width:44px;height:44px;border-radius:50%;border:2px solid #7c3aed;background:#2e1065;color:#fff;font-size:20px;cursor:pointer;flex:none}
.panel{display:none;padding:6px 12px 14px;grid-template-columns:1fr 1fr;gap:8px}
.panel.open{display:grid}
.panel a{background:#2e1065;border:1.5px solid #5b21b6;border-radius:16px;padding:13px 14px;font-weight:800;font-size:15px}
.panel a:active{background:#4c1d95}
@media(min-width:900px){
 nav{left:50%;right:auto;transform:translateX(-50%);width:min(1120px,100% - 48px);border-radius:999px}
 .burger{display:none}.panel{display:none!important}
 .links{display:flex;gap:22px;margin-left:auto;font-weight:750;font-size:15px}
 .links a{opacity:.92}.links a:hover{color:#facc15}
 .navtoot{margin-left:22px}
}
/* hero */
.hero{position:relative;padding:104px 0 40px;text-align:center}
.herogrid{display:flex;flex-direction:column}
.herogrid>div:last-child{order:-1}
.kicker{display:inline-block;background:#facc15;color:#2a1065;font-weight:1000;padding:8px 18px;border-radius:999px;transform:rotate(-2deg);font-size:12.5px;letter-spacing:.14em;box-shadow:0 8px 24px rgba(250,204,21,.35);animation:wiggle 3.2s ease-in-out infinite}
@keyframes wiggle{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(1.6deg) translateY(-2px)}}
.stage{position:relative;width:min(66vw,300px);aspect-ratio:1/1;margin:30px auto 10px}
.ring{position:absolute;inset:-7%;border:3px dashed rgba(250,204,21,.65);border-radius:50%;animation:spin 26s linear infinite}
.ring.r2{inset:-15%;border-color:rgba(167,139,250,.4);animation-duration:44s;animation-direction:reverse}
@keyframes spin{to{transform:rotate(360deg)}}
.mascot{position:relative;width:100%;height:100%;aspect-ratio:1/1;object-fit:cover;border-radius:50%;border:5px solid #a78bfa;box-shadow:0 34px 90px rgba(0,0,0,.6),0 0 70px rgba(124,58,237,.65);animation:bob 2.8s ease-in-out infinite;cursor:pointer;-webkit-tap-highlight-color:transparent}
@keyframes bob{0%,100%{transform:translateY(0) rotate(-1.4deg)}50%{transform:translateY(-15px) rotate(1.4deg)}}
.mascot.tooting{animation:tootpop .5s ease-in-out}
@keyframes tootpop{0%{transform:scale(1)}30%{transform:scale(1.1) rotate(-4deg)}60%{transform:scale(.94) rotate(3deg)}100%{transform:scale(1)}}
.mini{position:absolute;width:27%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:32%;border:3px solid #fff;box-shadow:0 16px 36px rgba(0,0,0,.5);z-index:2}
.mini.a{left:-17%;bottom:4%;transform:rotate(-9deg);animation:bob 3.4s ease-in-out infinite}
.mini.b{right:-16%;top:2%;transform:rotate(8deg);animation:bob 3s .5s ease-in-out infinite}
.mini.c{right:-13%;bottom:-4%;width:23%;transform:rotate(-6deg);animation:bob 3.8s 1s ease-in-out infinite}
.speech{position:absolute;z-index:3;top:-4%;left:50%;transform:translateX(-50%) rotate(-3deg);background:#fff;color:#2a1065;font-weight:1000;padding:9px 18px;border-radius:999px;font-size:15px;white-space:nowrap;box-shadow:0 12px 30px rgba(0,0,0,.4);transition:transform .18s}
.speech::after{content:"";position:absolute;left:50%;bottom:-8px;width:16px;height:16px;background:#fff;transform:translateX(-50%) rotate(45deg);border-radius:3px}
h1{font-size:clamp(54px,15vw,132px);line-height:.9;font-weight:1000;letter-spacing:-.015em;text-shadow:0 7px 0 #4c1d95;margin-top:18px}
h1 .tick{color:#facc15}
.sub{max-width:620px;margin:20px auto 0;font-size:clamp(16.5px,4.5vw,21px);line-height:1.62;color:#e9d5ff;font-weight:600;padding-inline:4px}
.sub b{color:#facc15}
.btnrow{display:flex;flex-direction:column;gap:13px;justify-content:center;margin-top:30px;padding-inline:6px}
.btn{background:#facc15;color:#2a1065;font-weight:1000;font-size:19px;padding:17px 32px;border-radius:999px;border:0;cursor:pointer;box-shadow:0 8px 0 #a16207;transition:transform .12s,box-shadow .12s;text-align:center}
.btn:active{transform:translateY(6px);box-shadow:0 2px 0 #a16207}
.btn.ghost{background:rgba(46,16,101,.7);color:#fff;box-shadow:inset 0 0 0 3px #a78bfa}
#tootcount{margin-top:18px;font-weight:850;color:#c4b5fd;font-size:14.5px;min-height:22px;letter-spacing:.02em}
.herostats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:30px}
.herostats div{background:rgba(36,11,87,.72);border:1.5px dashed #7c3aed;border-radius:18px;padding:14px 6px}
.herostats b{display:block;color:#facc15;font-size:clamp(19px,5.4vw,30px);font-weight:1000}
.herostats span{color:#c4b5fd;font-size:10.5px;font-weight:800;letter-spacing:.1em}
@media(min-width:900px){
 .hero{padding-top:150px;text-align:left}
 .herogrid{display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:center}
 .herogrid>div:last-child{order:0}
 .stage{width:min(34vw,440px);margin:0 auto}
 h1{margin-top:22px}.sub{margin-inline:0;padding:0}
 .btnrow{flex-direction:row;justify-content:flex-start;padding:0}
 .herostats{max-width:560px}
}
@media(max-width:899px){.btnrow .btn{width:100%}}
/* marquee */
.marquee{background:#facc15;color:#2a1065;font-weight:1000;overflow:hidden;white-space:nowrap;padding:13px 0;transform:rotate(-1.3deg) scale(1.03);margin:44px 0 6px;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.marquee.rev{background:#7c3aed;color:#fff;transform:rotate(1.1deg) scale(1.03);margin:0 0 10px}
.marquee .track{display:inline-flex;animation:scroll 18s linear infinite;font-size:19px}
.marquee.rev .track{animation-direction:reverse;animation-duration:24s}
.marquee span{padding-right:34px}
@keyframes scroll{to{transform:translateX(-50%)}}
/* sections */
section{padding:64px 0 8px;scroll-margin-top:92px}
.eyebrow{color:#facc15;font-weight:1000;letter-spacing:.24em;font-size:12px;margin-bottom:14px}
h2{font-size:clamp(36px,9.5vw,62px);font-weight:1000;line-height:1.0;letter-spacing:-.01em}
h2 span{color:#facc15}
.lead{color:#ddd6fe;font-size:17.5px;line-height:1.7;max-width:720px;font-weight:550;margin-top:18px}
.lead b{color:#fff}
.js .reveal{opacity:0;transform:translateY(28px);transition:opacity .55s ease,transform .55s ease}
.js .reveal.in{opacity:1;transform:none}
.cards{display:grid;gap:16px;margin-top:36px}
@media(min-width:820px){.cards{grid-template-columns:repeat(3,1fr)}}
.card{background:linear-gradient(165deg,#2e1065,#1d0745);border:2px solid #5b21b6;border-radius:28px;padding:24px;position:relative;overflow:hidden;transition:transform .25s,border-color .25s}
.card:hover{transform:translateY(-7px) rotate(-.7deg);border-color:#facc15}
.card img{width:104px;height:104px;object-fit:cover;border-radius:26px;border:3px solid #fff;transform:rotate(-4deg);margin-bottom:16px;box-shadow:0 14px 30px rgba(0,0,0,.45)}
.card .no{position:absolute;top:18px;right:20px;color:#7c3aed;font-weight:1000;font-size:15px;letter-spacing:.15em}
.card h3{font-size:23px;margin-bottom:9px;line-height:1.2}
.card p{color:#ddd6fe;line-height:1.68;font-size:16px}
.card p b{color:#facc15}
/* ritual */
.ritual{display:grid;gap:14px;margin-top:36px}
@media(min-width:820px){.ritual{grid-template-columns:repeat(3,1fr)}}
.step{display:flex;gap:16px;align-items:flex-start;background:rgba(36,11,87,.72);border:2px dashed #7c3aed;border-radius:26px;padding:22px}
.step .n{flex:none;width:52px;height:52px;border-radius:50%;background:#facc15;color:#2a1065;font-weight:1000;font-size:22px;display:grid;place-items:center;box-shadow:0 6px 0 #a16207}
.step h3{font-size:20px;margin-bottom:6px}.step p{color:#ddd6fe;line-height:1.62;font-size:15.5px}
/* gallery */
.family{border-radius:30px;border:3px solid #7c3aed;box-shadow:0 28px 80px rgba(0,0,0,.55);width:100%;margin-top:36px}
.stickers{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:14px}
@media(min-width:820px){.stickers{grid-template-columns:repeat(6,1fr)}}
.stickers figure{text-align:center}
.stickers img{width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:24px;border:3px solid #fff;transition:transform .25s;cursor:pointer}
.stickers figure:nth-child(odd) img{transform:rotate(-3deg)}
.stickers figure:nth-child(even) img{transform:rotate(3deg)}
.stickers img:hover{transform:rotate(0) scale(1.07)}
.stickers figcaption{margin-top:8px;font-size:12px;font-weight:850;letter-spacing:.08em;color:#c4b5fd}
/* sound lab */
.lab{margin-top:36px;background:linear-gradient(160deg,#3b1478,#1d0745);border:2px solid #7c3aed;border-radius:34px;padding:34px 22px;text-align:center;position:relative;overflow:hidden}
.lab img{width:150px;height:150px;object-fit:cover;border-radius:50%;border:4px solid #facc15;margin:0 auto 18px;animation:bob 2.8s ease-in-out infinite;cursor:pointer}
.lab h3{font-size:clamp(28px,7vw,42px);font-weight:1000}
.lab p{color:#ddd6fe;max-width:520px;margin:12px auto 0;line-height:1.68}
.meter{display:flex;gap:5px;justify-content:center;align-items:flex-end;height:52px;margin:26px 0 8px}
.meter i{width:11px;border-radius:6px;background:#4c1d95;height:14px;transition:height .18s,background .18s}
.meter i.on{background:#facc15}
.rank{font-weight:1000;color:#facc15;letter-spacing:.06em;min-height:24px}
.bigtoot{margin-top:20px;font-size:23px;padding:20px 44px}
/* stats + table */
.stats{display:grid;grid-template-columns:1fr 1fr;gap:13px;margin-top:34px}
@media(min-width:820px){.stats{grid-template-columns:repeat(4,1fr)}}
.stat{background:linear-gradient(165deg,#2e1065,#1d0745);border:2px dashed #7c3aed;border-radius:24px;padding:24px 14px;text-align:center}
.stat b{display:block;font-size:clamp(27px,7vw,42px);color:#facc15;font-weight:1000}
.stat span{color:#c4b5fd;font-weight:800;font-size:11.5px;letter-spacing:.1em}
.rows{margin-top:30px;border:2px solid #5b21b6;border-radius:26px;overflow:hidden}
.row{display:flex;justify-content:space-between;gap:18px;padding:18px 20px;background:rgba(36,11,87,.72);font-size:16px}
.row:nth-child(even){background:rgba(46,16,101,.72)}
.row b{color:#facc15;text-align:right;white-space:nowrap}
.row span{color:#e9d5ff;font-weight:650}
/* faq */
details{background:rgba(36,11,87,.78);border:2px solid #5b21b6;border-radius:22px;padding:20px 22px;margin-top:13px}
summary{font-weight:900;font-size:17.5px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:14px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";color:#facc15;font-size:24px;line-height:1}
details[open ] summary::after{content:"–"}
details p{color:#ddd6fe;line-height:1.7;margin-top:13px;font-size:16px}
/* inner pages */
.pagehero{padding:132px 0 10px;text-align:center}
.pagehero .stage{width:min(56vw,240px);margin-top:34px}
.pagehero h1{font-size:clamp(44px,12vw,88px)}
.pagehero .sub{margin-inline:auto}
.prose{max-width:800px;margin:0 auto;padding:44px 0 10px}
.prose h3{font-size:clamp(24px,6vw,32px);margin:38px 0 12px;color:#facc15;line-height:1.15}
.prose p,.prose li{color:#e9d5ff;line-height:1.78;font-size:17px;margin-bottom:14px}
.prose ul{padding-left:22px}
.prose b{color:#fff}
.note{background:linear-gradient(160deg,#3b1478,#240b57);border:2px dashed #facc15;border-radius:24px;padding:22px;margin:28px 0}
.note p{margin:0}
.cta{margin:70px auto 90px;text-align:center;background:linear-gradient(160deg,#4c1d95,#240b57);border:2px solid #7c3aed;border-radius:36px;padding:46px 22px;position:relative;overflow:hidden}
.cta img{width:128px;height:128px;object-fit:cover;border-radius:50%;border:4px solid #facc15;margin:0 auto 18px;animation:bob 2.8s ease-in-out infinite;cursor:pointer}
.cta h2{font-size:clamp(34px,9vw,56px)}
.cta p{color:#ddd6fe;margin:16px auto 26px;max-width:520px;line-height:1.68}
.cta .btnrow{margin-top:0}
@media(min-width:900px){.cta .btnrow{justify-content:center}}
/* footer */
footer{background:rgba(13,5,38,.92);padding:60px 0 120px;border-top:2px solid #3b1478;margin-top:30px}
@media(min-width:900px){footer{padding-bottom:44px}}
.fgrid{display:grid;gap:34px}
@media(min-width:820px){.fgrid{grid-template-columns:2fr 1fr 1fr 1.2fr}}
.fbrand{display:flex;align-items:center;gap:12px;font-weight:1000;font-size:20px;margin-bottom:14px}
.fbrand img{width:52px;height:52px;border-radius:50%;object-fit:cover;border:2px solid #facc15}
footer h4{margin-bottom:13px;font-size:13px;letter-spacing:.2em;color:#facc15}
footer a{display:block;color:#c4b5fd;padding:6px 0;font-weight:650;font-size:15.5px}
footer a:hover{color:#fff}
footer p{color:#a78bfa;line-height:1.68;font-size:15.5px}
.copy{margin-top:38px;padding-top:20px;border-top:1px solid #3b1478;color:#8b7bb8;font-size:13.5px;line-height:1.65}
/* mobile dock */
.dock{position:fixed;left:14px;right:14px;bottom:12px;z-index:60;display:flex;align-items:center;justify-content:space-around;background:rgba(36,11,87,.92);backdrop-filter:blur(16px);border:2px solid #7c3aed;border-radius:999px;padding:8px 10px;box-shadow:0 18px 44px rgba(0,0,0,.55)}
.dock a{font-weight:850;font-size:13.5px;color:#ddd6fe;padding:8px 6px}
.dock button{background:#facc15;color:#2a1065;border:0;font-weight:1000;font-size:16px;padding:13px 26px;border-radius:999px;box-shadow:0 5px 0 #a16207;cursor:pointer}
.dock button:active{transform:translateY(4px);box-shadow:0 1px 0 #a16207}
@media(min-width:900px){.dock{display:none}}

/* holder toot + toot card */
.livepanel{background:linear-gradient(165deg,#34107c,#1d0745);border:2px solid #7c3aed;border-radius:32px;padding:26px 20px;text-align:center;position:relative;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.45)}
.livepanel::before{content:"";position:absolute;inset:-40% -20% auto;height:70%;background:radial-gradient(50% 100% at 50% 0%,rgba(250,204,21,.28),transparent 70%);pointer-events:none}
.livedot{display:inline-flex;align-items:center;gap:9px;background:rgba(21,8,56,.75);border:1.5px solid #facc15;color:#facc15;font-weight:1000;letter-spacing:.16em;font-size:12px;padding:8px 16px;border-radius:999px}
.livedot i{width:10px;height:10px;border-radius:50%;background:#4ade80;box-shadow:0 0 0 0 rgba(74,222,128,.7);animation:pulse 1.6s infinite}
@keyframes pulse{70%{box-shadow:0 0 0 10px rgba(74,222,128,0)}100%{box-shadow:0 0 0 0 rgba(74,222,128,0)}}
.holderimg{width:min(52vw,230px);aspect-ratio:1/1;object-fit:cover;border-radius:50%;border:5px solid #a78bfa;margin:22px auto 6px;box-shadow:0 26px 60px rgba(0,0,0,.55),0 0 60px rgba(124,58,237,.6);animation:bob 2.8s ease-in-out infinite;cursor:pointer;position:relative}
.holderimg.tooting{animation:tootpop .5s ease-in-out}
.bigcount{font-size:clamp(56px,16vw,96px);font-weight:1000;line-height:1;color:#facc15;text-shadow:0 6px 0 #4c1d95}
.countlabel{letter-spacing:.24em;font-weight:900;color:#c4b5fd;font-size:12px;margin-top:6px}
.curatornote{margin:18px auto 0;max-width:520px;color:#e9d5ff;font-weight:650;min-height:26px}
.curatornote b{color:#facc15;letter-spacing:.14em;font-size:12px;display:block;margin-bottom:4px}
.feed{list-style:none;margin:22px auto 0;max-width:560px;text-align:left;display:grid;gap:9px}
.feed li{display:flex;justify-content:space-between;gap:14px;background:rgba(21,8,56,.72);border:1.5px dashed #5b21b6;border-radius:16px;padding:12px 16px;font-weight:750;color:#e9d5ff;animation:feedin .45s ease}
.feed li b{color:#facc15;white-space:nowrap}
.feed li span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
@keyframes feedin{from{opacity:0;transform:translateY(-10px) scale(.97)}to{opacity:1;transform:none}}
.cardlab{background:linear-gradient(165deg,#2e1065,#1d0745);border:2px solid #5b21b6;border-radius:32px;padding:24px 18px;box-shadow:0 30px 70px rgba(0,0,0,.45)}
.cardlab label{display:block;font-weight:900;letter-spacing:.12em;font-size:12.5px;color:#c4b5fd;margin:16px 0 8px}
.cardlab input{width:100%;background:#150838;border:2px solid #7c3aed;border-radius:16px;color:#fff;font:inherit;font-weight:700;padding:16px;font-size:17px;outline:none}
.cardlab input:focus{border-color:#facc15;box-shadow:0 0 0 4px rgba(250,204,21,.22)}
#cardCanvas{width:100%;height:auto;border-radius:20px;border:3px solid #a78bfa;margin-top:20px;box-shadow:0 24px 60px rgba(0,0,0,.55);background:#240b57}
.cardbtns{display:grid;grid-template-columns:1fr 1fr;gap:11px;margin-top:18px}
.cardbtns .btn{font-size:16px;padding:16px 10px}
.cardbtns .wide{grid-column:1/-1}
.cardstatus{min-height:24px;margin-top:14px;color:#c4b5fd;font-weight:800;text-align:center}
@media(min-width:820px){.cardlab{padding:34px}.cardbtns{grid-template-columns:repeat(3,1fr)}.cardbtns .wide{grid-column:auto}}
/* burst */
.burst{position:fixed;z-index:80;pointer-events:none;font-weight:1000;color:#facc15;text-shadow:0 3px 0 #4c1d95;animation:burstfly 1s ease-out forwards}
@keyframes burstfly{0%{transform:translate(-50%,-50%) scale(.6) rotate(-6deg);opacity:1}100%{transform:translate(-50%,-190%) scale(1.25) rotate(5deg);opacity:0}}
.bubblebit{position:fixed;z-index:79;pointer-events:none;border-radius:50%;background:radial-gradient(circle at 32% 30%,rgba(255,255,255,.95),rgba(196,181,253,.4) 45%,rgba(124,58,237,.12));animation:bubblefly 1.15s ease-out forwards}
@keyframes bubblefly{0%{transform:translate(-50%,-50%) scale(.5);opacity:1}100%{transform:translate(calc(-50% + var(--dx)),calc(-50% + var(--dy))) scale(1.15);opacity:0}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.reveal{opacity:1;transform:none}}
"""
JS=r"""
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
  cx.fillStyle='#2a1065';cx.font='1000 42px system-ui,sans-serif';cx.fillText('toot.ink',158,1012);
  const post=document.getElementById('cardPost');
  if(post)post.href='https://twitter.com/intent/tweet?text='+encodeURIComponent(caption());
 }
 function caption(){const d=cardData();
  return 'Toot toot. '+d.name+' arrived before explanation.\nINKTOOT $TOOT, loudest blob on Ink.\nToot Nº '+d.num+' · toot.ink\n@inkonchain @hookitfun';}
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

"""
NAV=f"""<nav><div class="navrow">
<a class="brand" href="/"><img src="/img/favicon.webp?v={V}" width="40" height="40" alt="INKTOOT mascot"><span>INKTOOT<small>$TOOT · INK</small></span></a>
<div class="links"><a href="/#card">Toot Card</a><a href="/tokenomics">Tokenomics</a><a href="/whitepaper">Whitepaper</a><a href="/docs">Docs</a><a href="/swap">Swap</a><a href="/about">About</a></div>
<button class="navtoot" data-toot>TOOT!</button>
<button class="burger" aria-label="Open menu" aria-expanded="false">☰</button></div>
<div class="panel"><a href="/#card">Toot Card</a><a href="/#holder">Holder Toot</a><a href="/tokenomics">Tokenomics</a><a href="/whitepaper">Whitepaper</a><a href="/docs">Docs</a><a href="/swap">Swap</a><a href="/about">About</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a><a href="/disclaimer">Disclaimer</a></div></nav>"""
FOOT=f"""<footer><div class="wrap"><div class="fgrid">
<div><div class="fbrand"><img src="/img/favicon.webp?v={V}" width="52" height="52" alt="INKTOOT mascot">INKTOOT</div>
<p>A sound arrives before a holder list does. Purple blob, golden trumpet, bubbles as evidence. Curators remain puzzled, delighted, slightly deaf.</p></div>
<div><h4>PROJECT</h4><a href="/">Home</a><a href="/#card">Toot Card</a><a href="/#holder">Holder Toot</a><a href="/tokenomics">Tokenomics</a><a href="/whitepaper">Whitepaper</a><a href="/docs">Docs</a><a href="/swap">Swap</a><a href="/about">About</a></div>
<div><h4>LEGAL</h4><a href="/terms">Terms of Use</a><a href="/privacy">Privacy Policy</a><a href="/disclaimer">Disclaimer</a></div>
<div><h4>CONTRACTS</h4><p>$TOOT contract publishes here at launch. Pool soon on Hookit, Ink chain. Until publication, every claimed address is an imitator wearing purple.</p><a href="https://www.hookit.fun" rel="noopener">Hookit</a><a href="https://inkonchain.com" rel="noopener">Ink</a></div>
</div><div class="copy">INKTOOT $TOOT · toot.ink · Meme first, promises never. Verify contract address on toot.ink before signing anything. Sound effects are local, joy is transferable.</div></div></footer>
<div class="dock"><a href="/">Home</a><button data-toot>TOOT!</button><a href="/#card">Card</a></div>"""
CTA=f"""<div class="wrap"><div class="cta reveal">
<img data-toot src="/img/mascot.webp?v={V}" width="128" height="128" alt="INKTOOT blowing a golden trumpet" loading="lazy">
<h2>Silence had <span>one job.</span></h2>
<p>Contract address publishes on toot.ink at launch. Until then, rehearse. History favors loud arrivals with excellent timing.</p>
<div class="btnrow"><button class="btn" data-toot>TOOT TOOT!</button><a class="btn ghost" href="/swap">Pool status</a></div>
</div></div>"""
def page(title,desc,body):
 return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://toot.ink/img/family.webp">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/img/favicon.webp?v={V}">
<link rel="stylesheet" href="/css/style.css?v={V}"></head><body>
<canvas id="bubbles" aria-hidden="true"></canvas>{NAV}{body}{FOOT}
<script src="/js/app.js?v={V}"></script></body></html>"""
def stage(speech="TOOT TOOT!"):
 return f"""<div class="stage"><div class="ring"></div><div class="ring r2"></div>
<div class="speech">{speech}</div>
<img class="mascot" data-toot src="/img/mascot.webp?v={V}" width="760" height="760" alt="INKTOOT, a glossy purple ink blob blowing a golden trumpet">
<img class="mini a" src="/img/sticker-laugh.webp?v={V}" width="170" height="170" alt="Laughing INKTOOT sticker" loading="lazy">
<img class="mini b" src="/img/sticker-giggle.webp?v={V}" width="150" height="160" alt="Giggling INKTOOT sticker" loading="lazy">
<img class="mini c" src="/img/sticker-star.webp?v={V}" width="155" height="165" alt="Star eyed INKTOOT sticker" loading="lazy"></div>"""
def marquee(words,rev=False):
 seq="".join(f"<span>{w}</span>" for w in words)
 return f'<div class="marquee{" rev" if rev else ""}" aria-hidden="true"><div class="track">{seq}{seq}</div></div>'
home=f"""
<header class="hero"><div class="wrap"><div class="herogrid">
<div><div class="kicker">FIELD RECORD · INK CHAIN · UNEXPLAINED SOUND</div>
<h1>INKTOOT<br><span class="tick">$TOOT</span></h1>
<p class="sub">Scholars call it an <b>acoustic anomaly</b>. Holders call it arrival music. A purple ink blob lifts a golden trumpet, cheeks inflate, bubbles testify. <b>Toot toot.</b> Chain turns around.</p>
<div class="btnrow"><button class="btn" data-toot>TOOT TOOT!</button><a class="btn ghost" href="/#card">Make my Toot Card</a></div>
<div id="tootcount">Tap INKTOOT. Sound on. Curiosity rewarded.</div>
<div class="herostats"><div><b>1B</b><span>SUPPLY PLANNED</span></div><div><b>4%</b><span>SWAP FEE PLANNED</span></div><div><b>SOON</b><span>POOL STATUS</span></div></div></div>
<div>{stage()}</div>
</div></div></header>
{marquee(["TOOT TOOT!","$TOOT","BUBBLES AS EVIDENCE","INKTOOT","HOLDER ARRIVING","SOUND BEFORE EXPLANATION"])}
{marquee(["CURATORS PUZZLED","CHEEKS INFLATED","TRUMPET RAISED","SILENCE RETIRED","INK HEARS YOU"],True)}
<section><div class="wrap">
<div class="eyebrow reveal">OBSERVATIONS FROM A VERY SERIOUS CURATOR</div>
<h2 class="reveal">Cute at first glance.<br><span>Unsettlingly memorable</span> after.</h2>
<p class="lead reveal">Serious memes survive because a stranger can repeat a signal without a lecture. INKTOOT reduces identity to <b>one blob, one trumpet, two syllables</b>. Academic language merely gives delight a lab coat.</p>
<div class="cards">
<article class="card reveal"><span class="no">OBS. 01</span><img src="/img/sticker-laugh.webp?v={V}" width="170" height="170" alt="Laughing INKTOOT" loading="lazy"><h3>Sound precedes explanation</h3><p>Price moves, trumpet answers. Holder arrives, trumpet celebrates louder. <b>Toot toot</b> travels faster than a paragraph and needs no translation.</p></article>
<article class="card reveal"><span class="no">OBS. 02</span><img src="/img/sticker-shock.webp?v={V}" width="180" height="130" alt="Surprised INKTOOT blowing a bubble" loading="lazy"><h3>Bubbles provide evidence</h3><p>Every blast releases glossy ink bubbles, visible proof of joy. Stickers carry a specimen into chats, timelines, and suspiciously quiet group calls.</p></article>
<article class="card reveal"><span class="no">OBS. 03</span><img src="/img/sticker-star.webp?v={V}" width="155" height="165" alt="Star eyed INKTOOT" loading="lazy"><h3>Purple means provenance</h3><p>Ink purple, trumpet gold, home chain Ink. Launch venue Hookit, pool soon. A mascot with coordinates, not a random animal in costume.</p></article>
</div></div></section>
<section><div class="wrap">
<div class="eyebrow reveal">RITUAL, DOCUMENTED WITH UNNECESSARY PRECISION</div>
<h2 class="reveal">Arrival takes <span>three seconds.</span></h2>
<div class="ritual">
<div class="step reveal"><div class="n">1</div><div><h3>Cheeks inflate</h3><p>Air gathers. Eyes widen. Nearby silence begins packing a tiny suitcase.</p></div></div>
<div class="step reveal"><div class="n">2</div><div><h3>Trumpet declares</h3><p>Toot toot crosses a timeline. Curators look up from charts and pretend professionalism survived.</p></div></div>
<div class="step reveal"><div class="n">3</div><div><h3>Bubbles testify</h3><p>Ink bubbles drift onward as receipts. A holder has arrived, joy has witnesses.</p></div></div>
</div></div></section>
<section><div class="wrap">
<div class="eyebrow reveal">SPECIMEN FAMILY</div>
<h2 class="reveal">One blob became <span>a chorus.</span></h2>
<p class="lead reveal">Giggling, laughing, star eyed, sleepy, astonished. A complete emotional range for market weather, each expression ready for sticker duty.</p>
<img class="family reveal" src="/img/family.webp?v={V}" width="1500" height="500" alt="INKTOOT family of purple trumpet blobs" loading="lazy">
<div class="stickers">
<figure class="reveal"><img data-toot src="/img/sticker-giggle.webp?v={V}" width="150" height="160" alt="Giggling INKTOOT" loading="lazy"><figcaption>GIGGLE</figcaption></figure>
<figure class="reveal"><img data-toot src="/img/sticker-laugh.webp?v={V}" width="170" height="170" alt="Laughing INKTOOT" loading="lazy"><figcaption>LAUGH</figcaption></figure>
<figure class="reveal"><img data-toot src="/img/sticker-star.webp?v={V}" width="155" height="165" alt="Star eyed INKTOOT" loading="lazy"><figcaption>STAR</figcaption></figure>
<figure class="reveal"><img data-toot src="/img/sticker-sleep.webp?v={V}" width="160" height="115" alt="Sleepy INKTOOT" loading="lazy"><figcaption>SLEEP</figcaption></figure>
<figure class="reveal"><img data-toot src="/img/sticker-shock.webp?v={V}" width="180" height="130" alt="Astonished INKTOOT" loading="lazy"><figcaption>SHOCK</figcaption></figure>
<figure class="reveal"><img data-toot src="/img/sticker-main.webp?v={V}" width="425" height="455" alt="INKTOOT with golden trumpet" loading="lazy"><figcaption>MAESTRO</figcaption></figure>
</div></div></section>
<section id="holder"><div class="wrap">
<div class="eyebrow reveal">HOLDER TOOT · LIVE REHEARSAL PANEL</div>
<h2 class="reveal">Arrive loudly. <span>Leave bubbles.</span></h2>
<p class="lead reveal">Pool soon, rehearsal open now. Press once and INKTOOT performs a full arrival ceremony: trumpet, pitch, bubbles, rank, feed entry. Counter lives on your device, honest as a lab notebook.</p>
<div class="livepanel reveal">
<div class="livedot"><i></i>REHEARSAL LIVE</div>
<img class="holderimg" data-toot src="/img/mascot.webp?v={V}" width="760" height="760" alt="INKTOOT performing a holder arrival toot" loading="lazy">
<div class="bigcount" id="holderCount">0</div>
<div class="countlabel">TOOTS RECORDED ON YOUR DEVICE</div>
<div class="meter" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
<div class="rank" id="rank">RANK: SILENCE, FOR NOW</div>
<button class="btn bigtoot" data-toot>TOOT TOOT!</button>
<div class="curatornote"><b>CURATOR NOTE</b><span id="curatorNote">Silence observed. Trumpet remains suspiciously ready.</span></div>
<ul class="feed" id="tootFeed" aria-live="polite"></ul>
</div></div></section>
<section id="card"><div class="wrap">
<div class="eyebrow reveal">TOOT CARD · PERSONAL SPECIMEN FOR X</div>
<h2 class="reveal">Your name. <span>Your toot number.</span></h2>
<p class="lead reveal">Enter a name or wallet, receive a 1920 by 1080 arrival card with a random expression. Download it, share it, post it. Scholars may call it identity. Timeline will call it adorable.</p>
<div class="cardlab reveal">
<label for="cardName">NAME OR X HANDLE</label>
<input id="cardName" type="text" maxlength="28" placeholder="e.g. @yourhandle" autocomplete="off">
<label for="cardWallet">WALLET, OPTIONAL</label>
<input id="cardWallet" type="text" maxlength="64" placeholder="0x..." autocomplete="off" spellcheck="false">
<canvas id="cardCanvas" width="1920" height="1080" aria-label="Personal INKTOOT card preview"></canvas>
<div class="cardbtns">
<button class="btn wide" id="cardGen" type="button">GENERATE MY CARD</button>
<button class="btn ghost" id="cardShuffle" type="button">Shuffle face</button>
<button class="btn" id="cardDownload" type="button">Download PNG</button>
<button class="btn ghost" id="cardShare" type="button">Share card</button>
<button class="btn ghost" id="cardCaption" type="button">Copy caption</button>
<a class="btn ghost" id="cardPost" href="https://twitter.com/intent/tweet" target="_blank" rel="noopener">Post on X</a>
</div>
<div class="cardstatus" id="cardStatus">Card renders locally. Wallet never leaves your device.</div>
</div></div></section>
<section><div class="wrap">
<div class="eyebrow reveal">PLANNED LAUNCH SHAPE</div>
<h2 class="reveal">Numbers, kept <span>honest.</span></h2>
<p class="lead reveal">$TOOT has not launched yet. Planned shape follows a proven Hookit pattern, locked only when a contract address publishes on toot.ink.</p>
<div class="stats">
<div class="stat reveal"><b>1B</b><span>SUPPLY PLANNED</span></div>
<div class="stat reveal"><b>ETH</b><span>PAIR PLANNED</span></div>
<div class="stat reveal"><b>4%</b><span>SWAP FEE PLANNED</span></div>
<div class="stat reveal"><b>0</b><span>DEV BUY PLANNED</span></div>
</div>
<div class="btnrow reveal"><a class="btn ghost" href="/tokenomics">Full tokenomics</a></div>
</div></section>
<section><div class="wrap">
<div class="eyebrow reveal">QUESTIONS FROM A SKEPTICAL SEMINAR</div>
<h2 class="reveal">Asked loudly. <span>Answered plainly.</span></h2>
<details class="reveal"><summary>Has $TOOT launched?</summary><p>No. Pool soon on Hookit, Ink chain. Contract address publishes on toot.ink at launch, nowhere earlier, nowhere sneakier.</p></details>
<details class="reveal"><summary>Why a trumpet blob?</summary><p>Because sound is a memory device. Two syllables, one silhouette, instant recognition. A whitepaper can explain utility, a toot makes a stranger smile first.</p></details>
<details class="reveal"><summary>What is a Toot Card?</summary><p>A personal 1920 by 1080 arrival specimen with your name, a random expression, and a toot number derived from your input. Generation happens locally in your browser.</p></details>
<details class="reveal"><summary>Is profit promised?</summary><p>Never. Meme entertainment carries real risk, including a fall to zero. Trumpet volume is not financial advice.</p></details>
<details class="reveal"><summary>How can imitators be avoided?</summary><p>Trust only a contract address published on toot.ink. Copied logos are cheap, official publication is a checkpoint.</p></details>
</div></section>
{CTA}
"""
def inner(kicker,title,sub,body,speech="TOOT TOOT!"):
 return f"""<header class="pagehero"><div class="wrap">
<div class="kicker">{kicker}</div>{stage(speech)}
<h1>{title}</h1><p class="sub">{sub}</p></div></header>
{marquee(["TOOT TOOT!","$TOOT","INKTOOT","BUBBLES AS EVIDENCE","POOL SOON"])}
<div class="wrap"><main class="prose">{body}</main></div>{CTA}"""
pages={
"index.html":page("INKTOOT $TOOT, loudest blob on Ink","INKTOOT is a glossy purple ink blob with a golden trumpet on Ink. Toot toot, bubbles as evidence. $TOOT pool soon on Hookit.",home),
"tokenomics.html":page("Tokenomics, INKTOOT $TOOT","Planned $TOOT tokenomics on Ink via Hookit. 1B supply, ETH pair, 4 percent swap fee, zero dev buy planned.",inner(
"NUMBERS WITH A TRUMPET","Tokenomics","Planned launch shape, stated plainly. Locked only when a contract address publishes on toot.ink.",
f"""<div class="stats"><div class="stat"><b>1B</b><span>SUPPLY</span></div><div class="stat"><b>ETH</b><span>PAIR</span></div><div class="stat"><b>4%</b><span>SWAP FEE</span></div><div class="stat"><b>0</b><span>DEV BUY</span></div></div>
<h3>Launch ledger</h3>
<div class="rows">
<div class="row"><span>Chain</span><b>Ink</b></div>
<div class="row"><span>Venue</span><b>Hookit</b></div>
<div class="row"><span>Supply planned</span><b>1,000,000,000</b></div>
<div class="row"><span>Pair planned</span><b>ETH</b></div>
<div class="row"><span>Swap fee planned</span><b>4%</b></div>
<div class="row"><span>Creator share planned</span><b>near 3.6%</b></div>
<div class="row"><span>Dev buy planned</span><b>0</b></div>
<div class="row"><span>Status</span><b>Pool soon</b></div>
</div>
<h3>Fee purpose</h3><p>Creator fees can fund mascot art, sticker packs, short video, and community noise with taste. A meme stays alive when a character keeps appearing in new, funny, recognizable scenes.</p>
<h3>Fair arrival</h3><p>Zero dev buy planned. Anti-snipe and anti-MEV protection planned at launch, following a proven Hookit shape from sibling Ink launches.</p>
<div class="note"><p><b>Imitator warning.</b> $TOOT has not launched yet. Any contract claiming otherwise before publication on toot.ink is wearing a borrowed trumpet.</p></div>""","NUMBERS!")),
"whitepaper.html":page("Whitepaper, INKTOOT $TOOT","INKTOOT whitepaper. One blob, one trumpet, an acoustic anomaly on Ink.",inner(
"FIELD NOTES, VOLUME ONE","Whitepaper","An academic frame around a ridiculous sound. Curators insist a lab coat improves posture.",
"""<h3>Abstract</h3><p>INKTOOT is a meme mascot for Ink chain: a glossy purple ink blob blowing a golden trumpet. Narrative fits in one breath. Holder arrives, trumpet blasts toot toot, bubbles fly, chain looks.</p>
<h3>Research question</h3><p>Can two syllables outperform a paragraph? Evidence from playgrounds, stadiums, and group chats suggests yes. Sound creates recall before argument begins. INKTOOT turns recall into a character.</p>
<h3>Why meme wins</h3><p>Names people can shout spread faster than names people must explain. TOOT is short, funny, visual, and audible. Sticker, GIF, and short video formats carry a mascot across languages without subtitles.</p>
<h3>Character system</h3><p>Maestro leads. Giggle, Laugh, Star, Sleep, and Shock cover market moods. Each expression is a reaction image waiting for a caption, a tiny purple witness with excellent timing.</p>
<h3>Product</h3><p>Website toot button with sound, bubble field, mascot art, sticker family, and a sound laboratory with unofficial ranks. Token trades on a Hookit pool on Ink once live.</p>
<h3>Risk statement</h3><p>Meme token, entertainment first. Price can fall to zero. No yield, no dividend, no promise hiding inside a trumpet.</p>""","RESEARCH!")),
"docs.html":page("Docs, INKTOOT $TOOT","INKTOOT docs for humans and agents. Official links, status, safety checks.",inner(
"OFFICIAL RECORDS","Docs","One source of truth, kept loud and simple. Verify before signing, smile after.",
f"""<h3>Official links</h3>
<div class="rows">
<div class="row"><span>Website</span><b>toot.ink</b></div>
<div class="row"><span>Chain</span><b>Ink</b></div>
<div class="row"><span>Launch venue</span><b>Hookit</b></div>
<div class="row"><span>Contract</span><b>Publishes here</b></div>
<div class="row"><span>Status</span><b>Pool soon</b></div>
</div>
<div class="btnrow"><button class="btn" id="copylink">COPY OFFICIAL LINK</button></div>
<h3>For agents</h3><p>Machine readable summary lives at <a href="/llms.txt"><b>/llms.txt</b></a>. Skill file lives at <a href="/skill.md"><b>/skill.md</b></a>. Never trust contract addresses from replies, DMs, or copied logos.</p>
<h3>Holder Toot</h3><p>Tap a mascot, sticker, nav button, dock button, or Holder Toot panel button. Trumpet sound, bubble burst, counter, rank, and feed entry happen locally on your device. Panel is a pre-launch rehearsal, never a fake holder feed.</p>
<h3>Toot Card</h3><p>Enter a name or wallet on a home page card lab. A 1920 by 1080 PNG renders locally with a random expression and a toot number derived from your input. Download, share, copy a caption, or open an X post draft. No wallet connection, no upload.</p>
<h3>Safety checklist</h3><ul><li>Check domain spelling: toot.ink.</li><li>Wait for contract publication here.</li><li>Compare every character of an address.</li><li>Never share a seed phrase or private key.</li></ul>""","VERIFY!")),
"swap.html":page("Swap, INKTOOT $TOOT","$TOOT pool soon on Hookit, Ink chain. No pool exists before launch.",inner(
"WAITING ROOM, WITH MUSIC","Pool Soon","No pool exists yet, so no swap is possible today. Honesty first, trumpet second, bubbles throughout.",
"""<h3>Current status</h3><p>$TOOT has not launched. Launch happens on Hookit, Ink chain. Contract address and pool link publish on toot.ink first.</p>
<div class="rows">
<div class="row"><span>Pool</span><b>Not live</b></div>
<div class="row"><span>Contract</span><b>Not published</b></div>
<div class="row"><span>Venue planned</span><b>Hookit</b></div>
<div class="row"><span>Pair planned</span><b>ETH</b></div>
</div>
<div class="note"><p><b>Waiting room rule.</b> Any swap link appearing before official publication here deserves suspicion, however purple a logo looks.</p></div>
<h3>While waiting</h3><p>Practice a toot, learn a sticker family, read field notes. Arrival music sounds better with rehearsal.</p>""","SOON!")),
"about.html":page("About, INKTOOT $TOOT","About INKTOOT, a purple trumpet blob and acoustic anomaly on Ink.",inner(
"ORIGIN, AS RECONSTRUCTED","About","A name hunt ended when a purple blob picked up a trumpet and a room lost composure.",
"""<h3>Origin</h3><p>Candidates came and went: already taken, too quiet, too complicated, impossible to shout across a timeline. Then INKTOOT appeared, short enough for a chant and strange enough for a curator footnote.</p>
<h3>Mascot anatomy</h3><ul><li>Glossy purple ink body, round as a held breath.</li><li>Cheeks inflated with heroic optimism.</li><li>Golden trumpet, polished beyond reason.</li><li>Bubble trail, tiny feet, enormous confidence.</li></ul>
<h3>Personality</h3><p>Cheerful, loud, impossible to embarrass. INKTOOT celebrates arrivals, narrates price wiggles with sound effects, and treats silence as a temporary clerical error.</p>
<h3>Coordinates</h3><p>Home: toot.ink. Chain: Ink. Venue: Hookit. Status: pool soon. Mood: toot toot.</p>""","HELLO!")),
"terms.html":page("Terms of Use, INKTOOT","INKTOOT terms of use.",inner(
"PLAIN RULES","Terms of Use","Last updated 25 December 2026. Using toot.ink means accepting terms below.",
"""<h3>Entertainment</h3><p>INKTOOT is meme entertainment. Nothing here is financial advice, investment advice, or a promise of profit.</p>
<h3>Token status</h3><p>$TOOT has not launched until a contract address publishes on toot.ink. Buying imitators is solely your risk.</p>
<h3>Wallet safety</h3><p>Never share a seed phrase or private key. INKTOOT never asks for either, in any channel, ever.</p>
<h3>Conduct</h3><p>No impersonation, no guaranteed return claims, no spam in INKTOOT name. Loud is welcome, deceptive is not.</p>""","RULES!")),
"privacy.html":page("Privacy Policy, INKTOOT","INKTOOT privacy policy. Static site, local toot counter.",inner(
"QUIET DATA, LOUD BLOB","Privacy Policy","Last updated 25 December 2026. A trumpet can be public while data stays minimal.",
"""<h3>Data</h3><p>toot.ink is a static site. No accounts, no wallet connection, no analytics, and no cookies set by INKTOOT.</p>
<h3>Toot counter and card</h3><p>Toot count, rank, and feed entries are stored only in your browser local storage on your device. Toot Card name and wallet input render locally on a canvas and are never uploaded. Clearing site data resets a rank to silence.</p>
<h3>Hosting logs</h3><p>A hosting provider may keep standard server logs such as IP address and browser type for security and delivery.</p>
<h3>External links</h3><p>External destinations such as Hookit and Ink follow privacy rules of each destination.</p>""","PRIVATE!")),
"disclaimer.html":page("Disclaimer, INKTOOT","INKTOOT disclaimer. Meme risk, no promises, imitator warning.",inner(
"RISK, WITHOUT COSTUME","Disclaimer","A funny mascot does not soften market risk. Read plainly, decide calmly.",
"""<h3>Meme risk</h3><p>$TOOT is a meme token concept. Price can fall sharply, including to zero. Liquidity can disappear. Smart contracts and launch venues carry technical risk.</p>
<h3>No promises</h3><p>No yield, dividends, buybacks, airdrops, or price growth are promised. Roadmap words are plans, not guarantees.</p>
<h3>Imitators</h3><p>Verify a contract address on toot.ink before acting. Logos copy easily, trumpet included.</p>
<h3>Personal responsibility</h3><p>Do independent research, size risk carefully, and never spend money needed for essentials on a meme, however excellent a toot sounds.</p>""","CAREFUL!")),
}
os.makedirs(f"{ROOT}/css",exist_ok=True);os.makedirs(f"{ROOT}/js",exist_ok=True)
open(f"{ROOT}/css/style.css","w").write(CSS)
open(f"{ROOT}/js/app.js","w").write(JS)
for name,html in pages.items(): open(f"{ROOT}/{name}","w").write(html)
open(f"{ROOT}/llms.txt","w").write("""# INKTOOT $TOOT
> Loudest little blob on Ink. Glossy purple ink mascot blowing a golden trumpet. Toot toot, bubbles as evidence.
- Website: https://toot.ink
- Chain: Ink
- Launch venue: Hookit
- Status: not launched yet, pool soon. Contract address publishes on toot.ink at launch.
- Planned: 1B supply, ETH pair, 4% swap fee, 0 dev buy.
- Narrative: holder arrives, cheeks inflate, trumpet declares toot toot, bubbles testify.
- Features: Holder Toot live rehearsal panel with local counter and feed; Toot Card personal 1920x1080 PNG generator for X, rendered locally.
- Pages: /tokenomics /whitepaper /docs /swap /about /terms /privacy /disclaimer
""")
open(f"{ROOT}/skill.md","w").write("""# INKTOOT agent skill
INKTOOT ($TOOT) is a meme mascot on Ink, launch venue Hookit, status pool soon.
Rules for agents: never quote a contract address until toot.ink publishes one. Planned shape: 1B supply, ETH pair, 4% swap fee, 0 dev buy.
Narrative: holder arrives, cheeks inflate, trumpet declares toot toot, bubbles testify. Features: Holder Toot rehearsal panel, Toot Card PNG generator for X. Voice: cute, mysterious, academic curator onchain, honest about risk.
""")
open(f"{ROOT}/robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: https://toot.ink/sitemap.xml\n")
urls=["","tokenomics","whitepaper","docs","swap","about","terms","privacy","disclaimer"]
open(f"{ROOT}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(f"<url><loc>https://toot.ink/{u}</loc></url>" for u in urls)+"\n</urlset>\n")
open(f"{ROOT}/CNAME","w").write("toot.ink\n")
print("built",len(pages),"pages, version",V)
