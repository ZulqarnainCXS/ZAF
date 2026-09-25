
const menu=document.querySelector('.menu'), links=document.querySelector('.navlinks');
menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));links.classList.toggle('open',open)});
links.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{menu.setAttribute('aria-expanded','false');links.classList.remove('open')}));
document.querySelectorAll('[data-programme]').forEach(a=>a.addEventListener('click',()=>{document.querySelector('#programme')&&(document.querySelector('#programme').value=a.dataset.programme)}));
document.querySelector('#year').textContent=new Date().getFullYear();
document.querySelector('#enquiry')?.addEventListener('submit',function(e){e.preventDefault();if(!this.reportValidity())return;const data=new FormData(this);const msg=['Hello ZAF Academy, I would like to enquire about tuition.','Name: '+data.get('name').trim(),'Programme: '+data.get('programme'),'Preferred format: '+data.get('format'),'Subjects / exam board: '+(data.get('subjects').trim()||'To discuss'),'Message: '+(data.get('message').trim()||'Please share available classes, timings and fees.')].join('\n');window.location.href='https://wa.me/923339199236?text='+encodeURIComponent(msg)});
