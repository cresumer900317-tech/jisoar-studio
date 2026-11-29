# 3판 시안 공통 작업서

문구: ../design/rebuild-20261129/COPY.md 그대로(바꾸지 말 것). 계획·컨셉: ../design/rebuild-20261129/ 의 PLAN.md, *_c.md.
이미지(v3/img/, 모두 실제 자료 — 새로 그리거나 생성하지 말 것):
- zet-hangul.jpg / zet-english.jpg / zet-numbers.jpg (1170x774, 키보드 코드 Layout.swift 배열 그대로 그린 화면 → 캡션에 "코드 기준 화면, 실제 폰 캡처는 곧")
- card-card-drop.jpg / card-gear-cards.jpg / card-shop-gacha.jpg (1200x675, Godot 시제품 실제 실행 화면, 그림 입히기 전 회색 상자 판 → 캡션 "그림 입히기 전, 규칙부터 맞추는 중")
- office-day.jpg / office-night.jpg (1200x475, AI 사무실 11월 초 화면)
- gosranhi-site.jpg (900x1125, gosranhi.com 첫 화면)
- cats.jpg (520x507, 고양이 실제 사진)
- night-window.mp4 + night-window.jpg (960x540, 밤 작업대 분위기 루프 6초 — 영상은 이것 하나뿐)
- 시험장 신호 탐지기는 이미지 없음 → 목록 한 줄로만.

공통 규칙:
- 밝은 바탕(종이 톤 #f7f5f0 안팎), 글자 #16181c, 보조 #5d6470, 선 #e3e0d8, 강조색 하나(#174eca 파랑). 둥근 카드 나열·알약 칩·그라데이션 글자·글로우·유리 효과·그림자 장식 금지. 모서리 0~2px.
- 글을 사진·영상 위에 얹지 않는다. Pretendard Variable(CDN: https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css).
- 휴대폰(390px)과 PC(1440px)를 따로 설계. PC를 휴대폰 기둥으로 두지 말 것.
- 첫 스크롤 안에: 정체 한 문장 + 스레드 버튼 + 작품 5개 목록(이름·상태)이 휴대폰에서도 보이게(영상 창이 목록을 밀어내면 영상을 목록 아래로).
- 캡처: 기기 틀 없음, 1px 선, 높이 맞춰 정렬, 캡처 아래 한 줄 캡션.
- 영상: 보일 때만 무음 재생, prefers-reduced-motion·saveData면 사진만, 끄기 버튼.
- 링크: 스레드 https://www.threads.com/@jisoar.studio , 인스타 https://www.instagram.com/jisoar.studio/ , 고스란히 https://gosranhi.com/ , jisoar.com
- 한 파일(HTML+CSS+JS 인라인), 상대경로 img/...

시안별:
- A (Gemini 안): PC 왼쪽 38% 고정(소개·영상·빠른 목차·팔로우) / 오른쪽 62% 스크롤에 작품 5개를 펼친 밀착지(contact sheet). 폰: 소개→팔로우→목록→작품별 캡처 가로 스크롤 띠.
- B (Codex 안): PC 3단 — 소개 280 / 목록 360 / 고른 작품의 캡처·기록 560, 목록에서 고르면 오른쪽이 바뀜(첫 선택 = 제트한글). 폰: 목록 줄을 누르면 그 아래 펼침. 각 작품에 '지금 결과 / 다음 확인' 한 문장씩.
- C (Claude 안): 작품마다 화면 너비 전체 가로 띠(필름처럼 캡처가 옆으로 이어짐), 위에 큰 번호·이름·상태 한 줄. PC는 넓은 띠에 캡처 3장이 한 번에, 폰은 가로로 넘김. 맨 위는 정체+팔로우+목록 색인, 밤 창문 영상은 색인 옆(PC)·아래(폰).
