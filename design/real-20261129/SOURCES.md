# 실제 화면 모음 출처 (2026-11-29)

원칙: 생성 그림을 새로 만들지 않았다. 모든 파일은 (1) 저장소 코드를 그대로 그린 것, (2) 실제 실행 화면, (3) 저장소에 이미 있던 실행 캡처 중 하나다.
저장소 코드는 고치지 않았다(세 저장소 모두 `git status` 깨끗). 최신본은 `git fetch` 뒤 `git archive origin/main` 으로 임시 폴더에 풀어서 썼다.

## 1. 제트한글 (jisoar-keyboard, main 7b471d0)

| 파일 | 크기 | 무엇 | 근거 |
|---|---|---|---|
| zet_kb_hangul_code-render.png | 1170x774 | 한글 화면(딩굴 배열 + 밀기 힌트, 아래 줄 123·지구본·ABC·스페이스·ㅋㅋㅋ·엔터) | 코드 기준 렌더 |
| zet_kb_english_code-render.png | 1170x774 | 영문 쿼티(아래·위 밀기 기호) | 코드 기준 렌더 |
| zet_kb_numbers_code-render.png | 1170x774 | 숫자 패드(좌·우·아래 밀기 기호) | 코드 기준 렌더 |

어떻게 만들었나
- 배열: `HangulCore/Sources/HangulCore/Layout.swift` 를 `tools/extract_layout.py` 가 정규식으로 읽어 `tools/layout.json` 으로 냄(손으로 옮겨 적지 않음). 결과를 docs/SPEC.md 3장 표와 한 줄씩 대조해 같음을 확인.
- 크기·모양: `Geometry.swift`(줄·키 너비 비율, inset), `KeyboardView.swift`(키 간격 3pt), `KeyCell.swift`(모서리 6, 글자 22/18/14pt, 힌트 11pt와 자리, 색 Palette), `KeyboardSettings.swift`(높이 기본 258pt).
- `tools/render.html` 이 그대로 배치하고 Playwright(크로미움)로 390x258pt, 3배율 캡처.

코드와 다를 수 있는 부분(근사값)
- 배경색 #d1d3d9: 코드는 시스템 키보드 배경(UIInputView .keyboard)을 쓰고 색 값이 없다. iOS 밝은 모드 근사값.
- 아이콘(지우기·엔터·지구본·톱니·시프트): SF Symbols 는 브라우저에서 못 써서 비슷한 선 그림으로 대신.
- 글꼴: iOS 시스템 글꼴 대신 윈도 맑은 고딕. ❤️ 는 윈도 이모지 모양.
- 화면 폭 390pt 는 가정(iPhone 15/16 폭). 실제 기기·시뮬레이터 캡처가 아니다(Windows 라 시뮬레이터 불가).

쓰지 않은 것
- `docs/ref/hangul.png, numpad.png, qwerty.png, symbols1.png, symbols2.png`: SPEC 에 "원본 캡처", "원작 캡처"로 적힌 **딩굴(남의 원본 앱) 화면**이다. hangul.png 를 열어 보니 다른 앱(Grok) 위에 뜬 원작 키보드 캡처. 우리 앱 화면이 아니고, SPEC 2장이 원작 이미지를 쓰지 않는다고 정해 두어 제외.
- 저장소 안에 우리 앱의 실제 실행 캡처는 없다(ui-tests 가지에도 png 는 위 ref 5장뿐). UI 시험(`docs/UI-TESTS.md` test30)이 맥 시뮬레이터에서 화면 캡처를 남길 수 있게 되어 있으니, 진짜 화면은 맥에서 받아야 한다.

## 2. 카드 헌터 (idle-game, origin/main 62cea63, 2026-11-23)

| 파일 | 크기 | 무엇 | 근거 |
|---|---|---|---|
| ch_godot_card-drop.png | 1200x675 | 시작 마을, 등급별 카드 5장이 바닥에 떨어지고 "[신화] 숲의 옛 주인 카드" 알림 | 실제 실행 캡처 |
| ch_godot_gear-cards.png | 1200x675 | 숲 입구, 장비 칸마다 몬스터 카드를 끼운 창(일곱 묶음 시험판), 몸 둘레 카드 | 실제 실행 캡처 |
| ch_godot_shop-gacha.png | 1200x675 | 마을 카드 상인, 골드 뽑기 창(일반 80%~전설 0.5%) | 실제 실행 캡처 |
| ch_old-web-preview_portrait-390x844.png | 1170x2532 | 옛 웹 미리보기(이끼 숲) 휴대폰 세로 | 실제 실행 캡처(폐기된 전제) |
| ch_old-web-preview_landscape-844x390.png | 1200x555 | 같은 페이지 휴대폰 가로 | 실제 실행 캡처(폐기된 전제) |

