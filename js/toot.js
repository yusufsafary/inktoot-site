const API="https://toot-api.houseartbase.workers.dev";
const FEED="https://agentmarket-api.houseartbase.workers.dev/api/discover";
/* $TOOT launch 26 Dec 2026 12:00 UTC; curation daily 16:00 UTC */
const target=Date.UTC(2026,11,26,12,0,0),fmt=s=>[s/3600,s/60%60,s%60].map(v=>String(Math.floor(v)).padStart(2,"0")).join(":");
function tickCd(){const s=(target-Date.now())/1000;["railCd","stageCd"].forEach(id=>{const e=document.getElementById(id);if(e)e.textContent=s>0?fmt(s):"LIVE"});const l=document.getElementById("stageCdLab");if(l&&s<=0)l.textContent="Launched"}
tickCd();setInterval(tickCd,1000);
/* wallet */
let wallet=localStorage.getItem("toot-wallet")||"";
const wb=document.getElementById("walletBtn");
function paintWallet(){if(wb)wb.textContent=wallet?wallet.slice(0,6)+"…"+wallet.slice(-4):"Connect wallet";
 const f=document.getElementById("walletField");if(f&&wallet&&!f.value)f.value=wallet;const wf=document.getElementById("wlWallet");if(wf&&wallet&&!wf.value)wf.value=wallet}
paintWallet();
async function walletBalance(){if(!wallet)return;try{const r=await fetch("https://rpc-gel.inkonchain.com",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({jsonrpc:"2.0",id:1,method:"eth_getBalance",params:[wallet,"latest"]})});const d=await r.json();const eth=parseInt(d.result,16)/1e18;if(wb)wb.textContent=wallet.slice(0,6)+"…"+wallet.slice(-4)+" · "+eth.toFixed(4)+" ETH";wb.title="Ink balance "+eth.toFixed(6)+" ETH"}catch(e){}}
walletBalance();
if(wb)wb.onclick=async()=>{if(!window.ethereum){alert("No wallet found. Install a wallet with Ink support, or paste an address on Submit.");return}
 try{const a=await ethereum.request({method:"eth_requestAccounts"});wallet=a[0];localStorage.setItem("toot-wallet",wallet);
  try{await ethereum.request({method:"wallet_switchEthereumChain",params:[{chainId:"0xdef1"}]})}catch(e){
   try{await ethereum.request({method:"wallet_addEthereumChain",params:[{chainId:"0xdef1",chainName:"Ink",nativeCurrency:{name:"Ether",symbol:"ETH",decimals:18},rpcUrls:["https://rpc-gel.inkonchain.com"],blockExplorerUrls:["https://explorer.inkonchain.com"]}]})}catch(_){}}
  paintWallet();walletBalance()}catch(e){}};
