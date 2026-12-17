(()=>{const K='usth.air.v2.skill';let s={};try{s=JSON.parse(localStorage.getItem(K))||{}}catch{}
document.querySelectorAll('input[data-k]').forEach(c=>{c.checked=!!s[c.dataset.k];c.onchange=()=>{s[c.dataset.k]=c.checked;try{localStorage.setItem(K,JSON.stringify(s))}catch{}}})})()
