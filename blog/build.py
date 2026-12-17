#!/usr/bin/env python3
"""모든사람 이야기(블로그) 만들기. 저장소 맨 위에서: python3 blog/build.py
blog/posts/번호-영문주소.md 를 읽어 글 페이지, 목록, 첫 화면 최근 글, rss.xml, sitemap.xml 을 만든다.
머리말: title, date(YYYY-MM-DD), category, cover, cover_alt, summary, tags, program(교육 id, 공개 안 함) / '---' 다음부터 본문.
본문: 문단, '## 소제목', '- 목록', '**굵게**', '[글](https://주소)', '![설명](그림파일)'. 그림은 blog/img/ 에 둔다."""
import re,html,pathlib,datetime,json
from email.utils import format_datetime
R=pathlib.Path(__file__).resolve().parent.parent;B=R/"blog";S="https://modeun.or.kr"
e=lambda s:html.escape(s,quote=True)
def inl(t):
    t=e(t);t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)',r'<a href="\2">\1</a>',t)
def md(t,base="img/"):
    o=[]
    for b in re.split(r'\n\s*\n',t.strip()):
        m=re.fullmatch(r'!\[(.*?)\]\((.+?)\)',b.strip())
        if m:o.append(f'<img src="{base}{e(m[2])}" alt="{e(m[1])}" loading="lazy">')
        elif b.startswith("## "):o.append(f"<h2>{inl(b[3:])}</h2>")
        elif b.startswith("- "):o.append("<ul>"+"".join(f"<li>{inl(l[2:])}</li>" for l in b.splitlines())+"</ul>")
        else:o.append("<p>"+inl(b).replace("\n","<br>")+"</p>")
    return "\n".join(o)
def load(f):
    h,b=f.read_text("utf-8").split("\n---\n",1)
    p=dict(x.split(": ",1) for x in h.splitlines() if ": " in x)
    for k in("title","date","category","cover","cover_alt","summary"):assert p.get(k),f"{f.name}: {k} 없음"
    assert(B/"img"/p["cover"]).exists(),f"{f.name}: 그림 없음"
    return p|{"slug":re.sub(r'^\d+-','',f.stem),"no":f.stem,"body":b,"d":datetime.date.fromisoformat(p["date"])}
P=sorted((load(f) for f in(B/"posts").glob("*.md")),key=lambda p:(p["d"],p["no"]),reverse=True)
kd=lambda d:f"{d.year}년 {d.month}월 {d.day}일"
idx=(R/"index.html").read_text("utf-8")
foot=re.search(r'<footer.*?</footer>',idx,re.S)[0]
head=re.search(r'<header.*?</header>',(R/"group.html").read_text("utf-8"),re.S)[0].replace(' aria-current="page"','')
head=re.sub(r'(href|src)="(?!https?:|#)',r'\1="../',head).replace('href="../blog/"','href="./" aria-current="page"')
def page(title,desc,url,img,main,typ="website",head=head):
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | 모든사람사회적협동조합</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{typ}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<link rel="alternate" type="application/rss+xml" title="모든사람 이야기" href="{S}/rss.xml">
<link rel="icon" href="../img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&family=Gowun+Batang:wght@700&display=swap">
<link rel="stylesheet" href="../css/style.css">
<link rel="stylesheet" href="../blog/blog.css">
</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
{head}
<main id="main">
{main}
</main>
{foot}
<script src="../js/config.js"></script>
<script src="../js/site.js"></script>
</body>
</html>
'''
def card(p,pre="",h="h2"):
    return f'<a class="post-card" href="{pre}{p["slug"]}.html"><img src="{pre}img/{e(p["cover"])}" alt="" width="1080" height="1080" loading="lazy"><span class="cat">{e(p["category"])}</span><{h}>{e(p["title"])}</{h}><time datetime="{p["date"]}">{kd(p["d"])}</time></a>'
for p in P:
    tags="".join(f"<li>#{e(t.strip())}</li>" for t in p.get("tags","").split(",") if t.strip())
    (B/f'{p["slug"]}.html').write_text(page(p["title"],p["summary"],f'{S}/blog/{p["slug"]}.html',f'{S}/blog/img/{p["cover"]}',f'''<article class="post">
