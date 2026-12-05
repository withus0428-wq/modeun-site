/* 2027 교육과정 (카탈로그 기준) — 과정 추가·수정은 여기서 */
var CATALOG = [
  { id: 'part1', no: 'PART 01', title: "법정·지침 교육", tone: 'blue', courses: [
    ["A-01", "장기요양기관 급여제공지침 교육", "4시간"],
    ["A-02", "법정의무교육 통합 이수", "과정별"]] },
  { id: 'part2', no: 'PART 02', title: "노인 인권과 존엄", tone: 'orange', courses: [
    ["B-01", "휴머니튜드 케어", "3시간"],
    ["B-02", "'아보하'와 하루 일과표 속 선택", "3시간"],
    ["B-03", "어르신의 \"싫어요\"를 듣는 법", "3시간"],
    ["B-04", "몸을 만지는 돌봄, 허락을 구하는 습관", "3시간"],
    ["B-05", "말 한마디의 인권", "3시간"],
    ["B-06", "기록이 곧 인권이다", "3시간"],
    ["B-07", "같이 사는 방, 다른 사람들", "3시간"],
    ["B-08", "어르신의 사랑과 성, 어디까지 존중할까", "3시간"],
    ["B-09", "처음 온 날, 어르신의 적응", "3시간"],
    ["B-10", "야간 근무자의 인권 돌봄", "3시간"],
    ["B-11", "마지막까지 존엄하게", "3시간"],
    ["B-12", "나의 목소리, 나 사용 설명법", "4시간"],
    ["B-13", "노인인권 서포터즈", "3시간"],
    ["B-14", "가족이 알아야 할 요양원 인권", "3시간"]] },
  { id: 'part3', no: 'PART 03', title: "장애인 인권과 지원", tone: 'green', courses: [
    ["C-01", "도전적 행동, 또 다른 이름", "3시간"],
    ["C-02", "쉬운 설명은 배려가 아니라 권리", "3시간"],
    ["C-03", "알지 못해 상처주지 않도록", "3시간"],
    ["C-04", "좋은 돌봄", "3시간"],
    ["C-05", "보완대체의사소통(AAC) 사용의 실제", "4시간"],
    ["C-06", "사고는 놓치는 순간 시작된다", "3시간"],
    ["C-07", "장애인을 위한 재난안전교육", "3시간"]] },
  { id: 'part4', no: 'PART 04', title: "돌봄 실무 기본", tone: 'red', courses: [
    ["D-01", "잘 알면 더 잘 돌볼 수 있다", "4시간"],
    ["D-02", "한 숟가락의 안전, 식사 돌봄", "3시간"],
    ["D-03", "기저귀보다 화장실, 배변 돌봄", "3시간"],
    ["D-04", "넘어지지 않는 하루, 낙상 예방", "3시간"],
    ["D-05", "욕창, 2시간의 약속", "3시간"],
    ["D-06", "편안한 목욕, 안전한 목욕", "3시간"],
    ["D-07", "누워 계셔도 굳지 않게, 관절구축 예방", "3시간"],
    ["D-08", "내 몸부터 지키는 돌봄", "3시간"],
    ["D-09", "일상이 재활이다", "4시간"],
    ["D-10", "함께 걷는 힘!", "4시간"]] },
  { id: 'part5', no: 'PART 05', title: "돌봄 실무 심화", tone: 'blue', courses: [
    ["E-01", "삼킴 장애 어르신 맞춤 식사 관리", "3시간"],
    ["E-02", "배설 패턴 분석과 맞춤 배변 계획", "3시간"],
    ["E-03", "목욕 거부 어르신 사례 분석과 대안 목욕", "3시간"],
    ["E-04", "구축 단계별 자세 유지와 관절운동 계획", "3시간"],
    ["E-05", "기능상태별 재활훈련과 개인별 재활 계획", "4시간"],
    ["E-06", "치매 행동심리증상 사례회의", "3시간"],
    ["E-07", "응급상황 판단과 보고 체계 훈련", "3시간"],
    ["E-08", "투약 관찰과 부작용 알아차리기", "3시간"],
    ["E-09", "통증을 말하지 못하는 어르신의 통증 평가", "3시간"],
    ["E-10", "탈수와 영양 위험 조기 발견", "3시간"],
    ["E-11", "인수인계가 돌봄의 질이다", "3시간"],
    ["E-12", "사례관리를 통한 서비스 디자인", "4시간"]] },
  { id: 'part6', no: 'PART 06', title: "소통·공감·고객서비스", tone: 'orange', courses: [
    ["F-01", "MOT 접점(현장의 순간)", "3시간"],
    ["F-02", "MBTI 활용 당사자 공감소통", "4시간"],
    ["F-03", "대화로 푸는 갈등, 미소로 만드는 관계", "3시간"],
    ["F-04", "비폭력대화를 통한 공감소통", "4시간"],
    ["F-05", "노인의 심리 이해", "3시간"],
    ["F-06", "마음을 여는 대화, 어르신 소통법", "4시간"],
    ["F-07", "고객이 원하는 소통은 무엇인가?", "4시간"],
    ["F-08", "서비스 마인드, 돌봄은 관계다", "3시간"],
    ["F-09", "보호자와 함께 가는 소통", "4시간"],
    ["F-10", "민원을 기회로", "4시간"],
    ["F-11", "전화 한 통, 문자 한 줄의 CS", "3시간"],
    ["F-12", "첫인상이 신뢰다, 이미지 메이킹", "3시간"],
    ["F-13", "특정 종사자만 찾으시는 어르신 응대", "4시간"]] },
  { id: 'part7', no: 'PART 07', title: "조직문화·리더십", tone: 'green', courses: [
    ["G-01", "나는 돌봄 전문가다", "3시간"],
    ["G-02", "모두가 같은 방향으로", "4시간"],
    ["G-03", "通하는 우리 조직문화 만들기", "4시간"],
    ["G-04", "조직문화가 경쟁력이다", "4시간"],
    ["G-05", "함께 일하는 힘", "3시간"],
    ["G-06", "건강한 일터, 존중하는 직장 문화", "3시간"],
    ["G-07", "말이 통하는 기관", "3시간"],
    ["G-08", "세대를 잇는 일터", "3시간"],
    ["G-09", "돌봄의 품격, 윤리적 딜레마 함께 풀기", "3시간"],
    ["G-10", "어르신 입장이 되어 보는 체험 교육", "3시간"],
    ["G-11", "평가를 넘어서, 품질을 일상으로", "3시간"],
    ["G-12", "신입이 남는 기관, 선배의 멘토링", "3시간"]] },
  { id: 'part8', no: 'PART 08', title: "브랜드·홍보·디지털", tone: 'red', courses: [
    ["H-01", "브랜딩 스토리텔링", "3시간"],
    ["H-02", "Brand Power!!", "4시간"],
    ["H-03", "차별화된 돌봄서비스 전략", "3시간"],
    ["H-04", "공감 홍보 콘텐츠 만들기", "4시간"],
    ["H-05", "생성형 AI(ChatGPT) 업무 활용", "4시간"]] },
  { id: 'part9', no: 'PART 09', title: "프로그램 활성화", tone: 'blue', courses: [
    ["I-01", "미술심리치료 지도자 과정", "4시간"],
    ["I-02", "웃음치료 지도자 과정", "4시간"],
    ["I-03", "레크리에이션 지도자 과정", "4시간"],
    ["I-04", "어르신의 하루에 의미 더하기", "4시간"],
    ["I-05", "노인맞춤돌봄 레시피 52주", "3시간"]] },
  { id: 'part10', no: 'PART 10', title: "종사자 회복·자기돌봄", tone: 'orange', courses: [
    ["J-01", "종사자도 인권이 있다", "3시간"],
    ["J-02", "나를 돌봐야 남도 돌본다", "3시간"],
    ["J-03", "따뜻한 이별, 남겨진 마음", "3시간"],
    ["J-04", "종사자 힐링캠프", "4시간"]] }
];

