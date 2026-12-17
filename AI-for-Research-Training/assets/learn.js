(()=>{let el=document.documentElement;const set=t=>{el.dataset.theme=t;try{localStorage.setItem('air-theme',t)}catch{}};try{set(localStorage.getItem('air-theme')||'light')}catch{}document.getElementById('mode').onclick=()=>set(el.dataset.theme==='light'?'dark':'light')
function openStep(){let s=document.getElementById(location.hash.slice(1));if(s?.matches('details.step')){s.open=true;s.scrollIntoView()}}
window.addEventListener('hashchange',openStep);openStep()
})()
