#!/usr/bin/env python3
"""교육운영 앱 내보내기 → 공개용 집계(results/data.json). 기관·사람 이름은 절대 내보내지 않는다.
사용: python3 -I results/collect.py programs.txt orgs.txt 연도 [기준일 YYYY-MM-DD]
규칙: 종료일이 지났고 결과(또는 수료·모든 차수)가 완료된 교육만. 개인 일정, 무료 강사지원 사업은 제외.
집합·출강은 차수별 1회, 같은 날 같은 제목은 1건. 온라인은 수료 인원을 더한 '누적 수료'."""
import sys,json,datetime,collections,pathlib
KST=datetime.timezone(datetime.timedelta(hours=9))
def rd(f):
    o=[]
    for l in open(f,encoding="utf-8"):
        try:j=json.loads(l)
        except ValueError:continue
        if isinstance(j,dict) and "data" in j:o.append(j)
    return o
Y=sys.argv[3];T=sys.argv[4] if len(sys.argv)>4 else datetime.datetime.now(KST).date().isoformat()
O={j["id"]:j["data"].get("name","") for j in rd(sys.argv[2])}
has=lambda t,*k:any(x in t for x in k)
def kind(t):
    if has(t,"인권","학대"):return "인권교육"
    if has(t,"AI","홍보","사업계획","바리스타","참여자를 움직이는"):return "기획·홍보·AI 활용"
    return "종사자 역량강화"
def target(t,o):
    if has(t,"이용자","이용인") and "종사자" not in t or "인생 2막" in t:return "복지시설 이용자"
    if "활동지원사" in t or "활동지원" in o:return "장애인활동지원사"
    if "맞춤돌봄" in t or "노인통합지원" in o:return "노인돌봄 종사자"
    if "장애인" in t or has(o,"장애인","장애"):return "장애인복지시설 종사자"
    if has(o,"노인","요양","실버","시니어카운티") or has(t,"노인","요양"):return "노인복지시설 종사자"
    return "복지기관 종사자"
off={};online=0;courses=collections.Counter();orgs=set()
for j in rd(sys.argv[1]):
    d=j["data"];e=str(d.get("endDate") or "");s=d.get("steps") or {};r=d.get("rounds") or []
    if e[:4]!=Y or e>T or d.get("personal") or "무료 강사지원" in str(d.get("memo","")):continue
    done=lambda k:bool((s.get(k) or {}).get("done"))
    rdone=r and all(((x.get("steps") or {}).get("result") or {}).get("done") for x in r)
    t=str(d.get("title",""));o=O.get(d.get("orgId"),"")
    if d.get("mode")=="online":
        if not(done("cert") or done("result")):continue
        try:n=int(d.get("completed") or 0)
        except ValueError:n=0
        online+=n;courses["급여제공지침교육" if "급여제공지침" in t else "법정의무교육 등"]+=n
    else:
        if not(done("result") or rdone):continue
        off.setdefault((e,t),(o,r,str(d.get("courseHours") or "")))
    orgs.add(d.get("orgId"))
    orgs.update(d.get("partOrgs") or [])
M=[0]*12;K=collections.Counter();L=[]
for (e,t),(o,r,h) in off.items():
    n=max(1,len(r));K[kind(t)]+=n
    for x in r or [{"endDate":e}]:M[int(str(x.get("endDate") or e)[5:7])-1]+=1
    L.append({"e":e,"m":int(e[5:7]),"kind":kind(t),"target":target(t,o),"n":n})
L.sort(key=lambda x:x["e"],reverse=True)
for x in L:del x["e"]
D={"year":int(Y),"asof":T,"sessions":sum(M),"online":online,"orgs":len({x for x in orgs if x and "모든사람" not in O.get(x,"")}),"months":M,"kinds":K.most_common(),"courses":courses.most_common(),"recent":L[:12]}
p=pathlib.Path(__file__).parent/"data.json";A=json.loads(p.read_text("utf-8")) if p.exists() else {}
A[Y]=D;p.write_text(json.dumps(A,ensure_ascii=False,indent=1),"utf-8")
print(json.dumps(D,ensure_ascii=False))
