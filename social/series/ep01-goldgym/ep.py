import json,sys,os
D='/tmp/claude-0/s/276082435041/scratchpad/ep1/img/'
P='/home/user/neolivis-coder/portfolio/images/'
C={'Omid':'#F5C400','NeoLivis':'#a78bfa','Léo':'#38bdf8','Amin':'#34d399'}
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:I,sans-serif;background:#000;color:#fff}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.blur{filter:blur(18px) brightness(.45);transform:scale(1.1)}
.top{position:absolute;top:90px;left:0;right:0;text-align:center}
.ep{display:inline-block;padding:12px 28px;border-radius:40px;background:rgba(0,0,0,.55);font-size:28px;font-weight:700;letter-spacing:1px}
.ep b{color:#F5C400}.ep i{font-style:normal;color:#a78bfa}
.lab{font-size:130px;font-weight:900;text-shadow:0 6px 30px rgba(0,0,0,.8);color:#fff}
.bubs{position:absolute;left:60px;right:60px;bottom:360px;display:flex;flex-direction:column;gap:22px}
.b{background:rgba(10,10,14,.78);border-radius:30px;padding:26px 32px 30px;box-shadow:0 20px 50px rgba(0,0,0,.45);border:2px solid rgba(255,255,255,.12)}
.b.r{margin-left:80px}.b.l{margin-right:80px}
.n{font-size:30px;font-weight:800;margin-bottom:8px}
.t{font-size:44px;line-height:1.28;font-weight:600}
.ph{position:absolute;left:330px;top:200px;width:420px;height:880px;border-radius:60px;border:14px solid #0a0a0a;overflow:hidden;background:#000 center top/100% auto no-repeat;box-shadow:0 40px 90px rgba(0,0,0,.6)}
.br{position:absolute;left:70px;right:70px;top:420px;border-radius:24px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6);background:#fff}
.br .bar{height:46px;background:#e5e7eb;display:flex;gap:10px;align-items:center;padding-left:20px}.br .bar i{width:14px;height:14px;border-radius:50%;background:#9ca3af;display:block}
.br .sh{height:590px;background:center top/100% auto no-repeat}
.ok{position:absolute;left:0;right:0;top:1110px;text-align:center}.ok span{display:inline-block;background:#16a34a;color:#fff;font-size:46px;font-weight:800;padding:20px 40px;border-radius:50px;box-shadow:0 15px 40px rgba(0,0,0,.5)}
.end{position:absolute;left:0;right:0;bottom:0;height:1000px;background:linear-gradient(180deg,transparent,rgba(12,8,30,.92) 30%,#0c081e)}
.ec{position:absolute;left:70px;right:70px;bottom:330px}
.ec h1{font-size:72px;line-height:1.1;font-weight:900}
.ec .a{margin-top:30px;display:inline-block;background:#F5C400;color:#111;font-size:40px;font-weight:800;padding:16px 30px;border-radius:40px}
.ec .h{margin-top:28px;font-size:36px;font-weight:700;color:#ddd6fe}
.ec .f{margin-top:24px;font-size:26px;color:#c4b5fd;opacity:.85}
'''
def bubbles(lines):
    out=[]
    for i,(n,t) in enumerate(lines):
        out.append(f'<div class="b {"l" if i%2==0 else "r"}" style="border-left:8px solid {C[n]}"><div class="n" style="color:{C[n]}">{n}</div><div class="t">{t}</div></div>')
    return '<div class="bubs">'+''.join(out)+'</div>'
def scene(s):
    b=''
    if s.get('img'): b+=f'<div class="bg {"blur" if s.get("blur") else ""}" style="background-image:url(file://{D}{s["img"]}.png)"></div>'
    b+='<div class="top"><span class="ep"><i>NeoLivis</i> × <b>Gold Gym</b> · Épisode 1</span>'
    b+='</div>'
    if s.get('phone'): b+=f'<div class="ph" style="background-image:url(file://{P}{s["phone"]}.webp)"></div>'
    if s.get('browser'): b+=f'<div class="br"><div class="bar"><i></i><i></i><i></i></div><div class="sh" style="background-image:url(file://{P}{s["browser"]}.webp)"></div></div>'
    if s.get('ok'): b+=f'<div class="ok"><span>{s["ok"]}</span></div>'
    if s.get('lines') or s.get('label'):
        bb=bubbles(s.get('lines',[]))
        if s.get('label'): bb=bb.replace('<div class="bubs">','<div class="bubs"><div class="lab">'+s['label']+'</div>',1)
        b+=bb
    if s.get('end'):
        e=s['end'];b+=f'<div class="end"></div><div class="ec"><h1>{e["t"]}</h1><div class="a">{e["a"]}</div><div class="h">{e["h"]}</div><div class="f">{e["f"]}</div></div>'
    return f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file:///tmp/claude-0/s/276082435041/scratchpad/social/common.css"><style>{CSS}</style></head><body>{b}</body></html>'
spec=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
for i,s in enumerate(spec): open(f'{out}/s{i:02d}.html','w').write(scene(s))
print(len(spec))