/* real backend state: count + queue */
const esc0=s=>String(s||"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const ago=t=>{const s=(Date.now()-new Date(t))/1e3;return s<3600?Math.max(1,Math.floor(s/60))+"m ago":s<86400?Math.floor(s/3600)+"h ago":Math.floor(s/86400)+"d ago"};
async function loadState(){try{const r=await fetch(API+"/state");const d=await r.json();if(!d.ok)return;
 ["subCount","fcSubs"].forEach(id=>{const e=document.getElementById(id);if(e)e.textContent=d.inReview});["wlCount","wlCount2"].forEach(id=>{const e=document.getElementById(id);if(e&&d.wlCount!=null)e.textContent=d.wlCount});
 const q=document.getElementById("queueList");if(!q)return;
 const cards=d.queue.slice(0,3).map((p,i)=>`<article class="qcard"><div class="q-top"><div class="tile" style="background:linear-gradient(135deg,#7132f5,#9d6bff)">${esc0(p.name[0]||"?")}</div><div><h3>${esc0(p.name)}${p.ticker?' <span class="qtick">$'+esc0(p.ticker)+'</span>':''}</h3><p>${esc0(p.category)} · Submitted ${ago(p.createdAt)}</p></div><span class="pill">${esc0(p.status.replace("-"," "))}</span></div>
 <div class="q-meta"><div><div class="lab">Submission</div><div class="mono">${esc0(p.id)}</div></div><div class="score"><div class="lab">Launch fee on approval</div><b>0.001 ETH</b></div></div>
 <div class="q-foot"><span>Manual review daily 16:00 UTC</span>${p.website?`<a href="${esc0(p.website)}" target="_blank" rel="noopener">Website →</a>`:'<span>No website yet</span>'}</div></article>`);
 while(cards.length<3){const n=cards.length+1;cards.push(`<article class="qcard live-card"><div class="q-top"><div class="tile" style="background:linear-gradient(135deg,#0da678,#2ee6a8)">0${n}</div><div><h3>Launch slot open</h3><p>Waiting for a real product</p></div><span class="pill live">Open</span></div>
 <div class="q-meta"><div><div class="lab">Curation window</div><div class="mono">Daily 16:00 UTC</div></div><div class="score"><div class="lab">Launch fee</div><b>0.001 ETH</b></div></div>
 <div class="q-foot"><span>${d.count} total submissions so far</span><a href="/submit">Claim slot →</a></div></article>`)}
 q.innerHTML=cards.join("");
 const n=document.getElementById("queueNote");if(n)n.textContent="Queue reads live from TOOT backend · "+d.count+" submissions · "+d.inReview+" in review · Updated "+new Date().toLocaleTimeString();
}catch(e){const q=document.getElementById("queueList");if(q)q.innerHTML='<p class="empty">Queue backend is resting. Submit still works below.</p>'}}
loadState();setInterval(loadState,60000);
/* whitelist: submit wallet, count + status from backend */
async function loadWl(){try{const r=await fetch(API+"/wl/state");const d=await r.json();if(!d.ok)return;
 ["wlCount","wlCount2"].forEach(id=>{const e=document.getElementById(id);if(e)e.textContent=d.wlCount})}catch(e){}}
loadWl();setInterval(loadWl,60000);
fetch(FEED).then(r=>r.json()).then(d=>{const lc=document.getElementById("liveCount");if(lc)lc.textContent=(d.count||(d.pools||[]).length).toLocaleString()}).catch(()=>{});
const wlForm=document.getElementById("wlForm");
if(wlForm){const saved=localStorage.getItem("toot-wl");const msg=document.getElementById("wlMsg"),btn=document.getElementById("wlBtn"),inp=document.getElementById("wlWallet");
 if(saved&&inp&&!inp.value)inp.value=saved;
 async function wlStatus(w){try{const r=await fetch(API+"/wl/status?wallet="+encodeURIComponent(w));const d=await r.json();
  if(d.ok&&d.joined){msg.innerHTML="Spot <b>#"+d.spot+"</b> saved · "+d.wlCount+" WL wallets · Status: joined ✓";btn.textContent="On whitelist ✓"}
  else if(d.ok){msg.textContent=d.wlCount+" WL wallets so far. Join to save a spot."}}catch(e){}}
 if(saved)wlStatus(saved);
 wlForm.onsubmit=async e=>{e.preventDefault();const data=Object.fromEntries(new FormData(wlForm).entries());
  const w=String(data.wallet||"").trim();
  if(!/^0x[0-9a-fA-F]{40}$/.test(w)){msg.textContent="Wallet must be a valid 0x address.";inp.focus();return}
  btn.disabled=true;btn.textContent="Saving spot…";
  try{const r=await fetch(API+"/wl",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({wallet:w,x:data.x||""})});
   const d=await r.json();
   if(d.ok){localStorage.setItem("toot-wl",d.wallet);wallet=d.wallet;localStorage.setItem("toot-wallet",wallet);paintWallet();
    btn.textContent="On whitelist ✓";msg.innerHTML=(d.already?"Already joined. ":"Spot saved. ")+"Spot <b>#"+d.spot+"</b> · "+d.wlCount+" WL wallets · Status: joined ✓";loadWl()}
   else{btn.disabled=false;btn.textContent="Join whitelist →";msg.textContent=d.error||"WL failed. Check wallet and retry."}
  }catch(err){btn.disabled=false;btn.textContent="Join whitelist →";msg.textContent="Network hiccup. Retry in a moment."}}}
