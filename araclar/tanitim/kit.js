const T=+document.body.dataset.t;
const els=[...document.querySelectorAll('.e')];
const ease=x=>x<=0?0:x>=1?1:1-Math.pow(1-x,3);
const cl=x=>Math.max(0,Math.min(1,x));
window.render=function(t){
  for(const e of els){
    const a=+e.dataset.in,b=+(e.dataset.out||99);
    const pi=ease((t-a)/0.55),po=ease((t-b)/0.35);
    e.style.opacity=pi*(1-po);
    let y=(1-pi)*60-po*50,s=1;
    if(e.dataset.zoom){const z=+e.dataset.zoom;s=1+z*cl((t-a)/(b-a));}
    e.style.transform=`translateY(${y}px) scale(${s})`;
    if(e.classList.contains('stg')){[...e.children].forEach((c,i)=>{const p=ease((t-a-0.3-0.18*i)/0.4);c.style.opacity=p;c.style.transform=`translateY(${(1-p)*25}px)`})}
  }
  document.querySelectorAll('[data-pan]').forEach(im=>{const [t0,t1,y0,y1]=im.dataset.pan.split(',').map(Number);const p=ease(cl((t-t0)/(t1-t0)));im.style.transform=`translateY(${-(y0+(y1-y0)*p)}px)`});
  document.querySelectorAll('[data-pop]').forEach(el=>{const k=+el.dataset.pop;const p=ease((t-k)/0.4);el.style.opacity=p;el.style.transform=`translateY(${(1-p)*30}px) scale(${0.96+0.04*p})`});
  document.querySelectorAll('[data-count]').forEach(el=>{const [k,v,d]=el.dataset.count.split(',').map(Number);const p=ease((t-k)/1.4);el.textContent=(v*p).toFixed(d||0).replace('.',',')});
  document.getElementById('tex').style.transform=`translate(${-(t*10)%60}px,${-(t*6)%60}px)`;
  document.getElementById('bar').style.width=(1080*t/T)+'px';
  if(window.extra)window.extra(t);
};
render(0);
