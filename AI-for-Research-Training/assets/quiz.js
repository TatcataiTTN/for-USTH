'use strict'
const $=id=>document.getElementById(id),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))
const KEY='usth.air.v2',P=new URLSearchParams(location.search),app=$('app'),mode=app.dataset.mode
let S={ans:{},exam:{}};try{const x=JSON.parse(localStorage.getItem(KEY));if(x)S={ans:x.ans||{},exam:x.exam||{}}}catch{}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}}
const num=q=>q.kind==='number'?q.expected.replace('.',',').replace('-','−'):q.expected
const lesson=q=>'bai/'+q.m+'.html#'+q.anchor
function field(q,val,dis){
  if(q.kind==='choice')return q.options.map((o,n)=>'<label class="choice"><input type="radio" name="e" value="'+n+'"'+(o===val?' checked':'')+(dis?' disabled':'')+'>'+esc(o)+'</label>').join('')
  return '<label class="answer"><input name="e" autocomplete="off" placeholder="'+(q.kind==='doi'?'Nhập DOI hoặc liên kết DOI':'Nhập số, gồm cả dấu nếu âm')+'" value="'+esc(val||'')+'"'+(dis?' disabled':'')+'><span>'+esc(q.unit||'')+'</span></label>'
}
function table(q){return q.exhibit?'<table><thead><tr>'+q.exhibit[0].map(c=>'<th>'+esc(c)+'</th>').join('')+'</tr></thead><tbody>'+q.exhibit.slice(1).map(r=>'<tr>'+r.map(c=>'<td>'+esc(c)+'</td>').join('')+'</tr>').join('')+'</tbody></table>':''}
function read(q,form){const v=new FormData(form).get('e');if(v===null)return '';return q.kind==='choice'?q.options[Number(v)]:String(v).trim()}
function head(q,i,n){return '<div class="eyebrow">CÂU '+(i+1)+' / '+n+'</div><h2>'+esc(q.title)+'</h2><p class="ask">'+esc(q.ask)+'</p>'+table(q)}
function srcLine(q){return '<div class="source"><a target="_blank" rel="noopener" href="'+esc(q.url)+'">'+esc(q.source)+' ↗</a></div>'}

/* ---------- luyện tập ---------- */
function practice(){
  const m=P.get('m');if(!MODULES[m]){app.innerHTML='<p>Chọn bài ở <a href="index.html">trang chủ</a>.</p>';return}
  const qs=QUESTIONS.filter(q=>q.m===m);let i=Math.min(Math.max(Number(P.get('q')||1)-1,0),qs.length-1)
  $('qtitle').textContent='Bài '+MODULES[m].n+' · '+MODULES[m].title;$('crumb').innerHTML='<a href="bai/'+m+'.html">Bài '+MODULES[m].n+'</a> › Câu hỏi'
  function draw(){
    const q=qs[i],val=S.ans[q.id],done=val!==undefined,ok=done&&grade(q,val)===true
    const dots=qs.map((x,k)=>{const v=S.ans[x.id],c=v===undefined?'':grade(x,v)?'ok':'bad';return '<a class="dot '+c+'" '+(k===i?'aria-current="step"':'')+' href="?m='+m+'&q='+(k+1)+'">'+(k+1)+'</a>'}).join('')
    const score=qs.filter(x=>S.ans[x.id]!==undefined&&grade(x,S.ans[x.id])===true).length
    app.innerHTML='<div class="dots">'+dots+'<span class="muted">'+score+'/'+qs.length+' đúng</span></div>'+head(q,i,qs.length)+srcLine(q)+
    '<form id="f">'+field(q,val,false)+'<details><summary>Gợi ý</summary><p>'+esc(q.hint)+'</p></details><div class="actions"><button type="submit">'+(done?'Chấm lại':'Chấm bài')+'</button>'+(done?'<button type="button" class="outline" id="rt">Làm lại câu này</button>':'')+'</div></form>'+
    (done?'<div id="res" class="'+(ok?'ok':'bad')+'"><strong>'+(ok?'Chính xác. ':'Chưa đúng. ')+'Đáp án: '+esc(num(q))+(q.unit?' '+esc(q.unit):'')+'.</strong><p>'+esc(q.explain)+'</p><a href="'+lesson(q)+'">Xem lại đúng phần này trong bài giảng →</a></div>':'')+
    '<div class="move">'+(i>0?'<a href="?m='+m+'&q='+i+'">← Câu trước</a>':'<a href="bai/'+m+'.html">← Về bài giảng</a>')+(i<qs.length-1?'<a class="cta" href="?m='+m+'&q='+(i+2)+'">Câu tiếp →</a>':'<a class="cta" href="index.html">Về trang chủ →</a>')+'</div>'
    $('f').onsubmit=e=>{e.preventDefault();const v=read(q,e.target);if(!v)return;S.ans[q.id]=v;save();draw()}
    if(done)$('rt').onclick=()=>{delete S.ans[q.id];save();draw()}
  }
  draw()
}

