import base64, pathlib
F=pathlib.Path('/home/claude/fontsrc/node_modules/@fontsource')
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/d/'files'/f)}) format('woff2')}}" for n,d,w,f in [
 ('Inter','inter',400,'inter-latin-400-normal.woff2'),('Inter','inter',800,'inter-latin-800-normal.woff2'),('Inter','inter',900,'inter-latin-900-normal.woff2'),
 ('Vaz','vazirmatn',700,'vazirmatn-arabic-700-normal.woff2')])
html="""<!doctype html><html><head><meta charset=utf-8><style>"""+fonts+"""
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#1d1a16;color:#fff;font-family:Inter,Vaz;overflow:hidden;position:relative}
.hook{position:absolute;left:70px;right:70px;top:130px;font-weight:900;font-size:88px;line-height:1.05;letter-spacing:-2px}
.hook span{background:#F5A623;color:#1d1a16;padding:0 14px}
.bubble{position:absolute;left:70px;right:150px;top:520px;background:#fff;color:#1d1a16;border-radius:44px 44px 44px 8px;padding:40px 46px;font-size:56px;font-weight:800;line-height:1.2}
.who{position:absolute;left:70px;top:480px;font-size:34px;color:#F5A623;font-weight:800}
.site{position:absolute;left:110px;right:110px;top:840px;height:680px;background:#FBF6EC;border-radius:30px;overflow:hidden}
.bar{height:70px;background:#e9e1cf;display:flex;align-items:center;gap:14px;padding-left:26px}.dot{width:22px;height:22px;border-radius:50%;background:#ccc}
.el{position:absolute;border-radius:16px}
.logo{left:40px;top:110px;width:180px;height:60px;background:#F5A623;color:#1d1a16;font-weight:900;font-size:34px;display:flex;align-items:center;justify-content:center}
.nav{right:40px;top:122px;width:380px;height:36px;background:#d8cfbd}
.hero{left:40px;top:220px;right:40px;height:250px;background:#1d1a16}
.c1{left:40px;top:490px;width:250px;height:200px;background:#e2d8c4}.c2{left:315px;top:490px;width:250px;height:200px;background:#e2d8c4}.c3{left:590px;top:490px;width:200px;height:200px;background:#e2d8c4}
.px{position:absolute;left:240px;top:118px;color:#e11d48;font-weight:900;font-size:40px}
.deploy{position:absolute;left:110px;right:110px;top:1570px;font-size:44px;font-weight:800}
.track{height:34px;background:#3a352e;border-radius:20px;margin-top:18px;overflow:hidden}.fill{height:100%;background:#F5A623}
.end{position:absolute;left:70px;right:70px;top:560px;text-align:center;font-weight:900;font-size:100px;line-height:1.1}
.end small{display:block;font-size:52px;font-weight:800;color:#F5A623;margin-top:40px}
.fa{position:absolute;left:70px;right:70px;bottom:250px;text-align:center;font-family:Vaz;font-weight:700;font-size:50px;direction:rtl;color:#e9e1cf}
.en{position:absolute;left:70px;right:70px;bottom:250px;text-align:center;font-weight:800;font-size:48px;color:#e9e1cf}
.sub{position:absolute;left:70px;right:70px;top:405px;font-size:36px;font-weight:400;color:#cfc6b5;font-style:italic}
.brand{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-weight:900;font-size:42px;color:#F5A623}
</style></head><body>
<div id=s1>
<div class=hook>Quand le client dit :<br><span>«&nbsp;juste un petit truc&nbsp;»</span></div>
<div class=sub>When the client says “just a tiny thing”</div>
<div class=who>Client · 23:47</div>
<div class=bubble id=bub>Tu peux bouger le logo de 2&nbsp;px&nbsp;?&nbsp;🙏</div>
<div class=site id=site><div class=bar><div class=dot></div><div class=dot></div><div class=dot></div></div>
<div class="el logo" id=logo>LOGO</div><div class="el nav" id=nav></div><div class="el hero" id=hero></div>
<div class="el c1" id=c1></div><div class="el c2" id=c2></div><div class="el c3" id=c3></div><div class=px id=px>+2 px →</div></div>
<div class=deploy id=dep><span id=deptxt>Mise en ligne…</span><div class=track><div class=fill id=fill></div></div></div>
</div>
<div id=s2 style="display:none"><div class=end><div style="font-size:200px">🫠</div>Moi, 3&nbsp;heures plus tard :<small>✅ Logo déplacé de 2 px</small></div>
<div class=en>Me, 3 hours later: logo moved 2 px ✅</div></div>
<div class=brand>@like.servic</div>
<script>
const E=id=>document.getElementById(id);
function cl(x){return Math.max(0,Math.min(1,x))}
window.render=function(t){
 E('s1').style.display=t<7?'block':'none'; E('s2').style.display=t>=7?'block':'none';
 E('bub').style.transform=`scale(${t<0.25?0.6+1.6*t:1})`;
 const m=cl((t-1.2)/0.5); E('logo').style.transform=`translateX(${m*14}px)`; E('px').style.opacity=t>1.2&&t<2.2?1:0;
 const f=cl((t-2.2)/1.6); const ids=['nav','hero','c1','c2','c3','logo'];
 ids.forEach((id,i)=>{const d=cl(f*1.4-i*0.08);if(t>2.2){E(id).style.transform=`translate(${(i%2?1:-1)*d*120}px,${d*d*900}px) rotate(${(i%2?1:-1)*d*35}deg)`}});
 const shake=t>2.2&&t<3.8?Math.sin(t*70)*10:0; E('site').style.transform=`translateX(${shake}px)`;
 const p=t<4?0:Math.min(99,(t-4)*80); E('fill').style.width=p+'%';
 E('deptxt').textContent=t<4?'':(p>=99?(Math.floor(t*4)%2?'Mise en ligne… 99 % 🫠':'Mise en ligne… 99 %'):`Mise en ligne… ${Math.floor(p)} %`);
 E('dep').style.opacity=t<4?0:1;
 E('s2').style.opacity=cl((t-7)/0.25);
}
render(0);
</script></body></html>"""
pathlib.Path('/tmp/claude-0/-home-claude-neolivis-coder/265af956-cffb-51eb-891f-8a251c43b4de/scratchpad/fun1.html').write_text(html)
