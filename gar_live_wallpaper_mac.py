import os, sys, json, html, time, threading
from pathlib import Path
import pystray
from PIL import Image, ImageDraw
import webview

try:
    from AppKit import NSApp, NSWindowCollectionBehaviorCanJoinAllSpaces, NSWindowCollectionBehaviorStationary
    from Quartz import kCGDesktopWindowLevel
except ImportError:
    sys.exit(1)

DATA = Path.home() / ".hinhnen"
DATA.mkdir(exist_ok=True)
CFG = DATA / "config.json"

LIB_JS = r"""
const R=(a=1)=>Math.random()*a, TAU=Math.PI*2;
const pts=(s,n,f)=>s.p||(s.p=Array.from({length:n},f));
const bg=(c,w,h,col,x=0,y=0)=>{c.fillStyle=col;c.fillRect(x,y,w,h)};
const dot=(c,x,y,r,col)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill()};
const LIB={
space:['Bay trong vũ trụ',(c,w,h,t,d,s)=>{bg(c,w,h,'#02030a');
 for(const p of pts(s,500,()=>({x:R(2)-1,y:R(2)-1,z:R(1)+.02}))){p.z-=d*.15;if(p.z<.02)p.z=1;
 dot(c,w/2+p.x/p.z*w/2,h/2+p.y/p.z*h/2,(1-p.z)*h/400+.3,'#fff')}}],
matrix:['Mưa Matrix',(c,w,h,t,d,s)=>{const f=Math.max(8,h/60);bg(c,w,h,'rgba(0,0,0,.09)');
 c.font=f+'px monospace';c.fillStyle='#3f6';
 pts(s,Math.ceil(w/f),()=>({y:R(60)})).forEach((p,i)=>{p.y+=d*18;
 c.fillText(String.fromCharCode(0x30A0+R(96)|0),i*f,p.y*f);if(p.y*f>h&&R()<.05)p.y=0})}],
waves:['Sóng biển',(c,w,h,t)=>{bg(c,w,h,'#06182f');
 for(let i=0;i<5;i++){c.fillStyle=`hsla(${190+i*8},80%,${25+i*8}%,.6)`;c.beginPath();c.moveTo(0,h);
 for(let x=0;x<=w+20;x+=20)c.lineTo(x,h*(.5+i*.09)+Math.sin(x/w*8+t*(1+i*.3)+i)*h*.04);
 c.lineTo(w,h);c.fill()}}],
aurora:['Cực quang',(c,w,h,t)=>{bg(c,w,h,'#030b14');c.globalCompositeOperation='lighter';
 for(let i=0;i<6;i++){const x=w*(.5+.45*Math.sin(t*.2+i*1.7)),y=h*(.4+.2*Math.cos(t*.3+i)),
 g=c.createRadialGradient(x,y,0,x,y,h*.6);g.addColorStop(0,`hsla(${120+i*35},90%,55%,.25)`);g.addColorStop(1,'transparent');bg(c,w,h,g)}
 c.globalCompositeOperation='source-over'}],
snow:['Tuyết rơi',(c,w,h,t,d,s)=>{bg(c,w,h,'#14233d');
 for(const p of pts(s,250,()=>({x:R(),y:R(),r:R(3)+1}))){p.y=(p.y+d*p.r*.03)%1;
 dot(c,p.x*w+Math.sin(t+p.r*9)*10,p.y*h,p.r*h/900,'#fff')}}],
rain:['Mưa đêm',(c,w,h,t,d,s)=>{bg(c,w,h,'#0b1018');c.strokeStyle='rgba(150,190,255,.5)';c.beginPath();
 for(const p of pts(s,300,()=>({x:R(),y:R(),v:R(.5)+.8}))){p.y=(p.y+d*p.v)%1;
 c.moveTo(p.x*w,p.y*h);c.lineTo(p.x*w-h*.008,p.y*h+h*.04*p.v)}c.stroke()}],
firefly:['Đom đóm',(c,w,h,t,d,s)=>{bg(c,w,h,'#07130c');
 for(const p of pts(s,60,()=>({x:R(),y:R(),a:R(TAU)}))){
 const x=(p.x+Math.sin(t*.2+p.a)*.05)*w,y=(p.y+Math.cos(t*.3+p.a*2)*.05)*h,o=.5+.5*Math.sin(t*2+p.a*5);
 dot(c,x,y,h/90,`rgba(220,255,80,${o*.15})`);dot(c,x,y,h/350,`rgba(240,255,150,${o})`)}}],
synth:['Synthwave',(c,w,h,t)=>{bg(c,w,h,'#140326');const m=h*.6;
 dot(c,w/2,m,h*.25,'#ff4fa0');bg(c,w,h-m,'#0a0118',0,m);c.strokeStyle='#0ff';c.beginPath();
 for(let i=0;i<14;i++){const k=((i+t)%14)/14,y=m+k*k*(h-m);c.moveTo(0,y);c.lineTo(w,y)}
 for(let i=-12;i<=12;i++){c.moveTo(w/2+i*w/60,m);c.lineTo(w/2+i*w/6,h)}c.stroke()}],
net:['Mạng lưới hạt',(c,w,h,t,d,s)=>{bg(c,w,h,'#0d1117');
 const a=pts(s,80,()=>({x:R(),y:R(),u:R(.04)-.02,v:R(.04)-.02}));
 a.forEach((p,i)=>{p.x=(p.x+p.u*d+1)%1;p.y=(p.y+p.v*d+1)%1;dot(c,p.x*w,p.y*h,h/400,'#7cf');
 for(let j=i+1;j<a.length;j++){const q=a[j],l=Math.hypot((p.x-q.x)*w,(p.y-q.y)*h)/(h*.18);
 if(l<1){c.strokeStyle=`rgba(120,200,255,${1-l})`;c.beginPath();c.moveTo(p.x*w,p.y*h);c.lineTo(q.x*w,q.y*h);c.stroke()}}})}],
clock:['Đồng hồ',(c,w,h,t)=>{bg(c,w,h,`hsl(${t*4%360},35%,12%)`);const n=new Date();
 c.fillStyle='#fff';c.textAlign='center';c.font=`200 ${h/5}px -apple-system, Helvetica Neue`;
 c.fillText(n.toLocaleTimeString('vi-VN'),w/2,h/2);c.font=`${h/28}px -apple-system`;
 c.fillText(n.toLocaleDateString('vi-VN',{weekday:'long',day:'numeric',month:'long'}),w/2,h*.62);c.textAlign='left'}]
};
function player(cv){const c=cv.getContext('2d');let id,s={},t=0;return{
 set(i){id=i;s={};t=0},
 frame(d){t+=d;LIB[id][1](c,cv.width,cv.height,t,d,s)}}}
"""

