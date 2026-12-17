'use strict'
/* Dựng lộ trình phát triển ý tưởng theo 3–5 tuyến trên một trục năm (mẫu: Slide_bao_ve trang 6/54).
   Mỗi dòng: tuyến | năm | nhãn | tác giả · nơi | ✓ (hoặc trống) | kế thừa từ (số dòng, cách nhau dấu phẩy) */
const $=id=>document.getElementById(id)
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))
const SKIP=new Set(['of','and','the','in','&','for','on'])
const abbr=j=>j.length<=18?j:j.split(/\s+/).filter(w=>!SKIP.has(w.toLowerCase())).map(w=>w[0].toUpperCase()).join('')
const COL=['#b7791f','#6b46c1','#0f766e','#1d4ed8','#b91c1c']
function example(){
  const {papers,edges,lanes}=sourceData
  const rows=papers.map(p=>{
    const from=edges.filter(e=>e.source===p.id).map(e=>e.target).join(',')
    return [p.lane,p.year,p.surname,(p.authors.split(' · ').length>1?p.surname+' et al.':p.surname)+' · '+abbr(p.journal),'',from].join(' | ')
  })
  $('lanes').value=lanes.join('\n');$('rows').value=rows.join('\n');$('legend').value='✓ = mốc bạn đã tự mở và đối chiếu toàn văn'
  // đánh dấu ✓ cho bài đã dùng ở bài tập: Andrade, Yan, Nicol
  $('rows').value=$('rows').value.split('\n').map(l=>/\| (Andrade|Yan|Nicol) \|/.test(l)?l.replace(/ \|  \|/,' | ✓ |'):l).join('\n')
  draw()
}
function blank(){
  $('lanes').value='Tuyến 1\nTuyến 2\nTuyến 3';$('rows').value='1 | 2010 | Mốc đầu | Tác giả · Nơi công bố | | \n2 | 2015 | Mốc hai | Tác giả · Nơi công bố | ✓ | 1\n3 | 2020 | Mốc ba | Tác giả · Nơi công bố | | 2';$('legend').value='✓ = việc nhóm đã làm';draw()
}
function parse(){
  const lanes=$('lanes').value.split('\n').map(s=>s.trim()).filter(Boolean),warn=[]
  if(lanes.length<3||lanes.length>5)warn.push('Cần 3 đến 5 tuyến (đang có '+lanes.length+').')
  const items=[]
  $('rows').value.split('\n').forEach((line,i)=>{
    if(!line.trim())return
    const c=line.split('|').map(s=>s.trim())
    const lane=Number(c[0]),year=Number(c[1])
    if(!(lane>=1&&lane<=lanes.length)){warn.push('Dòng '+(i+1)+': tuyến phải từ 1 đến '+lanes.length+'.');return}
    if(!Number.isFinite(year)){warn.push('Dòng '+(i+1)+': năm không hợp lệ.');return}
    items.push({n:i+1,lane:lane-1,year,label:c[2]||'',sub:c[3]||'',done:/✓|x|v/i.test(c[4]||''),from:(c[5]||'').split(',').map(s=>Number(s.trim())).filter(Boolean)})
  })
  items.forEach(it=>it.from.forEach(f=>{const s=items.find(x=>x.n===f);if(!s)warn.push('Dòng '+it.n+': kế thừa từ dòng '+f+' không tồn tại.');else if(s.year>it.year)warn.push('Dòng '+it.n+' (năm '+it.year+') kế thừa từ dòng '+f+' (năm '+s.year+', muộn hơn).')}))
  return {lanes,items,warn}
}
function draw(){
  const {lanes,items,warn}=parse(),W=1100,L=210,R=60,top=30,rowH=112,H=top+lanes.length*rowH+60
  const years=[...new Set(items.map(i=>i.year))].sort((a,b)=>a-b),U=Math.max(years.length-1,1)
  const X=y=>L+(years.indexOf(y))*(W-L-R)/U,Y=l=>top+l*rowH+rowH/2
  const pos={};const slot={}
  items.forEach(it=>{const k=it.lane+'-'+it.year;slot[k]=(slot[k]||0)+1;it.dx=(slot[k]-1)*30;pos[it.n]={x:X(it.year)+it.dx,y:Y(it.lane)}})
  let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" font-family="-apple-system,Segoe UI,Arial,sans-serif"><rect width="'+W+'" height="'+H+'" fill="#fff"/>'
  s+='<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#667"/></marker></defs>'
  lanes.forEach((name,l)=>{const c=COL[l%5],y=Y(l)
    s+='<text x="12" y="'+(y+5)+'" font-size="17" font-weight="700" fill="'+c+'">'+esc(name)+'</text><line x1="'+(L-10)+'" x2="'+(W-R+10)+'" y1="'+y+'" y2="'+y+'" stroke="'+c+'" stroke-opacity=".45" stroke-width="3"/>'})
  const byLane={};items.forEach(it=>(byLane[it.lane]=byLane[it.lane]||[]).push(it))
  Object.values(byLane).forEach(arr=>arr.sort((a,b)=>pos[a.n].x-pos[b.n].x).forEach((it,i)=>{it.up=i%2===0}))
  items.forEach(it=>it.from.forEach(f=>{const a=pos[f],b=pos[it.n];if(!a||!b)return
    const mx=(a.x+b.x)/2,my=Math.min(a.y,b.y)-(a.y===b.y?0:0)+ (a.y===b.y?-34:0)
    s+='<path d="M'+a.x+' '+a.y+' C'+(a.x+(b.x-a.x)*.35)+' '+(a.y+(b.y-a.y)*.1+(a.y===b.y?-40:0))+' '+(b.x-(b.x-a.x)*.35)+' '+(b.y-(b.y-a.y)*.1+(a.y===b.y?-40:0))+' '+(b.x-9)+' '+b.y+'" fill="none" stroke="#667" stroke-width="1.6" stroke-dasharray="6 5" marker-end="url(#ah)" opacity=".8"/>'}))
  items.forEach(it=>{const p=pos[it.n],c=it.done?'#d3212c':COL[it.lane%5]
    s+='<circle cx="'+p.x+'" cy="'+p.y+'" r="'+(it.done?8:6)+'" fill="'+c+'"/>'
    const ty=it.up?p.y-34:p.y+22,anchor=p.x<L+40?'start':p.x>W-R-40?'end':'middle'
    s+='<text x="'+p.x+'" y="'+ty+'" text-anchor="'+anchor+'" font-size="15" font-weight="700" fill="'+c+'">'+(it.done?'✓ ':'')+esc(it.label)+'</text>'
    s+='<text x="'+p.x+'" y="'+(ty+16)+'" text-anchor="'+anchor+'" font-size="12" fill="#445">'+esc(it.sub.length>26?it.sub.slice(0,25)+'…':it.sub)+' · '+it.year+'</text>'})
  years.forEach(y=>{s+='<text x="'+X(y)+'" y="'+(H-34)+'" text-anchor="middle" font-size="12" fill="#556">'+y+'</text>'})
  s+='<text x="12" y="'+(H-10)+'" font-size="12" fill="#556">'+esc($('legend').value)+' · Nét đứt: ý tưởng kế thừa · Trục năm giãn đều theo thứ tự các mốc, không theo tỉ lệ thời gian.</text></svg>'
  $('out').innerHTML=s
  $('warn').innerHTML=warn.length?'<ul>'+warn.map(w=>'<li>'+esc(w)+'</li>').join('')+'</ul>':'<span class="ok">Không có cảnh báo.</span>'
}
function dl(name,type,text){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;a.click()}
$('ex').onclick=example;$('bl').onclick=blank
$('svg').onclick=()=>dl('lo-trinh.svg','image/svg+xml',$('out').innerHTML)
$('csv').onclick=()=>dl('lo-trinh.txt','text/plain','Tuyến:\n'+$('lanes').value+'\n\nMốc:\n'+$('rows').value)
;['lanes','rows','legend'].forEach(i=>$(i).addEventListener('input',draw))
example()
