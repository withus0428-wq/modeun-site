# 모든사람 블로그 이미지 틀. 사용: python3 make_blog_images.py spec.json 출력폴더
# spec: [{"kind":"thumb|card|banner|profile","file":"a.png","color":"blue|orange|green|red","label":"","title":"줄1\n줄2","sub":"","items":[["제목","설명"],...]}]
import sys,json,base64,os,html
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__))
LOGO="data:image/png;base64,"+base64.b64encode(open(os.path.join(here,"logo_ko.png"),"rb").read()).decode()
C={"blue":"#225F9C","orange":"#C9530F","green":"#2F7A14","red":"#C81414"}
L={"blue":"#225F9C","orange":"#E97132","green":"#4EA72E","red":"#FF0000"}
P={"blue":'<rect x="11" y="11" width="78" height="78" rx="14"/>',
"orange":'<path d="M89 11H26Q11 11 11 26V74Q11 89 26 89H89"/>',
"green":'<path d="M50 11V30Q48 66 11 89M50 30Q52 66 89 89"/>',
"red":'<path d="M11 11H72Q89 11 89 30Q89 50 70 50H30Q11 50 11 70Q11 89 30 89H89"/>'}
def g(k,size,col,style=""):
    return f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" style="{style}" fill="none" stroke="{col}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round">{P[k]}</svg>'
e=lambda s:html.escape(s or "").replace("\n","<br>")
CSS="*{margin:0;box-sizing:border-box}body{font-family:'Noto Sans CJK KR',sans-serif;word-break:keep-all;position:relative;overflow:hidden;color:#16273B}div,img,svg{position:absolute}"
def page(s):
    k=s["kind"];c=s.get("color","blue")
    if k=="thumb":
        W,H=1080,1080
        b=f'''<div style="inset:0;background:{C[c]}"></div>{g(c,760,"rgba(255,255,255,.16)","right:-150px;bottom:-40px")}
<div style="left:84px;top:88px;font-size:38px;font-weight:700;color:#fff">{e(s.get("label"))}</div>
<div style="left:84px;top:176px;width:920px;font-size:{s.get("size",96)}px;font-weight:900;line-height:1.28;color:#fff">{e(s["title"])}</div>
<div style="left:84px;bottom:208px;width:900px;font-size:40px;font-weight:500;line-height:1.5;color:#fff">{e(s.get("sub"))}</div>
<div style="left:0;right:0;bottom:0;height:140px;background:#fff"></div><img src="{LOGO}" style="left:84px;bottom:38px;height:64px">'''
    elif k=="card":
        it=s["items"];W=1080;rh=176;H=250+rh*len(it)+60;o=["blue","orange","green","red"]
        b=f'<div style="left:84px;top:76px;font-size:60px;font-weight:900">{e(s["title"])}</div>'
        for i,(t,d) in enumerate(it):
            y=220+i*rh
            b+=f'<div style="left:84px;right:84px;top:{y}px;height:2px;background:#D5DCE4"></div>{g(o[i%4],76,L[o[i%4]],f"left:90px;top:{y+50}px")}<div style="left:220px;top:{y+32}px;font-size:42px;font-weight:700">{e(t)}</div><div style="left:220px;top:{y+96}px;width:776px;font-size:32px;color:#42546A">{e(d)}</div>'
    elif k=="banner":
        W,H=1932,600
        b="".join(g(x,215,L[x],f"left:{1370+(i%2)*245}px;top:{70+(i//2)*245}px") for i,x in enumerate(P))
        b+=f'<div style="left:120px;top:150px;font-size:88px;font-weight:900;line-height:1.3">{e(s["title"])}</div><div style="left:124px;top:404px;font-size:38px;font-weight:500;color:#42546A">{e(s.get("sub"))}</div>'
    else:
        W=H=800
        b="".join(g(x,230,L[x],f"left:{150+(i%2)*270}px;top:{150+(i//2)*270}px") for i,x in enumerate(P))
    return W,H,f'<meta charset=utf-8><style>{CSS}body{{width:{W}px;height:{H}px;background:#fff}}</style>{b}'
out=sys.argv[2];os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for s in json.load(open(sys.argv[1])):
        W,H,h=page(s);pg=br.new_page(viewport={"width":W,"height":H});pg.set_content(h);pg.screenshot(path=os.path.join(out,s["file"]));pg.close()
    br.close()
