// The links and materials remain accessible without JavaScript.
const menu = document.querySelector('#nav');
const toggle = document.querySelector('#toggle');
const menuLabels = {en:["Menu ☰","Close ×"], de:["Menü ☰","Schließen ×"], "pt-BR":["Menu ☰","Fechar ×"]};
const narrow = matchMedia('(max-width:1280px)');
function setMenu(open = false) {
  toggle.hidden = !narrow.matches;
  menu.hidden = narrow.matches && !open;
  toggle.setAttribute('aria-expanded', String(open));
  toggle.textContent = menuLabels[document.documentElement.lang][Number(open)];
}
setMenu();
narrow.addEventListener('change', () => setMenu());
toggle.onclick = () => setMenu(menu.hidden);
menu.onclick = () => setMenu();
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && document.querySelector('#languages').hidden && narrow.matches && !menu.hidden) {
    setMenu();
    toggle.focus();
  }
});
const filters = document.querySelector('.filters');
filters.hidden = false;
for (const button of filters.children) {
  button.onclick = () => {
    for (const other of filters.children) other.setAttribute('aria-pressed', String(other === button));
    for (const item of document.querySelectorAll('.lecture')) {
      item.hidden = button.dataset.filter !== 'all' && item.dataset.country !== button.dataset.filter;
    }
  };
}
const links = [...menu.querySelectorAll('a[href^="#"]')];
function highlight() {
  const active = links.filter(a => document.querySelector(a.hash).getBoundingClientRect().top <= 130).pop();
  links.forEach(a => a.classList.toggle('active', a === active));
}
addEventListener('scroll', highlight, {passive:true});
highlight();

// An isometric street grid with animated vehicle-to-infrastructure links.
const canvas = document.querySelector('canvas');
const ctx = canvas.getContext('2d');
const project = (x,y,z=0) => [335+(x-y)*35,310+(x+y)*17-z];
function path(points, stroke, width=1, fill=null) {
  ctx.beginPath();
  points.forEach(([x,y],i) => i ? ctx.lineTo(x,y) : ctx.moveTo(x,y));
  if (fill) {ctx.closePath();ctx.fillStyle=fill;ctx.fill();}
  ctx.strokeStyle=stroke;ctx.lineWidth=width;ctx.stroke();
}
function block(x,y,w,d,h,car=false) {
  const face=(z)=>[[x,y],[x+w,y],[x+w,y+d],[x,y+d]].map(([u,v])=>project(u,v,z));
  const top=face(h),base=face(0);
  const edge=car?'#aafdf9':'#3685ad';
  for(const i of [1,2]) path([base[i],base[i+1],top[i+1],top[i]],edge,.75,car?'#258fac':i===1?'#123960':'#0a284a');
  path(top,edge,.85,car?'#93ffef':'#184b73');
  if(!car) for(let j=6;j<h-3;j+=6) {
    const row=face(j);
    path(row.slice(1,4),'#2b7299',.6);
    if(j%30===0) path(row.slice(1,3),'#48bacb',.85);
  }
}
function dot(x,y,r,color) {
  ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fillStyle=color;ctx.fill();
}
function city(){
  ctx.setTransform(2,0,0,2,0,0);
  ctx.clearRect(0,0,650,530);
  for(let i=-12;i<=12;i++){
    path([project(-12,i),project(12,i)],'#53bcec36',.65);
    path([project(i,-12),project(i,12)],'#53bcec36',.65);
  }
  for(const swap of [true,false]){
    const p=(x,y)=>swap?project(x,y):project(y,x);
    for(const lane of [-1,1]) {
      path([p(-10,lane),p(10,lane)],'#4fc6ee',1.2);
      path([p(-10,lane*.87),p(10,lane*.87)],'#277ea4',1);
    }
    ctx.setLineDash([9,7]);path([p(-10,0),p(10,0)],'#95dce3',1);ctx.setLineDash([]);
  }
  const towers=[[-6,-4,1.3,1.6,58],[-4,-6,1.5,1.5,83],[-3.4,-3.6,1.6,1.6,126],[-5.5,-2.5,1,1,43],[-2.2,-5.7,.9,1.2,38],[-6,1.6,1.6,1.6,74],[-3.7,1.5,1.4,1.4,37],[1.6,-5.6,1.4,1.8,96],[1.7,-3.4,1.7,1.6,46],[4,-3.9,1.2,1.7,78],[-3.5,3.4,1.3,1.4,26],[1.8,2,1.4,1.6,24],[4,1.7,1.4,1.2,43]];
  towers.forEach(t=>block(...t));
  const cars=[[-4,.42],[.44,-3.5],[3.5,-.4],[-.42,3.6]];
  const nodes=cars.map(([x,y],i)=>{
    const w=i%2?.42:.94,d=i%2?.94:.42;
    block(x-w/2,y-d/2,w,d,9,true);
    block(x-w*.27,y-d*.27,w*.54,d*.54,15,true);
    return project(x,y,16);
  });
  const hub=project(-1.3,-1.3,132);
  for(let k=-1;k<=1;k++)path([project(-1.3+k*.18,-1.3),hub],'#81f1ff',1.5);
  for(let i=1;i<=3;i++)for(const a of [0,Math.PI]){
    ctx.beginPath();ctx.arc(...hub,i*12,a-.75,a+.75);ctx.strokeStyle='#6de7e8';ctx.lineWidth=2;ctx.stroke();
  }
  ctx.shadowColor='#36fff2';ctx.shadowBlur=15;
  dot(...hub,5,'#bcfffa');
  for(const [x,y] of nodes){
    ctx.beginPath();ctx.moveTo(...hub);ctx.quadraticCurveTo(x,hub[1]-62,x,y);
    ctx.strokeStyle='#65efd9';ctx.lineWidth=1.5;ctx.stroke();
    dot(x,y,4,'#fff');
  }
  ctx.shadowBlur=0;
  return {hub,nodes};
}
const {hub,nodes}=city();
const scene=document.createElement('canvas');
scene.width=canvas.width;scene.height=canvas.height;
scene.getContext('2d').drawImage(canvas,0,0);
const motion=matchMedia('(prefers-reduced-motion: reduce)');
let frame;
function render(time){
  ctx.clearRect(0,0,650,530);ctx.drawImage(scene,0,0,650,530);
  nodes.forEach(([x,y],i)=>{
    const t=(time/3300+i*.26)%1,u=1-t;
    const px=u*u*hub[0]+(1-u*u)*x,py=u*u*hub[1]+2*u*t*(hub[1]-62)+t*t*y;
    dot(px,py,6,'#ffb35a45');dot(px,py,3,'#ffcc7c');
  });
  if(!motion.matches && visible)frame=requestAnimationFrame(render);
}
let visible=true;
function restart(){cancelAnimationFrame(frame);render(0);}
motion.addEventListener('change',restart);
new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;restart()}).observe(canvas);
restart();