- Godot 캡처 3장: 원본은 `card-hunter/proto/shots/card_drop_tiers.png, cardmode7_gear.png, shop_gacha.png`(1600x900). 회색 상자 시제품(Godot 4.7, `card-hunter/proto/main.gd`)을 편집기로 띄워 찍은 화면이라고 proto/README.md 에 적혀 있다. 1200 폭으로 줄이기만 함. 이 PC 에 Godot 가 없어 내가 다시 실행하지는 않았다.
- 이것은 그림 없는 회색 상자 판이다(캐릭터 = 캡슐, 몬스터 = 상자). 게임 화면 "분위기"가 아니라 실제로 돌아가는 규칙·창을 보여 준다.
- 휴대폰 세로·가로: Godot 시제품은 PC 16:9 전용이고 웹판이 없어 휴대폰 크기로 띄울 수 없다. 유일한 웹 페이지 `card-hunter/preview/moss-forest.html`(11-16)을 로컬 서버로 띄워 390x844·844x390 으로 찍었다. 단 기획서 결정 기록 11-16 "바탕화면 띠가 아니라 전체화면 게임(맥 미리보기의 150px 띠 전제 폐기)"으로 **폐기된 전제의 화면**이다. 파일에 charset 표시가 없어 임시 사본 맨 앞에 `<meta charset="utf-8">` 만 넣었다(Artifact 로 올릴 때 붙는 것과 같음).

확정 시안 여부(문서 근거)
- `design/card-hunter-style/` A~E 와 `plan/page/img/*.jpg` 는 모두 Higgsfield 생성 그림이다(HANDOFF.md "시안 만드는 법": Seedream 4.5).
- 사용자가 고른 "확정 시안"은 없다. HANDOFF.md: "최신 방향 = E1~E3", 기획서 21~32행: 아트 방향은 "대표가 보낸 라그나로크 화면 기준"으로 글로 결정, "AI 시안은 분위기 확인용". D 는 대표가 "별로"라고 함. 가지 msi3/art-f 의 F1~H1(11-17)도 결정 기록에 채택 기록 없음.
- 그래서 생성 시안은 이 폴더에 넣지 않았다.

## 3. AI 사무실 (ai-office, origin/main 97ddf49, 화면 코드는 04426b1 2026-11-06)

| 파일 | 크기 | 무엇 | 근거 |
|---|---|---|---|
| ao_office_day_scene.png | 1200x475 | 낮(?h=14): 통창 밖 한강 영상 + 도트 실내 + 일하는 직원 MSI-1·MSI-3 이름표 | 실제 실행 화면, 데이터 비움 |
| ao_office_night_scene.png | 1200x475 | 같은 장면 밤(?h=22), 밤 영상과 실내 색조 | 실제 실행 화면, 데이터 비움 |

- `office/index.html` 을 로컬 서버(python -m http.server)로 띄워 크롬(H.264 영상 재생 때문에 Playwright 크로미움 대신 설치된 Chrome)으로 1920x1080 캡처, 위쪽 장면 부분(0~760px)만 잘라 1200 폭으로 줄임. 영상은 `live/*.mp4` 를 `office/media/` 에 복사(build_office.py 가 하는 것과 같음). `?h=` 는 페이지에 원래 있는 시간 고정 기능.
- **원본 데이터 그대로 찍은 화면은 쓰지 않음**: 페이지 안 office-data 에 회사 업무 제목(ICP, Spiral, FC 코드, Node-RED, EAM 등), 세션 대화 원문, 금액이 든 할 일이 들어 있다. 그래서 임시 사본에서 `tools/clean_office.py` 로 글(하는 일·말·할 일·작업판)을 비우고 이름·자리·상태만 남겨 찍었다. 지어 넣은 데이터는 없다. 아래 세 칸(직원·할 일·작업판)은 비어 보여서 잘라 냈다.
- 주의: 이 화면의 그림 재료는 생성물이다. 실내(px/room.webp)·직원 도트(px/s*.webp)는 Higgsfield 생성 그림을 오린 것이고, 창밖 한강은 Seedance 생성 영상이다(HANDOFF.md). 화면 자체는 실제 코드가 합성해 돌리는 실행 화면이지만, "생성 그림 금지" 기준을 재료까지 적용하면 이 두 장도 걸린다.
- 찍었지만 넣지 않은 것: `office/pixel.html`(코드로 그린 도트 사무실, 그보다 앞선 시안), `live/index.html`(창밖 영상만 나오는 시연 페이지).
- 못 찍은 것: 메모리 기록상 11-08 이후 실사용판은 claude.ai 비공개 Artifact(4층 빌딩 단면 + 대화창, v41까지)이고 원본 소스가 이 PC 저장소에 없다. 실데이터가 들어 있을 가능성이 커서 열지 않았다.

## tools/
다시 만들 때 쓰는 파일(임시 폴더에서 옮겨 둠): extract_layout.py, render.html, layout.json, shoot_kb.py(키보드), clean_office.py, shoot_web.py(웹 캡처, 임시 폴더 구조 기준이라 경로는 고쳐 써야 함).
