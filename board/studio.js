"use strict";
const $=id=>document.getElementById(id), v=$('player'), shots=film.rows;
const pad=(n,k=2)=>String(n).padStart(k,'0');
const tc=f=>pad(Math.floor(f/3600))+':'+pad(Math.floor(f/60)%60)+':'+pad(f%60);
const make=(tag,txt,cls='')=>{let n=document.createElement(tag);n.textContent=txt;n.className=cls;return n};
const clamp=f=>Math.max(0,Math.min(6598,Math.floor(f)));
let row,frame=58,layerMode=false,plate=null,timer,project=structuredClone(film.project),dirty=false;
let cells=[],actButtons=[],codeText='';
function toast(text){$('toast').textContent=text;$('toast').hidden=false;clearTimeout(timer);timer=setTimeout(()=>$('toast').hidden=true,4500)}
function list(){
 $('shots').replaceChildren();cells=[];
 let q=$('search').value.trim().toLowerCase(),act=0,n=0;
 for(let r of shots){
  if(![pad(r.id,3),r.key,r.module,r.fn,project.shots[r.key].title,film.acts[r.act-1]].join(' ').toLowerCase().includes(q))continue;
  if(r.act!==act){act=r.act;$('shots').append(make('h4',pad(act)+'　'+film.acts[act-1]))}
  let button=make('button',''),pic=make('span','','thumb'),info=make('div','','item'),i=r.id-1;
  pic.style.backgroundPosition=(i%8)*100/7+'% '+Math.floor(i/8)*100/20+'%';
  info.append(make('b',project.shots[r.key].title),make('small',pad(r.id,3)+'  ·  '+((r.end-r.start)/60).toFixed(2)+'s'+(r.hits.length?'  ◆':'')));
  button.append(pic,info);button.onclick=()=>jump(r.mid);button.title=r.key+'  '+tc(r.start);
  button.classList.toggle('active',row===r);$('shots').append(button);cells[i]=button;n++
 }
 $('count').textContent=n+' 镜';
 if(!n)$('shots').append(make('p','　没有匹配的镜头'));
}
function update(f,force=false){
 frame=clamp(f);const item=shots.find(r=>frame<r.end)||shots.at(-1);
 $('clock').textContent=tc(frame);$('time').textContent='F '+pad(frame,4)+' / 6598';
 $('seek').value=frame;$('needle').style.left=100*frame/6599+'%';
 if(item===row&&!force)return;
 if(row)cells[row.id-1]?.classList.remove('active');
 row=item;const b=cells[row.id-1];if(b){b.classList.add('active');let box=$('shots').getBoundingClientRect(),loc=b.getBoundingClientRect();if(loc.y<box.y||loc.bottom>box.bottom)$('shots').scrollTop+=loc.y-box.y-box.height*.38}
 $('title').textContent=project.shots[row.key].title;$('number').textContent='S '+pad(row.id,3);
 actButtons.forEach((t,i)=>t.classList.toggle('active',i+1===row.act));controls();codeNav();
}
function jump(f){v.pause();f=clamp(f);showLayers(false);v.currentTime=(f+.2)/60;update(f)}
function move(n){jump(shots[Math.max(0,Math.min(165,row.id-1+n))].mid)}
function toggle(){if(v.paused){showLayers(false);if(frame>=6598)jump(0);v.play().catch(()=>toast('请在浏览器中打开完整解压后的工程。'))}else v.pause()}
function playback(){if(v.paused)return;update(v.currentTime*60);requestAnimationFrame(playback)}
v.onplay=()=>{$('play').textContent='Ⅱ';playback()};v.onpause=()=>{$('play').textContent='▶'};v.onended=()=>update(6598);
v.onclick=$('play').onclick=toggle;$('prev').onclick=()=>move(-1);$('next').onclick=()=>move(1);
$('back').onclick=()=>jump(frame-1);$('forward').onclick=()=>jump(frame+1);
$('speed').onchange=()=>v.playbackRate=Number($('speed').value);
$('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():$('stage').requestFullscreen();
$('search').oninput=list;$('seek').oninput=e=>jump(+e.target.value);
document.addEventListener('keydown',e=>{
 if($('reader').open||['INPUT','SELECT','TEXTAREA'].includes(e.target.tagName))return;
 const commands={Space:toggle,ArrowLeft:()=>jump(frame-1),ArrowRight:()=>jump(frame+1),BracketLeft:()=>move(-1),BracketRight:()=>move(1),Home:()=>jump(0),End:()=>jump(6598)};
 if(commands[e.code]){e.preventDefault();commands[e.code]()}
});
function timeline(){
 film.acts.forEach((name,i)=>{
  let a=shots.filter(s=>s.act===i+1),btn=make('button',pad(i+1)+'　'+name);btn.style.flex=(a.at(-1).end-a[0].start)+' 1 0';btn.onclick=()=>jump(a[0].start);$('acts').append(btn);actButtons.push(btn)
 });
 let c=$('wave'),track=e=>jump((e.clientX-c.getBoundingClientRect().x)/c.clientWidth*6599);
 c.onpointerdown=e=>{c.setPointerCapture(e.pointerId);track(e)};c.onpointermove=e=>{if(e.buttons===1)track(e)};
 function redraw(){let w=c.width=Math.round(c.clientWidth*2),h=c.height=Math.round(c.clientHeight*2),ctx=c.getContext('2d');
 ctx.fillStyle='#557d8c';film.wave.forEach((n,i)=>{let height=h*Math.min(.86,n*.8);ctx.fillRect(i*w/film.wave.length,(h-height)/2,Math.max(1,w/film.wave.length-.25),height)});
 for(let r of shots){ctx.fillStyle='#20242b';ctx.fillRect(r.start*w/6599,0,2,h);for(let hit of r.hits){ctx.fillStyle='#ff7565';ctx.fillRect(hit[0]*w/6599,0,3,h*.6)}}
 }new ResizeObserver(redraw).observe(c);redraw()
}
function showLayers(on){
 layerMode=on;$('cel').hidden=$('layerBadge').hidden=!on;v.hidden=on;$('compare').textContent=on?'返回成片':'查看分层';
 if(!on)return;v.pause();const id=row.id;plate=new Image();plate.onload=()=>{if(id===row.id)drawLayers()};plate.src='board/cels/'+pad(id,3)+'.webp'
}
function drawLayers(){
 if(!plate?.naturalWidth)return;
 let c=$('cel'),ctx=c.getContext('2d'),params=project.shots[row.key].values;
 ctx.fillStyle='#07080a';ctx.fillRect(0,0,640,360);
 for(let i=0;i<4;i++){ctx.globalAlpha=params['L'+i]??1;ctx.drawImage(plate,(i%2)*640,Math.floor(i/2)*360,640,360,0,0,640,360)}ctx.globalAlpha=1
}
$('compare').onclick=()=>showLayers(!layerMode);$('cel').onclick=()=>showLayers(false);
function controls(){
 $('planes').replaceChildren();$('props').replaceChildren();
 const params=project.shots[row.key].values;
 for(let [key,[def,min,max,step,title]] of Object.entries(film.params)){
 let level=key.startsWith('L'),line=make('label','','row'),slider=make('input',''),value=make('span','','val');
 slider.type='range';slider.min=min;slider.max=max;slider.step=step;slider.value=params[key]??def;
 let read=()=>value.textContent=level?Math.round(slider.value*100)+'%':Number(slider.value).toFixed(step===1?0:2);read();
 slider.oninput=()=>{dirty=true;params[key]=+slider.value;if(params[key]===def)delete params[key];read();if(level)layerMode?drawLayers():showLayers(true)};
 line.append(make('span',(level?key+'  ':'')+title),slider,value);$(level?'planes':'props').append(line)
 }
}
$('reset').onclick=()=>{project.shots[row.key].values={};dirty=true;controls();if(layerMode)drawLayers();toast('已重置本镜的基础参数，关键帧保留。')};
$('save').onclick=()=>{let a=make('a','');a.href=URL.createObjectURL(new Blob([JSON.stringify(project,null,2)],{type:'application/json'}));a.download='my_edit.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),10000);dirty=false;toast('把 my_edit.json 放入工程根目录，用 --project my_edit.json 渲染。')};
$('load').onclick=()=>$('file').click();
$('file').onchange=async e=>{
 try{let d=JSON.parse(await e.target.files[0].text());if(d.schema!==film.project.schema||!shots.every(s=>typeof d.shots[s.key].title==='string'&&typeof d.shots[s.key].values==='object'&&d.shots[s.key].values))throw Error();
 project=d;dirty=false;list();jump(frame);update(frame,true);toast('已载入参数。')}
 catch{toast('无法读取，请选择本工程导出的 JSON 文件。')}e.target.value=''
};
window.onbeforeunload=e=>{if(dirty){e.preventDefault();e.returnValue=''}};
function switchTab(code){$('editor').hidden=code;$('codeNav').hidden=!code;$('codeTab').classList.toggle('active',code);$('editTab').classList.toggle('active',!code)}
$('codeTab').onclick=()=>switchTab(true);$('editTab').onclick=()=>switchTab(false);
function codeNav(){
 let nav=$('codeNav');nav.replaceChildren();nav.append(make('p','第 '+row.start+'–'+(row.end-1)+' 帧 · '+row.key));
 let add=(m,label,fn)=>{let s=film.source[m],b=make('button','');b.append(make('b',label),make('span',s.path+(fn?' · '+fn+'()  L'+s.defs[fn][0]:'') ));b.onclick=()=>read(m,fn);nav.append(b)};
 add(row.module,'本镜绘图',row.fn);if(row.extra)add(row.extra,'专用原画');add('act'+row.act,'本幕分镜');add('edl','切点和冲击帧');add('lens','光学合成');add('figure','人物姿势');add('render','渲染入口');
 nav.append(make('p','在工程根目录执行'),make('code','python -X utf8 render.py --shot '+row.key));
}
function read(m,fn){
 v.pause();let s=film.source[m],focus=fn?s.defs[fn]:[0,0];$('files').value=m;$('def').textContent=s.desc;
 const pre=$('source');pre.replaceChildren();let lines=s.code.split('\n'),fragment=document.createDocumentFragment();
 codeText=fn?lines.slice(focus[0]-1,focus[1]).join('\n'):s.code;
 lines.forEach((line,i)=>{let t=make('span','');if(i+1>=focus[0]&&i+1<=focus[1])t.classList.add('focus');
 if(line.trim().startsWith('#'))t.classList.add('comment');if(/^\s*(def|class|import|from) /.test(line))t.classList.add('function');
 t.append(make('i',String(i+1)),document.createTextNode(line));fragment.append(t)});
 pre.append(fragment);if(!$('reader').open)$('reader').showModal();
 pre.scrollLeft=0;pre.scrollTop=Math.max(0,(focus[0]-4)*parseFloat(getComputedStyle(pre).lineHeight));$('copy').textContent=fn?'复制函数':'复制文件'
}
Object.keys(film.source).sort().forEach(m=>$('files').add(new Option(film.source[m].path,m)));
$('files').onchange=e=>read(e.target.value);$('close').onclick=()=>$('reader').close();
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText(codeText);$('copy').textContent='已复制'}catch{$('copy').textContent='请选中文本复制'}};
list();timeline();update(58,true);if(v.readyState>=1)jump(58);else v.addEventListener('loadedmetadata',()=>jump(frame),{once:true});
