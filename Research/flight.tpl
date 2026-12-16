<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1"><title>Waldorf • Ridge flight</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#11242a;color:#faf7ef;font:15px system-ui,sans-serif}canvas{position:fixed;width:100%;height:100%;inset:0;touch-action:none}#hud{pointer-events:none}#controls{position:fixed;bottom:14px;left:50%;transform:translateX(-50%);width:max-content;max-width:96%;display:flex;justify-content:center;gap:6px;flex-wrap:wrap;padding:7px;border-radius:14px;background:#0b2129ed}button,select{font:600 14px system-ui;color:white;background:#28434c;border:1px solid #769198;border-radius:9px;padding:10px;cursor:pointer}button:hover,select:hover{background:#40656a}#play{background:#ebc374;color:#10262a}#error{position:fixed;left:5%;top:40%} @media(max-width:620px){button,select{padding:8px;font-size:12px}#controls{bottom:5px}}
</style><canvas id="globe"></canvas><canvas id="hud"></canvas><div id="controls"><button id="play">Pause</button><select id="view" aria-label="Surface"><option>1928 · Estimated</option><option>Modern · 3DEP</option><option>Street map · 3DEP</option></select><button id="north">Face north</button><button id="south">Face south</button><button id="closer" aria-label="Zoom in">＋</button><button id="away" aria-label="Zoom out">−</button></div><div id="error"></div>
<script>
const texs=TEXTURES,heights=HEIGHTS.map(x=>new Int16Array(Uint8Array.from(atob(x),c=>c.charCodeAt(0)).buffer)),W=300,H=200;
const el=s=>document.getElementById(s),canvas=el('globe'),overlay=el('hud'),g=canvas.getContext('webgl',{antialias:true,preserveDrawingBuffer:true}),ctx=overlay.getContext('2d');
if(!g){el('error').textContent='Please enable WebGL or open the MP4 flyaround.';throw Error('WebGL unavailable')}
const program=g.createProgram();function compile(kind,str){let s=g.createShader(kind);g.shaderSource(s,str);g.compileShader(s);if(!g.getShaderParameter(s,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(s));g.attachShader(program,s)}
compile(g.VERTEX_SHADER,`attribute vec4 point;uniform vec4 camera;uniform vec3 lens;varying vec2 uv;
void main(){float sx=point.x*camera.x+point.y*camera.y;float f=point.x*camera.y-point.y*camera.x;float z=mix(point.z,point.w,lens.z);float d=lens.y+f*camera.z-z*camera.w;gl_Position=vec4(sx*1.9/lens.x,(f*camera.w+z*camera.z)*1.9,1.001*d-4.002,d);uv=vec2(.5+point.x/1200.,.5+point.y/800.);}`);
compile(g.FRAGMENT_SHADER,'precision mediump float;varying vec2 uv;uniform sampler2D photo;void main(){gl_FragColor=texture2D(photo,uv);}');g.linkProgram(program);g.useProgram(program);
const points=[],indices=[];for(let j=0;j<H;j++)for(let i=0;i<W;i++){let k=j*W+i;points.push(i*4-600,j*4-400,heights[0][k]/10,heights[1][k]/10);if(i<W-1&&j<H-1)indices.push(k,k+1,k+W,k+W,k+1,k+W+1)}
function buf(target,data){g.bindBuffer(target,g.createBuffer());g.bufferData(target,data,g.STATIC_DRAW)}buf(g.ARRAY_BUFFER,new Float32Array(points));buf(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(indices));let loc=g.getAttribLocation(program,'point');g.enableVertexAttribArray(loc);g.vertexAttribPointer(loc,4,g.FLOAT,false,0,0);
const cam=g.getUniformLocation(program,'camera'),lens=g.getUniformLocation(program,'lens');g.enable(g.DEPTH_TEST);g.clearColor(.065,.14,.17,1);
let ready=false,angle=2.8,tilt=.61,dist=510,mode=0,playing=true,last=0,w,h,dpr;
let textures=[];Promise.all(texs.map(async(src,i)=>{let img=new Image;img.src=src;await img.decode();let t=g.createTexture();textures[i]=t;g.bindTexture(g.TEXTURE_2D,t);for(let c of [g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(g.TEXTURE_2D,c,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,img)})).then(()=>{ready=true;resize();requestAnimationFrame(tick)})
function resize(){w=innerWidth;h=innerHeight;dpr=Math.min(2,devicePixelRatio);for(let c of [canvas,overlay]){c.width=w*dpr;c.height=h*dpr}ctx.setTransform(dpr,0,0,dpr,0,0);g.viewport(0,0,canvas.width,canvas.height);draw()}
function draw(){if(!ready)return;let c=Math.cos(angle),s=Math.sin(angle),u=Math.cos(tilt),v=Math.sin(tilt),r=dist*Math.max(1,.74*h/w);
g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);g.bindTexture(g.TEXTURE_2D,textures[mode]);g.uniform4f(cam,c,s,u,v);g.uniform3f(lens,w/h,r,mode?1:0);g.drawElements(g.TRIANGLES,indices.length,g.UNSIGNED_SHORT,0);
let C=ctx;C.clearRect(0,0,w,h);const small=w<650;let gold='#ffcb66',ink='#0c252c',white='#fffdf4';
function panel(x,y,b,l,col){C.fillStyle=col;C.beginPath();C.roundRect(x,y,b,l,9);C.fill()}
function label(t,x,y,size,color=white,align='left'){C.fillStyle=color;C.textAlign=align;C.font='600 '+size+'px system-ui';C.fillText(t,x,y)}
function line(x,y,X,Y,color,b){C.beginPath();C.moveTo(x,y);C.lineTo(X,Y);C.strokeStyle=color;C.lineWidth=b;C.stroke()}
function dot(x,y,r,col){C.fillStyle=col;C.beginPath();C.arc(x,y,r,0,7);C.fill()}
let z=heights[mode?1:0][30150]/10;let x=w/2,y=h/2-z*u*.95*h/(r-z*v);
line(x,y,x,y-53,ink,6);line(x,y,x,y-53,gold,3);dot(x,y,10,ink);dot(x,y,7,gold);dot(x,y,3,ink);
panel(x-71,y-84,142,35,ink);label('807 WALDORF',x,y-60,17,gold,'center');
let X=w-(small?48:76),Y=small?54:80,R=small?39:59;dot(X,Y,R,ink);C.save();C.translate(X,Y);C.rotate(-angle);C.beginPath();C.moveTo(0,-R*.55);C.lineTo(9,R*.32);C.lineTo(0,R*.16);C.lineTo(-9,R*.32);C.closePath();C.fillStyle=gold;C.fill();C.restore();
label('N',X-s*R*.74,Y-c*R*.74+6,small?16:21,gold,'center');let bearing=Math.round((angle*180/Math.PI%360+360)%360)%360;
panel(12,12,small?Math.min(w-108,260):400,small?81:98,'#0c252cf2');label('WALDORF ROAD',26,small?35:43,small?17:23);
label(['1928 aerial  /  estimated relief','Modern imagery  /  USGS relief','Street map  /  USGS relief'][mode],26,small?57:70,small?12:17,gold);label('Facing '+['N','NE','E','SE','S','SW','W','NW'][Math.round(bearing/45)%8]+'  ·  '+String(bearing).padStart(3,'0')+'°   /   True vertical scale',26,small?78:94,small?11:14);
let note=mode?'Esri  ·  USGS 3DEP  /  Approximate site marker':'UCSB C-300 K-249  /  Estimated 1928–56 relief with modern gaps';if(small)note=mode?'Esri  ·  USGS 3DEP':'Early photos + modern terrain in gaps';
let pad=el('controls').offsetHeight+29;panel(12,h-pad-30,small?260:526,30,'#0c252ce6');label(note,23,h-pad-10,small?12:15);
}
function tick(t){if(playing){angle+=Math.min(60,t-last)*Math.PI/20000;draw()}last=t;requestAnimationFrame(tick)}
function pause(){playing=false;el('play').textContent='Orbit'}
el('play').onclick=()=>{playing=!playing;el('play').textContent=playing?'Pause':'Orbit'};
el('view').onchange=e=>{mode=e.target.selectedIndex;draw()};el('north').onclick=()=>{pause();angle=0;draw()};el('south').onclick=()=>{pause();angle=Math.PI;draw()};
function zoomBy(f){dist=Math.min(920,Math.max(170,dist*f));draw()}
el('closer').onclick=()=>zoomBy(.8);el('away').onclick=()=>zoomBy(1.25);
let drag;canvas.onpointerdown=e=>{pause();drag=e;canvas.setPointerCapture(e.pointerId)};canvas.onpointermove=e=>{if(!drag)return;angle-=(e.clientX-drag.clientX)*.007;tilt=Math.min(1.48,Math.max(.25,tilt+(e.clientY-drag.clientY)*.005));drag=e;draw()};canvas.onlostpointercapture=canvas.onpointerup=()=>drag=null;canvas.onwheel=e=>{e.preventDefault();zoomBy(Math.exp(e.deltaY*.001))};window.onresize=resize;
</script></html>
