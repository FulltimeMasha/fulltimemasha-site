/* fulltimemasha.com — new style helpers for inner pages: golden glitter cursor + smooth scroll */
(function(){
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!document.getElementById('fx')){const c=document.createElement('canvas');c.id='fx';c.setAttribute('aria-hidden','true');document.body.appendChild(c)}
if(!reduce&&window.Lenis){try{const lenis=new Lenis({lerp:.09});const raf=t=>{lenis.raf(t);requestAnimationFrame(raf)};requestAnimationFrame(raf)}catch(e){}}
/* golden glitter cursor */
const cv=document.getElementById('fx'),ctx=cv.getContext('2d');
if(!reduce&&matchMedia('(pointer: fine)').matches){
 const COL=['#f2b632','#ffd76a','#fff3b8','#ffffff','#f6a8bc','#e9a23b'];
 let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
 const parts=[],N=18,ptr={x:-99,y:-99},last={x:null,y:null};let moved=false;
 const tr=Array.from({length:N},()=>({x:0,y:0,dx:0,dy:0}));
 const size=()=>{const d=Math.min(devicePixelRatio||1,2);cv.width=innerWidth*d;cv.height=innerHeight*d;ctx.setTransform(d,0,0,d,0,0)};
 size();addEventListener('resize',size);
 addEventListener('mousemove',e=>{
  if(!moved){tr.forEach(p=>{p.x=e.clientX;p.y=e.clientY});moved=true}
  ptr.x=e.clientX;ptr.y=e.clientY;
  if(last.x===null){last.x=ptr.x;last.y=ptr.y}
  const dist=Math.hypot(ptr.x-last.x,ptr.y-last.y),n=Math.min(6,Math.floor(dist/7));
  for(let i=0;i<n;i++){const t=i/n;parts.push({x:last.x+(ptr.x-last.x)*t+(rnd()-.5)*10,y:last.y+(ptr.y-last.y)*t+(rnd()-.5)*10,vx:(rnd()-.5)*.9,vy:rnd()*.6+.2,r:rnd()*5+2.2,life:0,max:50+rnd()*50,c:COL[Math.floor(rnd()*COL.length)],a:rnd()*6.28,ph:rnd()*6.28,star:rnd()<.55})}
  if(n){last.x=ptr.x;last.y=ptr.y}
  if(parts.length>260)parts.splice(0,parts.length-260);
 });
 const star=(x,y,r,a)=>{ctx.save();ctx.translate(x,y);ctx.rotate(a);ctx.beginPath();for(let k=0;k<4;k++){ctx.rotate(Math.PI/2);ctx.moveTo(0,0);ctx.quadraticCurveTo(r*.18,-r*.18,0,-r);ctx.quadraticCurveTo(-r*.18,-r*.18,0,0)}ctx.fill();ctx.restore()};
 const tick=()=>{
  ctx.clearRect(0,0,innerWidth,innerHeight);
  if(moved){
   tr.forEach((p,i)=>{const pr=i?tr[i-1]:ptr,sp=i?.45:.3;p.dx+=(pr.x-p.x)*sp;p.dy+=(pr.y-p.y)*sp;p.dx*=.5;p.dy*=.5;p.x+=p.dx;p.y+=p.dy});
   ctx.lineCap='round';ctx.shadowColor='rgba(242,182,50,.9)';ctx.shadowBlur=10;
   for(let i=1;i<N-1;i++){const a=tr[i-1],b=tr[i],c=tr[i+1];ctx.beginPath();ctx.moveTo((a.x+b.x)/2,(a.y+b.y)/2);ctx.quadraticCurveTo(b.x,b.y,(b.x+c.x)/2,(b.y+c.y)/2);ctx.strokeStyle=`rgba(255,${Math.round(215+30*i/N)},${Math.round(120+100*i/N)},${.85-i/N*.8})`;ctx.lineWidth=.32*(N-i);ctx.stroke()}
  }
  for(let i=parts.length-1;i>=0;i--){
   const p=parts[i];p.life++;if(p.life>p.max){parts.splice(i,1);continue}
   p.x+=p.vx;p.y+=p.vy;p.vy+=.025;p.a+=.04;
   const k=1-p.life/p.max,tw=.55+.45*Math.sin(p.life*.35+p.ph);
   ctx.globalAlpha=Math.max(0,k*tw);ctx.fillStyle=p.c;ctx.shadowColor=p.c==='#ffffff'||p.c==='#fff3b8'?'#f2b632':p.c;ctx.shadowBlur=8;
   if(p.star)star(p.x,p.y,p.r*1.7*(.6+.4*k),p.a);else{ctx.beginPath();ctx.arc(p.x,p.y,p.r*.45*k+.6,0,6.28);ctx.fill()}
  }
  ctx.globalAlpha=1;ctx.shadowBlur=0;
  requestAnimationFrame(tick)};
 tick();
}
})();
