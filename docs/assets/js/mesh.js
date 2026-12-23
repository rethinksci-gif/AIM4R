// Orthographic projection of a sampled surface. The same geometry serves both languages.
(() => {
  const ns = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(ns,'svg');
  svg.setAttribute('viewBox','0 0 510 206');
  function shape(tag,attributes) {
    const node=document.createElementNS(ns,tag);
    for(const [key,value] of Object.entries(attributes)) node.setAttribute(key,value);
    svg.append(node);
  }
  function project(u,v) {
    const wave=Math.cos(7*u+2.6*v)*Math.sin(3*v+u);
    return [12+356*u+128*v, 118+68*v-65*u-66*wave].map(n=>n.toFixed(2));
  }
  const sample=(n,fn)=>Array.from({length:n+1},(_,i)=>fn(i/n));
  const line=(points,color,width,opacity)=>shape('polyline',{points:points.join(' '),fill:'none',stroke:color,'stroke-width':width,opacity});
  const ink='currentColor',accent='var(--hot)';
  sample(40,v=>line(sample(56,u=>project(u,v)),ink,.85,.82));
  sample(56,u=>line(sample(40,v=>project(u,v)),ink,.7,.54));
  line(sample(56,u=>project(u,.65)),accent,2,1);
  for(const [u,v] of [[.125,.65],[.5,.65],[.875,.65]]){
    const [cx,cy]=project(u,v);
    line([[cx,cy],[cx,196]],accent,.85,.7);
    shape('circle',{cx,cy,r:4.7,fill:accent,stroke:'var(--paper)','stroke-width':1.4});
  }
  document.querySelectorAll('.mesh').forEach(el=>el.append(svg.cloneNode(true)));
})();
