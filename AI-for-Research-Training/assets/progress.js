(()=>{let s={};try{s=JSON.parse(localStorage.getItem('usth.air.v2'))||{}}catch{}
const a=s.ans||{};
document.querySelectorAll('[data-prog]').forEach(e=>{const m=e.dataset.prog,qs=QUESTIONS.filter(q=>q.m===m);
const ok=qs.filter(q=>a[q.id]!==undefined&&grade(q,a[q.id])===true).length,done=qs.filter(q=>a[q.id]!==undefined).length;
e.textContent=done?ok+'/'+qs.length+' đúng':'Chưa làm'})})()