CANVAS = """<meta charset=utf-8><body style="margin:0;overflow:hidden;background:#000"><canvas id=cv></canvas><script>
__LIB__
const p=player(cv);p.set(__ID__);let last=0;
const fit=()=>{cv.width=innerWidth;cv.height=innerHeight};onresize=fit;fit();
(function loop(now=0){requestAnimationFrame(loop);const el=now-last;
 if(window.paused||el<1000/__FPS__-2)return;last=now;p.frame(Math.min(el/1000,.1)*__SPEED__)})();
</script>"""

MEDIA = """<meta charset=utf-8><style>html,body{margin:0;height:100%;overflow:hidden;background:#000}
video,img{width:100%;height:100%;object-fit:cover}</style>"""
BLACK = '<body style="background:#000">'

UI = """<meta charset=utf-8><style>
*{box-sizing:border-box}body{margin:0;display:flex;height:100vh;background:#202020;color:#eee;font:14px -apple-system,BlinkMacSystemFont,sans-serif}
nav{width:200px;padding:16px;background:#181818;display:flex;flex-direction:column;gap:10px}
main{flex:1;padding:16px;overflow:auto}
header{display:flex;justify-content:space-between;align-items:center}
#grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;margin-top:14px}
.card{position:relative;background:#2b2b2b;border:2px solid transparent;border-radius:10px;overflow:hidden;cursor:pointer;transition:.15s}
.card:hover{border-color:#555}.card.on{border-color:#4cc2ff}
canvas,.icon{width:100%;aspect-ratio:16/9;display:flex;align-items:center;justify-content:center;font-size:48px}
.name{padding:8px 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.del{position:absolute;top:6px;right:6px;width:28px;padding:3px;background:#000a}
input,select,button{width:100%;padding:8px;background:#333;color:#eee;border:0;border-radius:6px;cursor:pointer}
#plus{width:44px;height:44px;font-size:26px;padding:0;background:#4cc2ff;color:#000;border-radius:50%}
dialog{width:380px;background:#2b2b2b;color:#eee;border:1px solid #555;border-radius:12px}
dialog>*{margin:6px 0}dialog::backdrop{background:#0009}
</style>
<nav><h3>🖼️ Kho hình nền</h3><input id=q placeholder="Tìm kiếm...">
<label>Tốc độ: <b id=spv>1.0x</b><input type=range id=sp min=.2 max=3 step=.1 value=1></label>
<label>FPS<select id=fps><option>15<option selected>30<option>60</select></label>
<button id=off>Tắt hình nền</button></nav>
<main><header><b>Thư viện (macOS)</b><button id=plus title="Thêm hình nền">+</button></header><div id=grid></div></main>
<dialog id=dlg><h3>Thêm hình nền</h3>
<button id=pick>📁 Chọn file (video, GIF, ảnh, HTML)</button>
<input id=url placeholder="Hoặc dán link trang web...">
<button id=addurl>🌐 Thêm link</button><button id=cancel>Đóng</button></dialog>
<script>
__LIB__
let cur=null,items=[];
const api=()=>pywebview.api;
async function send(){if(!cur)return;const err=await api().apply(cur,+sp.value,+fps.value);if(err)alert(err)}
function mark(id){cur=id;document.querySelectorAll('.card').forEach(e=>e.classList.toggle('on',e.dataset.id==id))}
function card(id,name,top){
 const el=document.createElement('div');el.className='card';el.dataset.id=id;
 const n=document.createElement('div');n.className='name';n.textContent=name;
 el.append(top,n);el.onclick=()=>{mark(id);send()};grid.append(el);return el}
function render(){
 grid.innerHTML='';
 for(const it of items){
  const i=document.createElement('div');i.className='icon';
  i.textContent={video:'🎬',image:'🖼️',html:'📄',url:'🌐'}[it.type];
  const el=card(it.id,it.name,i),x=document.createElement('button');
  x.className='del';x.textContent='✕';el.append(x);
  x.onclick=async e=>{e.stopPropagation();items=await api().remove(it.id);if(cur==it.id)cur=null;render()}}
 for(const [id,[name]] of Object.entries(LIB)){
  const cv=document.createElement('canvas');cv.width=320;cv.height=180;
  const el=card(id,name,cv),p=player(cv);p.set(id);for(let i=0;i<60;i++)p.frame(1/30);
  let timer;el.onmouseenter=()=>timer=setInterval(()=>p.frame(1/24),42);
  el.onmouseleave=()=>clearInterval(timer)}
 mark(cur);filter()}
function filter(){document.querySelectorAll('.card').forEach(e=>e.hidden=!e.innerText.toLowerCase().includes(q.value.toLowerCase()))}
async function added(list){if(!list)return;items=list;dlg.close();url.value='';q.value='';cur=items[0].id;render();send()}
plus.onclick=()=>dlg.showModal();cancel.onclick=()=>dlg.close();
pick.onclick=async()=>added(await api().add_file());
addurl.onclick=async()=>{if(url.value.trim())added(await api().add_url(url.value.trim()))};
q.oninput=filter;
sp.oninput=()=>{spv.textContent=(+sp.value).toFixed(1)+'x'};
sp.onchange=fps.onchange=send;
off.onclick=()=>{mark(null);api().stop()};
addEventListener('pywebviewready',async()=>{const k=await api().load();items=k.items;
 const l=k.last;if(l){sp.value=l.speed;spv.textContent=(+l.speed).toFixed(1)+'x';fps.value=l.fps;cur=l.id}render();send()});
</script>"""
