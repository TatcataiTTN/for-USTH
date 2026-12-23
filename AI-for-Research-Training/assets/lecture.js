'use strict'
/* Co giãn slide 1280×720 theo bề rộng khung; chế độ chiếu toàn màn hình (F, ←, →, Esc). */
const W=1280,H=720
function fit(wrap){const s=wrap.clientWidth/W,sl=wrap.querySelector('.sld');if(sl)sl.style.transform='scale('+s+')'}
const wraps=[...document.querySelectorAll('.sldwrap')]
const fitAll=()=>wraps.forEach(fit)
fitAll();addEventListener('resize',fitAll);addEventListener('load',fitAll)
if(window.ResizeObserver)wraps.forEach(w=>new ResizeObserver(()=>fit(w)).observe(w))
const pres=document.getElementById('pres'),stage=document.getElementById('pstage'),count=document.getElementById('pcount')
let cur=0
function show(i){
  cur=Math.max(0,Math.min(wraps.length-1,i))
  stage.innerHTML='';const c=wraps[cur].querySelector('.sld').cloneNode(true)
  const s=Math.min(stage.clientWidth/W,stage.clientHeight/H)
  c.style.transform='scale('+s+')';c.style.left=((stage.clientWidth-W*s)/2)+'px';c.style.top=((stage.clientHeight-H*s)/2)+'px'
  stage.appendChild(c);count.textContent=(cur+1)+' / '+wraps.length
}
function open(i){pres.hidden=false;show(i);const e=pres;if(e.requestFullscreen)e.requestFullscreen().catch(()=>{})}
function close(){pres.hidden=true;if(document.fullscreenElement)document.exitFullscreen().catch(()=>{});wraps[cur].scrollIntoView({block:'center'})}
document.getElementById('present').onclick=()=>open(0)
wraps.forEach((w,i)=>w.addEventListener('dblclick',()=>open(i)))
document.getElementById('pprev').onclick=()=>show(cur-1)
document.getElementById('pnext').onclick=()=>show(cur+1)
document.getElementById('pclose').onclick=close
addEventListener('resize',()=>{if(!pres.hidden)show(cur)})
addEventListener('keydown',e=>{
  if(e.target.matches('input,textarea'))return
  if(pres.hidden){if(e.key==='f'||e.key==='F'){e.preventDefault();open(0)}return}
  if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){e.preventDefault();show(cur+1)}
  else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();show(cur-1)}
  else if(e.key==='Escape'){close()}
  else if(e.key==='Home')show(0);else if(e.key==='End')show(wraps.length-1)
})
document.addEventListener('fullscreenchange',()=>{if(!document.fullscreenElement&&!pres.hidden)pres.hidden=true})