/* ---------- thi thử ---------- */
const DE={research:{t:'Đề 1 · AI trong nghiên cứu',mods:['m1','m2','m3','m4','m5'],min:30},cloud:{t:'Đề 2 · Cloud và nền tảng',mods:['m6','m7','m8'],min:15}}
function exam(){
  const de=DE[P.get('de')]
  if(!de){app.innerHTML='<p>Chọn đề ở <a href="index.html">trang chủ</a>.</p>';return}
  $('qtitle').textContent=de.t
  const qs=QUESTIONS.filter(q=>de.mods.includes(q.m)),last=S.exam[P.get('de')]
  let i=0,ans={},end=0,tick
  function upd(){const r=end-Date.now(),t=$('tm');if(t)t.textContent=Math.max(0,Math.floor(r/60000))+':'+String(Math.max(0,Math.floor(r/1000)%60)).padStart(2,'0');if(r<=0)finish()}
  function start(){end=Date.now()+de.min*60000;i=0;ans={};tick=setInterval(upd,500);draw()}
  function intro(){app.innerHTML='<p>'+qs.length+' câu · '+de.min+' phút · chỉ đi tiến, không quay lại câu trước · đáp án hiện khi nộp bài.</p>'+(last?'<p class="muted">Lần gần nhất: '+last.ok+'/'+last.n+' câu đúng.</p>':'')+'<button id="go">Bắt đầu</button>';$('go').onclick=start}
  function draw(){
    const q=qs[i]
    app.innerHTML='<div class="dots"><span><b id="tm"></b></span><span class="muted">Câu '+(i+1)+'/'+qs.length+'</span></div>'+head(q,i,qs.length)+'<form id="f">'+field(q,'',false)+'<div class="actions"><button type="submit">'+(i<qs.length-1?'Câu tiếp →':'Nộp bài')+'</button></div></form>'
    upd()
    $('f').onsubmit=e=>{e.preventDefault();ans[q.id]=read(q,e.target);if(i<qs.length-1){i++;draw()}else finish()}
  }
  function finish(){
    clearInterval(tick);let ok=0
    const rows=qs.map((q,k)=>{const v=ans[q.id],g=v?grade(q,v):null;if(g)ok++
      return '<li class="'+(g?'ok':'bad')+'"><b>'+(k+1)+'. '+esc(q.title)+'</b> '+(g?'✓':'✗')+(g?'':'<br>Bạn trả lời: '+esc(v||'(trống)')+' · Đáp án: '+esc(num(q))+'<br><a href="'+lesson(q)+'">Ôn đúng phần này →</a>')+'</li>'}).join('')
    S.exam[P.get('de')]={ok,n:qs.length};save()
    app.innerHTML='<div class="bigscore">'+ok+'/'+qs.length+'</div><ol class="review">'+rows+'</ol><div class="actions"><button onclick="location.reload()">Làm lại</button></div>'
  }
  intro()
}
mode==='exam'?exam():practice()