<a class="back" href="./">모든사람 이야기</a>
<h1>{e(p["title"])}</h1>
<p class="meta">{e(p["category"])} · <time datetime="{p["date"]}">{kd(p["d"])}</time></p>
<img class="cover" src="img/{e(p["cover"])}" alt="{e(p["cover_alt"])}" width="1080" height="1080">
{md(p["body"])}
<ul class="tags">{tags}</ul>
<div class="note-box"><div><strong>우리 기관에도 인권교육이 필요하다면</strong><br><span class="muted">일정과 상황을 듣고 알맞은 교육을 안내해 드립니다.</span></div><a class="btn" href="../index.html#contact">교육 문의하기</a></div>
</article>''',"article"),"utf-8")
(B/"index.html").write_text(page("모든사람 이야기","교육 현장 소식과 돌봄 현장에 도움이 되는 인권 이야기를 나눕니다.",f"{S}/blog/",f"{S}/img/symbol.jpg",'<section class="blog-list"><div class="wrap"><div class="sec-head"><h1 class="h-display">모든사람 이야기</h1><p class="lead">교육 현장 소식과 돌봄 현장에 도움이 되는 인권 이야기를 나눕니다.</p></div><div class="posts">'+"\n".join(card(p) for p in P)+'</div></div></section>'),"utf-8")
A,Z="<!-- blog:start -->","<!-- blog:end -->"
if A in idx:
    i,j=idx.index(A)+len(A),idx.index(Z)
    (R/"index.html").write_text(idx[:i]+"\n"+"\n".join(card(p,"blog/","h3") for p in P[:3])+"\n"+idx[j:],"utf-8")
kst=datetime.timezone(datetime.timedelta(hours=9))
items="".join(f'<item><title>{e(p["title"])}</title><link>{S}/blog/{p["slug"]}.html</link><guid>{S}/blog/{p["slug"]}.html</guid><category>{e(p["category"])}</category><pubDate>{format_datetime(datetime.datetime.combine(p["d"],datetime.time(9),kst))}</pubDate><description>{e(md(p["body"],S+"/blog/img/"))}</description></item>\n' for p in P[:30])
(R/"rss.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>모든사람 이야기</title><link>{S}/blog/</link><description>모든사람사회적협동조합의 교육 소식과 인권 이야기</description><language>ko</language>\n{items}</channel></rss>\n',"utf-8")
RD=R/"results"/"data.json"
if RD.exists():
    A_=json.loads(RD.read_text("utf-8"));Y=max(A_);D=A_[Y];a=datetime.date.fromisoformat(D["asof"]);mx=max(D["months"]) or 1
    last=a.month if a.year==int(Y) else 12
    bars="".join(f'<li><span>{i+1}월</span><i style="width:{n/mx*100:.1f}%"></i><b>{n}회</b></li>' for i,n in enumerate(D["months"][:last]) if any(D["months"][:i+1]))
    tb=lambda rows,u:"<table>"+"".join(f"<tr><th scope=row>{e(k)}</th><td>{n:,}{u}</td></tr>" for k,n in rows)+"</table>"
    rec="".join(f'<tr><td>{x["m"]}월</td><td>{e(x["kind"])}</td><td>{e(x["target"])}</td><td>{x["n"]}회</td></tr>' for x in D["recent"])
    rh=head.replace('href="./" aria-current="page"','href="../blog/"').replace('href="../results/"','href="./" aria-current="page"')
    (R/"results"/"index.html").write_text(page("교육실적",f"{Y}년 모든사람 사회적협동조합의 출강교육과 온라인교육 실적입니다.",f"{S}/results/",f"{S}/img/symbol.jpg",f'''<section class="blog-list results"><div class="wrap">
<div class="sec-head"><h1 class="h-display">{Y}년 교육실적</h1><p class="lead">{kd(a)}까지 마친 교육을 모았습니다. 매주 새로 집계합니다.</p></div>
<dl class="nums"><div><dt>출강·집합교육</dt><dd>{D["sessions"]:,}회</dd></div><div><dt>온라인교육 누적 수료</dt><dd>{D["online"]:,}건</dd></div><div><dt>함께한 기관</dt><dd>{D["orgs"]:,}곳</dd></div></dl>
<div class="two"><div><h2>월별 출강·집합교육</h2><ul class="bars">{bars}</ul></div><div><h2>분야별 출강·집합교육</h2>{tb(D["kinds"],"회")}<h2>온라인교육 누적 수료</h2>{tb(D["courses"],"건")}</div></div>
<h2>최근 진행한 교육</h2><div class="scroll"><table class="rec"><thead><tr><th>시기</th><th>교육</th><th>대상</th><th>횟수</th></tr></thead><tbody>{rec}</tbody></table></div>
<p class="muted">여러 차수로 나눈 교육은 차수마다 1회로 셉니다. 온라인은 한 사람이 여러 과정을 마치면 과정마다 셉니다. 기관 이름은 싣지 않습니다.</p>
<div class="note-box"><div><strong>우리 기관 교육도 상담해 보세요</strong><br><span class="muted">일정과 상황을 듣고 알맞은 교육을 안내해 드립니다.</span></div><a class="btn" href="../index.html#contact">교육 문의하기</a></div>
</div></section>''',head=rh),"utf-8")
U=[f"{S}/",f"{S}/results/",f"{S}/group.html",f"{S}/outreach.html",f"{S}/blog/"]
(R/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc></url>\n" for u in U)+"".join(f'<url><loc>{S}/blog/{p["slug"]}.html</loc><lastmod>{p["date"]}</lastmod></url>\n' for p in P)+"</urlset>\n","utf-8")
(R/"robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /blog/posts/\n\nSitemap: {S}/sitemap.xml\n")
print(len(P),"편 완료")
