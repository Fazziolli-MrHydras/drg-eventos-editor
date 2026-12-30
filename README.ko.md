[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | **한국어** | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — Deep Rock Galactic 세이브 편집기

실행하면 편집기가 언어(13개 언어)를 선택하라고 묻고, 선택한 언어로 전체 인터페이스를 엽니다. 마지막 선택은 기억되어 시작 화면에서 강조 표시됩니다. `--lang <코드>`를 사용하면 선택 화면을 건너뛸 수 있습니다.

**Deep Rock Galactic**(Steam/Windows)용 무료 오픈 소스 세이브 편집기로,
이벤트 코스메틱, 페인트잡, 아머를 해제하고 지난 시즌의 Performance Pass를
완료합니다 — 펼칠 수 있는 작은 탭에서 **아이템을 하나씩 선택**하는 방식이며,
프로그램 자체 외에는 아무것도 설치할 필요가 없습니다.

> **팬 프로젝트로, Ghost Ship Games나 Coffee Stain Publishing과는 제휴 관계가
> 없습니다.** Deep Rock Galactic은 각 소유자의 상표입니다. 사용에 따른 책임은
> 본인에게 있습니다: 세이브 편집은 예상치 못한 결과를 초래할 수 있으므로,
> 편집기는 저장하기 전에 자동으로 백업합니다
> ([세이브 안전](#세이브-안전) 참조).

![Passe de Temporada 탭](docs/preview-passe.png)

## 무엇을 하나요

- 펼칠 수 있는 11개 탭에 **187개 아이템**, 각 아이템마다 체크박스가 있어
  하나씩 선택할 수 있습니다(이름 검색, 바로가기용 "Selecionar todos"(모두 선택)와
  "Limpar"(지우기) 포함):
  - **이벤트 코스메틱** — 매년 돌아오는 것과 다시는 돌아오지 않는 것:
    - Aniversário(기념일, 9개, 돌아오지 않음), Eventos Steam(Steam 이벤트, 3개,
      돌아오지 않음), Operation ROGUE CORE(1개, Reclaimer 곡괭이, 돌아오지 않음)
    - Halloween(11개), Yuletide/Natal(17개), Festival Lunar(6개),
      The Great Egg Hunt(7개), Space Beach Party(6개),
      Oktoberfest/Rocktoberfest(8개)
  - **Pinturas de Armadura (102)** — Natal/Yuletide 페인트잡과 Lederhosen을
    포함해 게임 내 모든 아머 페인트잡.
  - **Armaduras (17개 세트)** — 4개 클래스의 아머 프레임워크: MK1–MK6,
    Scale Brigade, DLC 세트, Hospital Gown. 이벤트 탭에 이미 있는 Yuletide Elf와
    Lederhosen을 더하면 총 **19개 세트가 매핑**되어 있습니다.
- **Passe de Temporada (Performance Pass + Scrip)** — 각 시즌(1~7)의 레벨,
  Scrip, 수령한 보상을 세이브에서 읽어 표시하고, 선택한 시즌을 레벨 100까지
  완료하며 Scrip을 지정한 값으로 남겨 둡니다(기본값 100, Cosmetic Tree 전체를
  커버합니다). 늘리기만 합니다: 아무것도 제거되거나 줄어들지 않으며, 현재
  시즌은 기본적으로 선택 해제되어 있습니다.
- **세이브 내 각 아이템의 상태**: ✔ **Possui**(보유, 녹색, 잠김),
  ◐ **Parcial**(부분 보유, 주황색 — 일부 클래스에만 있는 세트; 선택하면
  부족한 클래스가 채워짐), ✘ **Não possui**(미보유, 빨간색, 선택 가능).
  각 탭에는 "possui 13 de 102"(102개 중 13개 보유)처럼 현재 보유 개수가
  표시됩니다.
- 저장할 때마다 세이브 옆에 날짜와 시간이 포함된 **자동 백업**을 만들고,
  부족한 것만 추가하는 방식으로 기록합니다: 아이템 선택을 해제해도 아무것도
  제거되지 않으며, 다시 적용해도 중복되지 않습니다.

![Armaduras 탭](docs/preview-armaduras.png)

아이템별 전체 목록(출처와 GUID 포함)은 [`CATALOGO.md`](CATALOGO.md)에 있고,
프로그램이 사용하는 데이터는 [`catalogo_eventos.json`](catalogo_eventos.json)에
있습니다.

## 사용 방법 (Release의 EXE — 권장)

1. 이 저장소의 [Releases](../../releases) 페이지에서
   **`DRG-Eventos-Editor.exe`**를 다운로드해 더블 클릭하세요. Python이나 그
   외의 것은 설치할 필요가 없습니다; 의존성이 없는 단일 프로그램입니다.
2. EXE에는 디지털 서명이 없으므로 Windows SmartScreen이 파란색 경고
   ("Windows에서 PC를 보호했습니다")를 표시할 수 있습니다. **추가 정보**를
   클릭한 뒤 **실행**을 클릭하세요. 일부 백신도 PyInstaller로 패키징된
   프로그램을 의심합니다; 차단되면 해당 백신의 격리 목록에서 파일을
   허용하세요.
3. **Abrir _Player.sav…**(_Player.sav 열기…)를 클릭하고 세이브를 선택하세요.
   세이브는 `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`에
   있습니다(`<본인의 SteamID>_Player.sav` 파일).
4. 작은 탭을 펼치고 원하는 아이템(및/또는 시즌)을 선택한 뒤, **게임을
   종료하고** 오른쪽 아래 모서리의 **SALVAR — Liberar selecionados**
   (저장 — 선택 항목 해제)를 클릭하세요(Ctrl+S로도 저장됩니다).
5. 게임을 열고 각 드워프의 옷장(Wardrobe)에서 확인하세요. Bosco 아이템
   (Yuletide Special)은 Bosco 화면에, 곡괭이는 곡괭이 화면에 나타납니다.

## Passe de Temporada: 보상은 게임에서 직접 수령

편집기에서 시즌을 완료하면 패스가 레벨 100으로 올라가고 Scrip이 조정되지만,
**보상은 게임 안에서 수령**합니다. 일반 패스와 동일합니다:

1. Space Rig에서 **Season Terminal**을 여세요.
2. **Season Selection**에서 해당 시즌을 활성화하세요.
3. 패스 보상을 수령하고 **Cosmetic Tree**에서 Scrip을 사용해 그 시즌 전용
   커스터마이징을 그 안에서 하나씩 선택해 받으세요.
4. 시즌마다 반복하고, 끝나면 현재 시즌으로 돌아가세요.

편집기에 어떤 시즌이 "ative 1x no jogo antes"(게임에서 먼저 한 번 활성화하세요)로
표시되면, 그 시즌은 아직 세이브에 존재하지 않는 것입니다: 터미널에서 한 번
활성화하고, 게임을 종료한 뒤, 편집기에서 세이브를 다시 여세요.

**첫 테스트 팁:** 시즌 하나만(또는 아이템 몇 개만) 완료하고, 게임에 들어가
전부 수령했는지 확인한 뒤 나머지를 해제하세요.

## 소스 코드에서 실행

**Python 3**이 필요합니다(https://www.python.org/downloads/ — Windows에서는
설치 시 "Add python.exe to PATH"를 선택하세요). 편집기는 **표준 라이브러리만**
사용합니다(tkinter 포함): 설치할 의존성이 없습니다.

- Windows에서는 **`ABRIR_EDITOR.bat`**를 더블 클릭하거나 다음을 실행하세요:

  ```
  py -3 editor_eventos.py
  ```

- 명령줄 사용(선택 사항):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## EXE 컴파일

Python 3과 PyInstaller가 설치된 상태(`pip install pyinstaller`)에서 프로젝트
폴더에서 다음을 실행하세요:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

`--add-data`는 카탈로그를 실행 파일에 내장합니다: 고정(frozen) 상태로 실행될
때 프로그램은 모듈 자체 옆(PyInstaller의 임시 폴더)에서
`catalogo_eventos.json`을 찾으므로, EXE는 옆에 JSON 없이도 단독으로
작동합니다. 결과물은 `dist\DRG-Eventos-Editor.exe`에 있습니다.

## 세이브 안전

- 저장하기 전에 편집기는 **세이브와 같은 폴더**에
  `<본인의 SteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav`라는 이름으로
  **자동 백업**을 만듭니다. 저장할 때마다 새 백업이 생성되며, 이전 백업은
  지워지지 않습니다. 복원하려면: 게임을 종료하고, 현재 세이브를 삭제(또는
  이름 변경)한 뒤, 백업의 이름을 다시 `<본인의 SteamID>_Player.sav`로
  바꾸세요.
- 편집기에서 저장하기 전에 **게임을 종료하세요**.
- 게임을 열 때 Steam Cloud가 어느 파일을 유지할지 물으면 **로컬** 파일을
  선택하세요(편집된 파일입니다).
- 첫 테스트는 아이템 몇 개로 하고, 나머지를 해제하기 전에 게임에서
  확인하세요.

## 솔직한 주의 사항과 제한

- **유료 DLC 아이템**(페인트잡과 아머)은 목록에 표시되어 있습니다: 편집기는
  세이브에 잠금 해제를 기록하지만, 게임은 아이템이 나타나고 장착되려면
  Steam에서 DLC를 구매한 상태일 것을 요구할 수 있습니다 — DLC가 없으면
  나타나지 않을 수 있습니다. StreamSuit 5000은 콘텐츠 파트너용(일반적으로
  판매되지 않음)이고 Hospital Gown은 의무실 내부용이라, 정상적으로 장착되지
  않을 수 있습니다.
- **Yuletide Elf** 페인트잡은 요정 의상의 기본 재질이며 일반 게임의 페인트잡
  목록에 나타나지 않습니다(의상은 모드 없이는 칠할 수 없습니다); 다음 모드가
  있을 때만 나타납니다:
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover).
- **보류 중이며, 어떤 공개 출처에서도 GUID가 확인되지 않아 목록에서 제외된
  항목**: **Lifejacket** 아머(Space Beach Party 2023 — Fandom 위키만
  프리뷰 없이 언급하고, 공식 이벤트 공지는 모자만 언급하며, 게임 파일
  추출물에는 해당 아이템이 없어, 출시되지 않은 에셋일 가능성이 큼)와 DLC
  **Rocked and Loaded** 페인트잡. 추측한 코드는 넣지 않습니다: 잘못된 GUID는
  게임이 무시하거나 아이템을 나열하는 화면을 망가뜨릴 수 있습니다.
- 편집기는 실제 세이브 사본으로 테스트했습니다(아무것도 선택하지 않음 =
  파일 동일; 아이템 하나; 여러 개; 전체 카탈로그 재읽기; 중복 없이 재적용).
  EXE도 사본을 열고 저장하는 방식으로 테스트했습니다. 그래도 **백업을
  사용하세요**: 그러라고 있는 것입니다.

## GUID 출처 크레딧

아이템 GUID는 게임 파일에서 추출한 데이터에서 왔으며, 두 출처를 교차
검증하고 실제 테스트 세이브와 대조해 확인했습니다(GUID의 hex가 세이브의
원시 바이트와 일치합니다):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, 게임의 쿠킹된 UE4.27 에셋에서 추출.
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`, 게임 파일에서
  추출(버전 1.40).

이 데이터베이스의 저자들과 DRG 모딩 커뮤니티에 감사드립니다.

## 라이선스

[MIT](LICENSE) — 저작권 고지를 유지하는 한 자유롭게 사용, 수정, 공유하세요.

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
