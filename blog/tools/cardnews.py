#!/usr/bin/env python3
"""교육 이야기 카드뉴스(1080x1350). python3 blog/tools/cardnews.py spec.json 사진폴더 출력폴더 이름
spec: 카드 목록. kind = cover(사진 전체) | photo(위 사진+아래 글) | sheet(활동지 표) | color(색 바탕) | program(사진+시간표) | end(문의)
공통: title(줄바꿈 \\n), body, color(blue|orange|green|red), photo, pos(사진 위치 예 '50% 30%')
sheet: cols, rows / color: items / program: rows[[때,과목,한 줄]] / cover: label, cue(예 '넘겨 보기 →', 영상·자동 넘김이면 뺀다)
맨 뒤에 reel 을 붙이면 릴스용 1080x1920(이름-r1.jpg ...)만 만든다. 위 200px, 아래 370px는 페이스북 버튼 자리라 글을 두지 않는다.
결과: 이름-1.jpg ... 이름-cover.jpg(목록용 정사각형)"""
import re,sys,json,base64,os,html,pathlib
from playwright.sync_api import sync_playwright
spec,src,out,name=json.load(open(sys.argv[1],encoding="utf-8")),sys.argv[2],sys.argv[3],sys.argv[4]
B=pathlib.Path(__file__).resolve().parent.parent
du=lambda p,t:f"data:image/{t};base64,"+base64.b64encode(open(p,"rb").read()).decode()
LOGO=du(B/"logo_ko.png","png");C={"blue":"#1E5591","orange":"#B84A0C","green":"#2B7012","red":"#B51414"}
G={"blue":'<rect x="11" y="11" width="78" height="78" rx="14"/>',"orange":'<path d="M89 11H26Q11 11 11 26V74Q11 89 26 89H89"/>',"green":'<path d="M50 11V30Q48 66 11 89M50 30Q52 66 89 89"/>',"red":'<path d="M11 11H72Q89 11 89 30Q89 50 70 50H30Q11 50 11 70Q11 89 30 89H89"/>'}
e=lambda s:html.escape(s or "").replace("\n","<br>")
g=lambda k,c,st:f'<svg viewBox="0 0 100 100" style="position:absolute;{st}" fill="none" stroke="{c}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round">{G[k]}</svg>'
CSS="""*{margin:0;box-sizing:border-box}body{width:1080px;font-family:'Noto Sans CJK KR',sans-serif;word-break:keep-all;color:#15243A;position:relative;overflow:hidden;background:#fff;letter-spacing:-.02em}
.ph{position:absolute;left:0;top:0;width:100%;object-fit:cover}h1{font-weight:900;line-height:1.26;letter-spacing:-.035em}p{font-size:39px;line-height:1.62}
.no{position:absolute;right:64px;bottom:50px;font-size:30px;font-weight:700;opacity:.65}.lg{position:absolute;left:72px;bottom:44px;height:46px}
table{width:100%;border-collapse:collapse}th,td{text-align:left;vertical-align:middle}"""
def card(s,i,n,H=1350):
    k=s["kind"];c=C[s.get("color","blue")];ph=lambda h:f'<img class="ph" style="height:{h}px;object-position:{s.get("pos","50% 50%")}" src="{du(os.path.join(src,s["photo"]),"jpeg")}">'
    no=f'<div class="no">{i}/{n}</div>';lg=f'<img class="lg" src="{LOGO}">'
    if k=="cover":
        return ph(H)+f'''<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,20,38,0) 34%,rgba(9,20,38,.82) 80%)"></div>
<div style="position:absolute;left:72px;right:60px;bottom:{170 if H>1100 else 80}px;color:#fff"><div style="font-size:36px;font-weight:700;margin-bottom:22px">{e(s["label"])}</div><h1 style="font-size:98px">{e(s["title"])}</h1></div>'''+(f'<div class="no" style="color:#fff;opacity:.9;font-size:34px">{e(s["cue"])}</div>' if H>1100 and s.get("cue") else "")
    if k=="photo":
        return ph(760)+f'<div style="position:absolute;left:72px;right:64px;top:808px"><h1 style="font-size:68px;color:{c}">{e(s["title"])}</h1><p style="margin-top:22px">{e(s["body"])}</p></div>'+lg+no
    if k=="sheet":
        hd="".join(f'<th style="padding:22px 20px;font-size:32px;background:{b};color:{f}">{e(t)}</th>' for t,b,f in zip(s["cols"],["#3A4254","#E9D5F3","#ECEEEF"],["#fff","#15243A","#15243A"]))
        rw="".join(f'<tr><td style="background:#FFF1A8;font-size:35px;font-weight:700;padding:0 20px;width:340px;height:{s.get("rh",92)}px;border-bottom:3px solid #fff">{e(r)}</td><td style="background:#F7EEFB;border-bottom:3px solid #fff;width:310px"></td><td style="background:#F6F7F7;border-bottom:3px solid #fff"></td></tr>' for r in s["rows"])
        return f'<div style="padding:84px 64px 0 72px"><h1 style="font-size:68px;color:{c}">{e(s["title"])}</h1><p style="margin:22px 0 36px">{e(s["body"])}</p><table><tr>{hd}</tr>{rw}</table><p style="margin-top:32px;font-weight:900;font-size:44px">{e(s.get("ask"))}</p></div>'+lg+no
    if k=="color":
        it="".join(f'<div style="border-top:2px solid rgba(255,255,255,.45);padding:30px 0"><div style="font-size:44px;font-weight:900">{e(a)}</div><div style="font-size:36px;line-height:1.5;margin-top:8px">{e(b)}</div></div>' for a,b in s["items"])
        return f'<div style="position:absolute;inset:0;background:{c}"></div>'+g(s.get("color","blue"),"rgba(255,255,255,.13)","width:640px;right:-150px;top:-110px")+f'<div style="position:absolute;left:72px;right:72px;top:110px;color:#fff"><h1 style="font-size:82px">{e(s["title"])}</h1><p style="margin:28px 0 50px">{e(s["body"])}</p>{it}</div><div class="no" style="color:#fff">{i}/{n}</div>'
    if k=="program":
        rw="".join(f'<tr><td style="font-size:36px;font-weight:900;color:{c};width:190px;padding:22px 0;border-top:2px solid #D5DCE4">{e(a)}</td><td style="border-top:2px solid #D5DCE4;padding:22px 0"><div style="font-size:41px;font-weight:900">{e(b)}</div><div style="font-size:33px;color:#42546A;margin-top:4px">{e(d)}</div></td></tr>' for a,b,d in s["rows"])
        return ph(500)+f'<div style="position:absolute;left:72px;right:64px;top:546px"><h1 style="font-size:64px;color:{c}">{e(s["title"])}</h1><p style="margin:14px 0 26px;font-size:36px">{e(s["body"])}</p><table>{rw}</table></div>'+lg+no
    q="".join(g(x,c2,f"width:150px;left:{72+j*182}px;top:110px") for j,(x,c2) in enumerate([("blue","#225F9C"),("orange","#E97132"),("green","#4EA72E"),("red","#FF0000")]))
    return q+f'<div style="position:absolute;left:72px;right:64px;top:370px"><h1 style="font-size:84px">{e(s["title"])}</h1><p style="margin-top:34px">{e(s["body"])}</p><div style="margin-top:56px;border-top:4px solid #15243A;padding-top:34px;font-size:44px;font-weight:900;line-height:1.7">055-755-4988<br>modeun.or.kr</div></div>'+lg+no