/* discover live feed */
const dlist=document.getElementById("dlist");
if(dlist){let pools=[],tab="Trending",q="";
 const tabs=document.getElementById("dtabs");
 ["Trending","New","Gainers","Volume"].forEach((t,i)=>{const b=document.createElement("button");b.className="cat"+(i?"":" on");b.textContent=t;
  b.onclick=()=>{tabs.querySelectorAll(".cat").forEach(x=>x.classList.remove("on"));b.classList.add("on");tab=t;renderD()};tabs.appendChild(b)});
 const dq=document.getElementById("dq");dq.oninput=()=>{q=dq.value.toLowerCase();renderD()};
 const money=v=>v>=1e6?"$"+(v/1e6).toFixed(2)+"M":v>=1e3?"$"+(v/1e3).toFixed(1)+"K":"$"+Math.round(v||0);
 const esc=s=>String(s||"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
 function renderD(){let rows=pools.filter(p=>!q||(p.name+" "+p.ticker+" "+p.contractAddress).toLowerCase().includes(q));
  if(tab==="Trending")rows.sort((a,b)=>(b.volume24h||0)*(1+Math.min(b.trades24h||0,500)/500)-(a.volume24h||0)*(1+Math.min(a.trades24h||0,500)/500));
  if(tab==="New")rows.sort((a,b)=>(b.launchedAt||0)-(a.launchedAt||0));
  if(tab==="Gainers")rows.sort((a,b)=>(b.change24h||0)-(a.change24h||0));
  if(tab==="Volume")rows.sort((a,b)=>(b.volume24h||0)-(a.volume24h||0));
  const full=location.pathname.includes("discover");
  dlist.innerHTML=rows.slice(0,full?40:8).map(p=>{const ch=(p.change24h||0)*100;
   const img=p.image?(p.image.startsWith("ipfs://")?"https://ipfs.io/ipfs/"+p.image.slice(7):p.image):"";
   return `<div class="pick">${img?`<img class="tile tile-img" src="${esc(img)}" alt="" loading="lazy" onerror="this.outerHTML='<div class=tile>${esc((p.ticker||"?")[0])}</div>'">`:`<div class="tile" style="background:linear-gradient(135deg,#7132f5,#9d6bff)">${esc((p.ticker||"?")[0])}</div>`}
   <div><h3>${esc(p.name)} <span style="color:var(--mut);font-size:14px">$${esc(p.ticker)}</span></h3>
   <p>${p.launchedAt?ago(p.launchedAt*1000)+" · ":""}MCap ${money(p.marketCap)} · Vol ${money(p.volume24h)} · ${p.trades24h||0} trades · <span style="color:${ch>=0?"#087a57":"#c0392b"};font-weight:800">${ch>=0?"+":""}${ch.toFixed(1)}%</span></p></div>
   <div class="score"><b>${money(p.liquidity)}</b><span>Liquidity</span></div>
   <button class="copyca" data-ca="${p.contractAddress}" title="Copy contract">CA</button><a class="buy" href="https://www.hookit.fun/token/${p.contractAddress}" target="_blank" rel="noopener">Buy</a><span class="arrow">→</span></div>`}).join("")
   ||'<p class="empty">No launches match. Try another search.</p>'}
 async function loadD(){try{const r=await fetch(FEED);const d=await r.json();pools=d.pools||[];renderD();
   const n=document.getElementById("dnote");if(n)n.textContent=pools.length.toLocaleString()+" live Ink launches · Updated "+new Date().toLocaleTimeString()+" · Raw market data, curated launches carry a TOOT stamp.";
  }catch(e){dlist.innerHTML='<p class="empty">Live feed is resting. Whitelist and queue above still work.</p>'}}
 dlist.addEventListener("click",e=>{const b=e.target.closest(".copyca");if(b){navigator.clipboard.writeText(b.dataset.ca);b.textContent="Copied";setTimeout(()=>b.textContent="CA",1200)}});
 loadD();setInterval(loadD,30000)}
/* submit form */
const form=document.getElementById("submitForm");
if(form)form.onsubmit=async e=>{e.preventDefault();const btn=document.getElementById("submitBtn"),msg=document.getElementById("formMsg");
 btn.disabled=true;btn.textContent="Sending…";
 const data=Object.fromEntries(new FormData(form).entries());
 try{const r=await fetch(API+"/submit",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});
  const d=await r.json();
  if(d.ok){btn.textContent="Submitted · TOOT is reviewing ✓";localStorage.setItem("toot-sub",d.id);msg.innerHTML="Submission <b>"+d.id+"</b> received · "+d.count+" in queue. Manual review daily at 16:00 UTC. <a href=\""+API+"/status?id="+d.id+"\" target=_blank rel=noopener>Check status</a>";form.reset();paintWallet();loadState()}
  else{btn.disabled=false;btn.textContent="Send for curation →";msg.textContent=d.error||"Submission failed. Check fields and retry."}
 }catch(err){btn.disabled=false;btn.textContent="Send for curation →";msg.textContent="Network hiccup. Retry in a moment."}};