(function () {
  var chips = document.getElementById('partChips');
  var box = document.getElementById('catalog');
  if (!box) return;
  var flat = [];
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  CATALOG.forEach(function (p) {
    chips.insertAdjacentHTML('beforeend', '<a class="chip t-' + p.tone + '" href="#' + p.id + '">' + esc(p.title) + ' ' + p.courses.length + '</a>');
    var cards = p.courses.map(function (c) {
      flat.push({ code: c[0], title: c[1], hours: c[2], part: p.title });
      return '<button type="button" class="course" data-code="' + c[0] + '">' +
        '<span class="top"><span class="code">' + c[0] + '</span><span class="hrs">' + esc(c[2]) + '</span></span>' +
        '<strong>' + esc(c[1]) + '</strong><span class="more">내용 보기 →</span></button>';
    }).join('');
    box.insertAdjacentHTML('beforeend',
      '<div class="part t-' + p.tone + '" id="' + p.id + '"><div class="part-head"><span class="no">' + p.no + '</span><h3>' + esc(p.title) +
      '</h3><span class="cnt">' + p.courses.length + '개 과정</span></div><div class="grid g-auto-260">' + cards + '</div></div>');
  });

  var dlg = document.getElementById('courseDlg');
  var idx = 0;
  function render() {
    var c = flat[idx];
    dlg.querySelector('.meta').textContent = c.code + ' · ' + c.part + ' · ' + c.hours;
    dlg.querySelector('strong').textContent = c.title;
    var img = dlg.querySelector('img');
    img.src = 'img/courses/' + c.code + '.jpg';
    img.alt = c.code + ' ' + c.title + ' 과정 소개 (추천 대상, 교육 목표, 모듈 구성)';
    dlg.querySelector('.dlg-body').scrollTop = 0;
    var sel = document.getElementById('f-course');
    if (sel) sel.dataset.pending = c.code + ' ' + c.title;
  }
  box.addEventListener('click', function (e) {
    var b = e.target.closest('.course'); if (!b) return;
    for (var i = 0; i < flat.length; i++) if (flat[i].code === b.dataset.code) idx = i;
    render(); dlg.showModal();
  });
  dlg.querySelector('[data-close]').addEventListener('click', function () { dlg.close(); });
  dlg.querySelector('[data-prev]').addEventListener('click', function () { idx = (idx - 1 + flat.length) % flat.length; render(); });
  dlg.querySelector('[data-next]').addEventListener('click', function () { idx = (idx + 1) % flat.length; render(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.querySelector('[data-ask]').addEventListener('click', function () {
    var c = flat[idx];
    var ta = document.getElementById('f-memo');
    if (ta && ta.value.indexOf(c.code) < 0) ta.value = (ta.value ? ta.value + '\n' : '') + '관심 과정: ' + c.code + ' ' + c.title;
    dlg.close();
  });

  // 상담 폼의 과정 선택 목록
  var sel = document.getElementById('f-course');
  if (sel) CATALOG.forEach(function (p) {
    var g = document.createElement('optgroup'); g.label = p.title;
    p.courses.forEach(function (c) { var o = document.createElement('option'); o.textContent = c[0] + ' ' + c[1]; g.appendChild(o); });
    sel.appendChild(g);
  });
})();
