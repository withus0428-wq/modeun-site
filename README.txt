모든사람사회적협동조합 교육 홈페이지 파일

[고쳐야 할 곳]
- 연락처·안내 문구 : 구글시트 [설정] 탭에서 수정 (비우면 홈페이지에서 숨김)
- js/config.js : 구글시트 연결 주소(appsScriptUrl)만
- js/courses.js : 교육과정 목록 (과정명·시간)
- img/courses/ : 과정 소개 그림 (과정코드.jpg)

[파일 구성]
index.html     첫 화면 (교육과정, 사업주훈련, 인권컨설팅, 교육 문의)
group.html     집합교육 일정·신청·신청 내역 조회
outreach.html  찾아가는 인권특강 신청

[모든사람 이야기 (블로그)]
- blog/posts/번호-영문주소.md 에 글을 넣고 python3 blog/build.py 를 실행하면
  글 페이지, 목록, 첫 화면 최근 글, rss.xml, sitemap.xml 이 함께 만들어집니다.
- 그림은 blog/img/ 에 둡니다. blog/make_blog_images.py 는 대표 이미지 틀입니다.

[교육 카드뉴스]
- blog/tools/blur_faces.py 로 사진 속 교육생 얼굴을 가리고, blog/tools/cardnews.py 로 카드뉴스를 만듭니다.
- 이 저장소는 공개입니다. 얼굴을 가리지 않은 원본 사진과 개인정보는 넣지 마세요.
- 글 속 카드뉴스는 blog/cards.js 가 자동으로 넘깁니다. blog/tools/cardvideo.py 로 같은 카드를 영상(blog/video/)으로 만듭니다.