/* tap TOOT */
const stage=document.getElementById("stage"),toot=document.getElementById("toot");
if(stage&&toot)toot.addEventListener("click",()=>{
 for(let i=0;i<8;i++){const b=document.createElement("div");b.className="bubble";
  const sz=10+Math.random()*24;b.style.cssText=`width:${sz}px;height:${sz}px;right:${16+Math.random()*18}%;bottom:${30+Math.random()*14}%`;
  stage.appendChild(b);b.animate([{opacity:.95,transform:"translateY(0)"},{opacity:0,transform:`translate(${30+Math.random()*80}px,-${100+Math.random()*100}px)`}],{duration:1150+Math.random()*500,easing:"cubic-bezier(.2,.7,.3,1)"}).onfinish=()=>b.remove()}
 try{const ctx=new (window.AudioContext||window.webkitAudioContext)(),o=ctx.createOscillator(),g=ctx.createGain();
  o.type="triangle";o.frequency.setValueAtTime(620,ctx.currentTime);o.frequency.exponentialRampToValueAtTime(880,ctx.currentTime+.16);
  g.gain.setValueAtTime(.0001,ctx.currentTime);g.gain.exponentialRampToValueAtTime(.12,ctx.currentTime+.04);g.gain.exponentialRampToValueAtTime(.0001,ctx.currentTime+.34);
  o.connect(g).connect(ctx.destination);o.start();o.stop(ctx.currentTime+.36)}catch(e){}});

/* v2 reveal + stage tilt */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}}),{threshold:.12});
const rvEls=[...document.querySelectorAll("section,.steps,.qcard,.doc,.formcard,.submit-side")];
rvEls.forEach((el,i)=>{el.classList.add("rv");el.style.transitionDelay=(i%3)*70+"ms";io.observe(el)});
function rvCheck(){rvEls.forEach(el=>{if(el.getBoundingClientRect().top<innerHeight*.94)el.classList.add("in")})}
addEventListener("scroll",rvCheck,{passive:true});addEventListener("load",rvCheck);setTimeout(rvCheck,350);rvCheck();
if(stage&&matchMedia("(pointer:fine)").matches){stage.addEventListener("pointermove",e=>{const r=stage.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;stage.style.transform=`perspective(1100px) rotateY(${x*5}deg) rotateX(${-y*5}deg)`});stage.addEventListener("pointerleave",()=>stage.style.transform="")}