REEL=sys.argv[5:]==["reel"]
RC=".in{position:absolute;left:0;top:200px;width:1080px;height:1350px}"
def reel(s,i,n):
    if s["kind"]=="cover":return card(s,i,n,1920).replace("bottom:170px","bottom:430px")
    h=card(s,i,n);h=re.sub(r'class="ph" style="height:(\d+)px',lambda m:f'class="ph" style="top:-200px;height:{int(m[1])+200}px',h)
    return '<div class="in">'+h.replace('position:absolute;inset:0;background','position:absolute;left:0;right:0;top:-200px;bottom:-370px;background')+'</div>'+('' if s['kind']=='color' else '<div style="position:absolute;left:0;right:0;bottom:0;height:350px;background:#15243A"></div>')
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    J=[(s,i,1350,f"{name}-{i}.jpg") for i,s in enumerate(spec,1)]+[(spec[0],1,1080,f"{name}-cover.jpg")]
    if REEL:J=[(s,i,1920,f"{name}-r{i}.jpg") for i,s in enumerate(spec,1)]
    for s,i,H,f in J:
        w=b.new_page(viewport={"width":1080,"height":H});w.set_content(f'<meta charset=utf-8><style>{CSS}body{{height:{H}px}}{RC}</style>'+(reel(s,i,len(spec)) if REEL else card(s,i,len(spec),H)));w.wait_for_timeout(150)
        w.screenshot(path=os.path.join(out,f),type="jpeg",quality=88);w.close()
    b.close()
