"""Original cartoon: « Moi vs l'imprimante » — Laptop & Printer characters (SVG, JS render(t)).
Usage: python3 toon-imprimante.src.py out.html  → render frames with render(t) at 30 fps for DUR seconds."""
import base64, pathlib, sys, json
F=pathlib.Path('/home/claude/fontsrc/node_modules/@fontsource')
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/d/'files'/f)}) format('woff2')}}" for n,d,w,f in [
 ('Inter','inter',400,'inter-latin-400-normal.woff2'),('Inter','inter',800,'inter-latin-800-normal.woff2'),('Inter','inter',900,'inter-latin-900-normal.woff2')])
DUR=12.5
# who: L = laptop, P = printer
LINES=[
 (0.7,2.6,'L',"Imprime juste UNE page, s’il te plaît 🙏","Just print ONE page, please 🙏"),
 (2.7,4.3,'P',"Bourrage papier.","Paper jam."),
 (4.4,6.1,'L',"Mais tu n’as même pas de papier !","You don’t even have paper!"),
 (6.2,7.8,'P',"Encre cyan vide.","Cyan ink empty."),
 (7.9,9.5,'L',"C’est en NOIR ET BLANC !!","It’s BLACK AND WHITE!!"),
 (9.6,11.2,'P',"Mise à jour 1/47… ⏳","Installing update 1/47… ⏳"),
]
html="""<!doctype html><html><head><meta charset=utf-8><style>"""+fonts+"""
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:Inter;position:relative;
background:radial-gradient(120% 80% at 50% 30%,#fff6e3 0%,#ffe2b0 55%,#f5b85a 100%)}
#hook{position:absolute;left:60px;right:60px;top:110px;text-align:center}
#hook .fr{font-weight:900;font-size:84px;line-height:1.02;color:#1d1a16;letter-spacing:-2px}
#hook .en{font-weight:800;font-size:40px;color:#6b5a3c;margin-top:14px}
.bub{position:absolute;max-width:640px;background:#fff;border-radius:40px;padding:30px 38px;font-weight:900;font-size:54px;line-height:1.15;color:#1d1a16;
box-shadow:0 14px 0 rgba(0,0,0,.12);border:6px solid #1d1a16;transform-origin:bottom center}
#bL{left:50px;top:470px}#bP{right:50px;top:470px;background:#1d1a16;color:#fff;border-color:#1d1a16}
#sub{position:absolute;left:60px;right:60px;bottom:250px;text-align:center;font-weight:800;font-size:46px;color:#fff;
background:rgba(29,26,22,.82);border-radius:24px;padding:18px 24px}
#brand{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-weight:900;font-size:44px;color:#1d1a16}
#end{position:absolute;inset:0;background:#1d1a16;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:80px;opacity:0}
#end .a{font-size:110px;font-weight:900;line-height:1.05}#end .b{font-size:56px;font-weight:800;color:#F5A623;margin-top:50px;line-height:1.25}#end .c{font-size:40px;color:#cfc6b5;margin-top:30px}
svg{position:absolute;left:0;top:0}
</style></head><body>
<svg width=1080 height=1920 viewBox="0 0 1080 1920">
 <defs>
  <linearGradient id=scr x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#3b82f6"/><stop offset=1 stop-color="#1e3a8a"/></linearGradient>
  <linearGradient id=kb x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#e5e7eb"/><stop offset=1 stop-color="#9ca3af"/></linearGradient>
  <linearGradient id=pr x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#f8fafc"/><stop offset=1 stop-color="#cbd5e1"/></linearGradient>
  <radialGradient id=shadow><stop offset=0 stop-color="rgba(0,0,0,.25)"/><stop offset=1 stop-color="rgba(0,0,0,0)"/></radialGradient>
 </defs>
 <rect x=0 y=1480 width=1080 height=440 fill="#c98a3c"/><rect x=0 y=1480 width=1080 height=18 fill="#a86e2b"/>
 <ellipse cx=290 cy=1500 rx=230 ry=34 fill="url(#shadow)"/><ellipse cx=790 cy=1500 rx=250 ry=34 fill="url(#shadow)"/>
 <!-- LAPTOP -->
 <g id=lap>
  <g id=lapBody>
   <rect x=-210 y=-470 width=420 height=300 rx=34 fill="#111827"/>
   <rect x=-190 y=-450 width=380 height=260 rx=22 fill="url(#scr)" id=lScreen />
   <ellipse id=lEyeL cx=-75 cy=-350 rx=38 ry=44 fill="#fff"/><ellipse id=lEyeR cx=75 cy=-350 rx=38 ry=44 fill="#fff"/>
   <circle id=lPupL cx=-68 cy=-345 r=18 fill="#111827"/><circle id=lPupR cx=82 cy=-345 r=18 fill="#111827"/>
   <path id=lBrowL d="M-115 -410 L-40 -400" stroke="#0b1020" stroke-width=12 stroke-linecap=round />
   <path id=lBrowR d="M40 -400 L115 -410" stroke="#0b1020" stroke-width=12 stroke-linecap=round />
   <ellipse id=lMouth cx=0 cy=-255 rx=40 ry=8 fill="#0b1020"/>
   <ellipse cx=-135 cy=-285 rx=22 ry=12 fill="#f9a8d4" opacity=.7 /><ellipse cx=135 cy=-285 rx=22 ry=12 fill="#f9a8d4" opacity=.7 />
   <path id=lSweat d="M150 -440 q14 26 0 40 q-14 -14 0 -40z" fill="#7dd3fc" opacity=0 />
   <path d="M-250 -170 L250 -170 L285 -40 L-285 -40 Z" fill="url(#kb)" stroke="#6b7280" stroke-width=4 />
   <g fill="#6b7280" opacity=.6><rect x=-200 y=-150 width=400 height=14 rx=6 /><rect x=-215 y=-125 width=430 height=14 rx=6 /><rect x=-230 y=-100 width=460 height=14 rx=6 /><rect x=-90 y=-75 width=180 height=14 rx=6 /></g>
   <path id=lArmL d="M-260 -110 q-40 -40 -50 -110" stroke="#374151" stroke-width=16 fill=none stroke-linecap=round />
   <circle id=lHandL cx=-310 cy=-220 r=24 fill="#fbbf24" stroke="#374151" stroke-width=6 />
   <path id=lArmR d="M260 -110 q40 -40 50 -110" stroke="#374151" stroke-width=16 fill=none stroke-linecap=round />
   <circle id=lHandR cx=310 cy=-220 r=24 fill="#fbbf24" stroke="#374151" stroke-width=6 />
  </g>
 </g>
 <!-- PRINTER -->
 <g id=prn>
  <g id=prnBody>
   <rect x=-150 y=-500 width=300 height=110 rx=12 fill="#fff" stroke="#cbd5e1" stroke-width=4 id=paper />
   <rect x=-230 y=-420 width=460 height=360 rx=46 fill="url(#pr)" stroke="#64748b" stroke-width=6 />
   <rect x=-170 y=-120 width=340 height=34 rx=14 fill="#334155"/>
   <ellipse cx=-80 cy=-280 rx=40 ry=40 fill="#fff" stroke="#334155" stroke-width=5 /><ellipse cx=80 cy=-280 rx=40 ry=40 fill="#fff" stroke="#334155" stroke-width=5 />
   <circle id=pPupL cx=-80 cy=-272 r=16 fill="#111827"/><circle id=pPupR cx=80 cy=-272 r=16 fill="#111827"/>
   <rect id=pLidL x=-122 y=-322 width=84 height=40 fill="#e2e8f0"/><rect id=pLidR x=38 y=-322 width=84 height=40 fill="#e2e8f0"/>
   <path id=pBrowL d="M-125 -335 L-40 -325" stroke="#334155" stroke-width=12 stroke-linecap=round />
   <path id=pBrowR d="M40 -325 L125 -335" stroke="#334155" stroke-width=12 stroke-linecap=round />
   <ellipse id=pMouth cx=0 cy=-185 rx=46 ry=7 fill="#334155"/>
   <circle id=pLed cx=180 cy=-380 r=14 fill="#ef4444"/>
   <rect x=-40 y=-60 width=30 height=50 rx=10 fill="#64748b"/><rect x=10 y=-60 width=30 height=50 rx=10 fill="#64748b"/>
  </g>
 </g>
</svg>
<div id=hook><div class=fr>Moi vs l’imprimante&nbsp;🖨️</div><div class=en>Me vs the office printer</div></div>
<div class=bub id=bL></div><div class=bub id=bP></div>
<div id=sub></div>
<div id=brand>@like.servic</div>
<div id=end><div class=a>Ça vous parle ? 😅</div><div class=b>Sites web & support IT —<br>on s’en occupe.</div><div class=c>Relatable? Websites & IT support — we’ve got you.<br>@like.servic</div></div>
<script>
const LINES="""+json.dumps(LINES,ensure_ascii=False)+""";
const $=id=>document.getElementById(id);
const cl=x=>Math.max(0,Math.min(1,x));
function cur(t){return LINES.find(l=>t>=l[0]&&t<l[1])}
function ease(x){return 1-Math.pow(1-x,3)}
window.render=function(t){
 const c=cur(t), spk=c?c[2]:null;
 // laptop transform
 let lb=Math.sin(t*4.2)*8, ls=spk==='L'?1.04:1, lrot=0, lx=285, ly=1490;
 const angry=t>=7.9&&t<9.6, faint=t>=10.2;
 if(angry){lx+=Math.sin(t*60)*7;}
 if(faint){const f=ease(cl((t-10.2)/0.6)); lrot=-f*78; ly+=f*30; lb=0;}
 $('lap').setAttribute('transform',`translate(${lx},${ly+lb}) rotate(${lrot}) scale(${ls*0.98})`);
 // printer
 let pb=Math.sin(t*3.1+1)*6, ps=spk==='P'?1.04:1, px=790;
 if(t>=2.7&&t<3.3) px+=Math.sin(t*70)*6;
 $('prn').setAttribute('transform',`translate(${px+15},${1490+pb}) scale(${ps*1.08})`);
 // laptop face
 const blink=(t%2.6)<0.12||faint?0.1:1;
 ['L','R'].forEach(s=>{$('lEye'+s).setAttribute('ry',44*blink)});
 const look=spk==='P'?8:0; $('lPupL').setAttribute('cx',-68+look);$('lPupR').setAttribute('cx',82+look);
 const lo=spk==='L'?Math.abs(Math.sin(t*17))*34+6:(angry?6:8);
 $('lMouth').setAttribute('ry',lo); $('lMouth').setAttribute('rx',spk==='L'?36:40);
 $('lBrowL').setAttribute('d',angry?'M-115 -425 L-40 -395':'M-115 -410 L-40 -405');
 $('lBrowR').setAttribute('d',angry?'M40 -395 L115 -425':'M40 -405 L115 -410');
 $('lScreen').setAttribute('fill',angry?'#dc2626':(faint?'#475569':'url(#scr)'));
 $('lSweat').setAttribute('opacity',(t>4.4&&t<7.9)?1:0);
 // arms: plead in L1, wave in angry
 const wave=angry?Math.sin(t*20)*25:(t<2.6?Math.sin(t*6)*10:0);
 $('lHandL').setAttribute('cy',-220+wave);$('lHandR').setAttribute('cy',-220-wave);
 $('lArmL').setAttribute('d',`M-260 -110 q-40 -40 -50 ${-110+wave}`);$('lArmR').setAttribute('d',`M260 -110 q40 -40 50 ${-110-wave}`);
 // printer face: bored half lids, smug at end
 const smug=t>=9.6; const lid=smug?30:24;
 ['L','R'].forEach(s=>$('pLid'+s).setAttribute('height',(t%3.4)<0.12?80:lid));
 const po=spk==='P'?Math.abs(Math.sin(t*13))*26+5:7;
 $('pMouth').setAttribute('ry',po);
 $('pMouth').setAttribute('cy',smug&&spk!=='P'?-190:-185);
 $('pLed').setAttribute('fill',(Math.floor(t*4)%2)?'#ef4444':'#7f1d1d');
 $('paper').setAttribute('y',t>=2.7&&t<4.3?-470+Math.sin(t*30)*8:-500);
 // bubbles
 ['L','P'].forEach(w=>{const b=$('b'+w); if(c&&c[2]===w){b.textContent=c[3];const k=ease(cl((t-c[0])/0.18));b.style.opacity=1;b.style.transform=`scale(${0.6+0.4*k})`;}else{b.style.opacity=0;}});
 $('sub').textContent=c?c[4]:''; $('sub').style.opacity=c?1:0;
 // hook visible always but smaller after 1s
 const h=cl((t-0.9)/0.4); $('hook').style.transform=`scale(${1-0.25*h}) translateY(${-40*h}px)`;
 $('end').style.opacity=cl((t-11.4)/0.3);
}
render(0);
</script></body></html>"""
pathlib.Path(sys.argv[1]).write_text(html)
json.dump({'dur':DUR,'lines':LINES},open(sys.argv[1]+'.json','w'),ensure_ascii=False)