/* ===== v7 interactive ===== */
(function(){
 const pad=n=>String(n).padStart(2,"0");
 function nextUtc(h){const n=new Date(),t=Date.UTC(n.getUTCFullYear(),n.getUTCMonth(),n.getUTCDate(),h,0,0);return t>n.getTime()?t:t+864e5}
 function cd(ms){const s=Math.max(0,Math.floor(ms/1e3));return pad(Math.floor(s/3600))+":"+pad(Math.floor(s/60)%60)+":"+pad(s%60)}
 function sched(){const cur=document.getElementById("schedCur"),lau=document.getElementById("schedLaunch"),prog=document.getElementById("launchProg");
  if(cur)cur.textContent="Next window in "+cd(nextUtc(16)-Date.now());
  const left=target-Date.now();
  if(lau)lau.textContent=left>0?"Tonight · in "+cd(left):"Live now";
  if(prog)prog.style.width=(left>0?Math.min(100,Math.max(2,100-left/864e5*100)):100)+"%"}
 sched();setInterval(sched,1000);
 /* dock active */
 const path=location.pathname;
 document.querySelectorAll(".bottomnav a").forEach(a=>{const h=a.getAttribute("href");
  if((path==="/"&&h==="/")||(path.includes("submit")&&h==="/submit")||(path.includes("discover")&&h==="/discover")||(location.hash==="#wl"&&h==="/#wl"))a.classList.add("active")});
 /* queue category filter */
 const qc=document.getElementById("qcats");
 if(qc){["All","AI Agent","Privacy","DeFi","NFT","Game","Meme"].forEach((c,i)=>{const b=document.createElement("button");b.className="cat"+(i?"":" on");b.textContent=c;
  b.onclick=()=>{qc.querySelectorAll(".cat").forEach(x=>x.classList.remove("on"));b.classList.add("on");
   document.querySelectorAll("#queueList .qcard").forEach(card=>{card.style.display=(c==="All"||card.textContent.includes(c))?"":"none"})};qc.appendChild(b)})}
 /* WL spot card + copy */
 const msg=document.getElementById("wlMsg"),card=document.getElementById("spotCard");
 function paintSpot(){if(!msg||!card)return;const m=msg.textContent.match(/#(\d+)/);
  if(m){card.hidden=false;document.getElementById("spotNo").textContent="Spot #"+m[1]+" saved";
   const w=(document.getElementById("wlWallet")||{}).value||localStorage.getItem("toot-wl")||"";
   document.getElementById("spotWallet").textContent=w?w.slice(0,6)+"…"+w.slice(-4):""}}
 if(msg)new MutationObserver(paintSpot).observe(msg,{childList:true,subtree:true,characterData:true});paintSpot();
 const cp=document.getElementById("wlCopy");
 if(cp)cp.onclick=()=>{navigator.clipboard.writeText("https://toot.ink/#wl");cp.textContent="Link copied ✓";setTimeout(()=>cp.textContent="Copy WL link",1400)};
 /* submit checklist + counter */
 const form2=document.getElementById("submitForm");
 if(form2){const desc=form2.querySelector("[name=description]"),cnt=document.getElementById("descCount");
  function check(){const d=Object.fromEntries(new FormData(form2).entries());
   document.querySelectorAll("#checklist span").forEach(s=>{const k=s.dataset.k;
    const ok=k==="description"?(d.description||"").trim().length>=20:k==="wallet"?/^0x[0-9a-fA-F]{40}$/.test((d.wallet||"").trim()):k==="website"?/^https?:\/\/.+/.test((d.website||"").trim()):!!(d[k]||"").trim();
    s.classList.toggle("done",ok);s.textContent=(ok?"✓ ":"")+s.textContent.replace(/^✓ /,"")});
   if(cnt&&desc)cnt.textContent=desc.value.length+" / 600"}
  form2.addEventListener("input",check);check()}
 /* discover watchlist stars + rank */
 const dl=document.getElementById("dlist");
 if(dl){let watch=[];try{watch=JSON.parse(localStorage.getItem("toot-watch")||"[]")}catch(e){}
  function stars(){dl.querySelectorAll(".pick").forEach((row,i)=>{if(row.querySelector(".star"))return;
   const ca=(row.querySelector(".copyca")||{}).dataset?.ca;if(!ca)return;
   const rank=document.createElement("span");rank.className="rankno";rank.textContent="#"+(i+1);
   const tile=row.querySelector(".tile");if(tile)tile.before(rank);
   const st=document.createElement("button");st.className="star"+(watch.includes(ca)?" on":"");st.textContent="★";st.title="Watchlist";
   st.onclick=e=>{e.stopPropagation();watch=watch.includes(ca)?watch.filter(x=>x!==ca):[...watch,ca];
    localStorage.setItem("toot-watch",JSON.stringify(watch));st.classList.toggle("on")};
   const buy=row.querySelector(".buy");if(buy)buy.before(st)})}
  new MutationObserver(()=>setTimeout(stars,30)).observe(dl,{childList:true});setTimeout(stars,600)}
})();