// Keep English available even when scripts or browser storage are disabled.
if (typeof titanTranslations !== 'undefined') {
  const language = document.querySelector('#language');
  const current = document.querySelector('#current-language');
  const choices = document.querySelector('#languages');
  const options = [...choices.children];
  function expandLanguages(open) {
    choices.hidden = !open;
    language.setAttribute('aria-expanded', String(open));
  }
  const storageKey = 'titan26.language';
  const fields = [];
  for (const attr of ['', 'aria-label', 'alt', 'content']) {
    const marker = attr ? 'data-i18n-' + attr : 'data-i18n';
    for (const node of document.querySelectorAll('[' + marker + ']')) {
      const key = node.getAttribute(marker);
      const english = attr ? node.getAttribute(attr) : node.textContent;
      fields.push({node, attr, key, english});
    }
  }
  function showLanguage(code) {
    if (!['en','de','pt-BR'].includes(code)) code = 'en';
    const section = [...document.querySelectorAll('main section')].find(
      el => el.getBoundingClientRect().bottom > 85 && el.getBoundingClientRect().top <= 85
    );
    const before = section?.getBoundingClientRect().top;
    document.documentElement.lang = code;
    for (const option of options) {
      const active = option.lang === code;
      option.setAttribute('aria-current', String(active));
      if (active) {
        current.lang = code;
        current.className = option.className;
        current.textContent = option.textContent;
      }
    }
    for (const {node, attr, key, english} of fields) {
      const value = titanTranslations[key]?.[code] ?? english;
      if (attr) node.setAttribute(attr, value);
      else node.textContent = value;
    }
    setMenu(narrow.matches && !menu.hidden);
    if (section) window.scrollBy({top:section.getBoundingClientRect().top - before, behavior:'instant'});
  }
  language.parentElement.hidden = false;
  let saved;
  try { saved = localStorage.getItem(storageKey); } catch {}
  showLanguage(saved);
  language.onclick = () => expandLanguages(choices.hidden);
  for (const option of options) {
    option.onclick = () => {
      expandLanguages(false);
      showLanguage(option.lang);
      language.focus({preventScroll:true});
      try { localStorage.setItem(storageKey, option.lang); } catch {}
    };
  }
  function closeOutside(event) {
    if (!language.parentElement.contains(event.target)) expandLanguages(false);
  }
  document.addEventListener('click', closeOutside);
  document.addEventListener('focusin', closeOutside);
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && !choices.hidden) {
      expandLanguages(false);
      language.focus({preventScroll:true});
    }
  });
}
