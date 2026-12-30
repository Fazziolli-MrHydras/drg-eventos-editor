[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | **日本語** | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — Deep Rock Galactic セーブエディター

起動すると、エディターは言語の選択（13言語）を求め、選択した言語でインターフェース全体を開きます。前回の選択は記憶され、開始画面で強調表示されます。`--lang <コード>` を使うと選択画面をスキップできます。

**Deep Rock Galactic**（Steam/Windows）向けの無料・オープンソースの
セーブエディターです。イベントコスメティック、アーマーペイント
ジョブ、アーマーを解放し、過去シーズンの Performance Pass を
完了できます。展開式のタブで**アイテムを1つずつ選んで**操作でき、
プログラム本体以外にインストールするものはありません。

> **ファンプロジェクトであり、Ghost Ship Games や Coffee Stain
> Publishing とは一切関係ありません。** Deep Rock Galactic は
> それぞれの所有者の商標です。利用は自己責任でお願いします。
> セーブの編集には予期しない結果が生じる可能性があるため、
> エディターは書き込み前に自動でバックアップを作成します
> （[セーブデータの安全](#セーブデータの安全)を参照）。

![「Passe de Temporada」タブ](docs/preview-passe.png)

## できること

- 展開式の11タブに **187アイテム**。各アイテムにチェックボックスが
  あり、1つずつ選べます（名前検索、「Selecionar todos」
  （すべて選択）と「Limpar」（クリア）のショートカット付き）：
  - **イベントコスメティック** — 毎年復活するものと、二度と
    復活しないもの：
    - Aniversário（周年、9、二度と復活しない）、Eventos Steam
      （Steamイベント、3、二度と復活しない）、Operation ROGUE CORE
      （1、つるはし Reclaimer、二度と復活しない）
    - Halloween（11）、Yuletide/Natal（Yuletide/クリスマス、17）、
      Festival Lunar（旧正月、6）、The Great Egg Hunt（7）、
      Space Beach Party（6）、Oktoberfest/Rocktoberfest（8）
  - **Pinturas de Armadura（アーマーペイントジョブ、102）** —
    Yuletide/クリスマスのものや Lederhosen を含む、ゲーム内の
    すべてのアーマーペイントジョブ。
  - **Armaduras（アーマー、17セット）** — 4クラス分のアーマー
    フレームワーク：MK1–MK6、Scale Brigade、DLCセット、
    Hospital Gown。イベントタブにすでにある Yuletide Elf と
    Lederhosen を合わせると、合計 **19セット**がマッピングされて
    います。
- **Passe de Temporada（シーズンパス、Performance Pass + Scrip）**
  — 各シーズン（1〜7）のレベル、Scrip、受け取り済み報酬を
  セーブから読み取って表示するタブ。チェックしたシーズンを
  レベル100まで完了させ、Scrip を指定した値にします
  （デフォルトは100で、Cosmetic Tree 全体をまかなえます）。
  増やすだけです：何も削除・減少されず、現在のシーズンは
  最初からチェックが外れています。
- **セーブ内の各アイテムの状態**：✔ **Possui**（所有済み、緑、
  ロック）、◐ **Parcial**（部分的、オレンジ — 一部のクラスでしか
  持っていないセット。チェックすると不足分が補完されます）、
  ✘ **Não possui**（未所有、赤、チェック可能）。各タブには
  「possui 13 de 102」のように、すでに持っている数が表示されます。
- 書き込み前に、セーブの隣に日時付きの**自動バックアップ**を
  作成します。書き込みは不足分を追加するだけです：アイテムの
  チェックを外しても何も削除されず、再適用しても重複しません。

![「Armaduras」タブ](docs/preview-armaduras.png)

アイテムごとの完全なリスト（入手元とGUID付き）は
[`CATALOGO.md`](CATALOGO.md) にあります。プログラムが使うデータは
[`catalogo_eventos.json`](catalogo_eventos.json) にあります。

## 使い方（Release の EXE — 推奨）

1. このリポジトリの [Releases](../../releases) ページから
   **`DRG-Eventos-Editor.exe`** をダウンロードし、ダブルクリック
   します。Python もその他のものもインストール不要です。
   依存関係のない単一プログラムです。
2. EXE にはデジタル署名がないため、Windows SmartScreen が青い警告
   （「O Windows protegeu o seu PC」＝「WindowsによってPCが
   保護されました」）を表示する場合があります。
   **Mais informações**（詳細情報）をクリックし、次に
   **Executar assim mesmo**（実行）をクリックしてください。
   PyInstaller でパッケージ化されたプログラムを不審に思う
   アンチウイルスソフトもあります。ブロックされた場合は、
   その隔離フォルダーからファイルを許可してください。
3. **Abrir _Player.sav…**（_Player.sav を開く…）をクリックし、
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`
   にあるセーブ（`<seuSteamID>_Player.sav` ファイル）を選びます。
4. タブを展開し、欲しいアイテム（および／またはシーズン）に
   チェックを入れ、**ゲームを終了して**から、右下の
   **SALVAR — Liberar selecionados**（保存 — 選択したものを解放）
   をクリックします（Ctrl+S でも保存できます）。
5. ゲームを開き、各ドワーフの Wardrobe（ワードローブ）で確認して
   ください。Bosco のアイテム（Yuletide Special）は Bosco の画面に、
   つるはしはつるはしの画面に表示されます。

## Passe de Temporada：受け取りはゲーム内で手動

エディターでシーズンを完了させるとパスはレベル100になり Scrip が
調整されますが、**報酬の受け取りは通常のパスと同じくゲーム内**で
行います：

1. Space Rig の **Season Terminal** を開きます。
2. **Season Selection** でシーズンを有効化します。
3. パスの報酬を受け取り、**Cosmetic Tree** で Scrip を使って
   そのシーズン限定のカスタマイズを、その場で1つずつ選んで
   入手します。
4. シーズンごとに繰り返し、最後に現在のシーズンに戻ります。

エディターでシーズンが「ative 1x no jogo antes」（先にゲーム内で
1回有効化してください）と表示される場合、そのシーズンはまだ
セーブに存在しません：ターミナルで一度有効化し、ゲームを終了して、
エディターでセーブを開き直してください。

**最初のテストのコツ：** まずは1シーズンだけ（または少数の
アイテムだけ）を完了させ、ゲームに入ってすべて受け取れたことを
確認してから、残りを解放してください。

## ソースコードから実行する

**Python 3** が必要です（https://www.python.org/downloads/ —
Windows ではインストール時に「Add python.exe to PATH」にチェックを
入れてください）。エディターは**標準ライブラリのみ**
（tkinter を含む）を使うため、インストールする依存関係は
ありません。

- Windows では **`ABRIR_EDITOR.bat`** をダブルクリックするか、
  次を実行します：

  ```
  py -3 editor_eventos.py
  ```

- コマンドラインでの使用（任意）：

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## EXE をビルドする

Python 3 と PyInstaller がインストールされている状態で
（`pip install pyinstaller`）、プロジェクトフォルダーで：

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

`--add-data` はカタログを実行ファイルに埋め込みます：凍結状態で
実行すると、プログラムはモジュール自体の隣（PyInstaller の
一時フォルダー）にある `catalogo_eventos.json` を見つけるため、
EXE は横に JSON がなくても単独で動作します。結果は
`dist\DRG-Eventos-Editor.exe` に出力されます。

## セーブデータの安全

- 書き込み前に、エディターは**セーブと同じフォルダー**に
  `<seuSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav` という名前の
  **自動バックアップ**を作成します。保存のたびに新しいバックアップが
  作成され、古いものは削除されません。復元するには：ゲームを終了し、
  現在のセーブを削除（またはリネーム）して、バックアップの名前を
  `<seuSteamID>_Player.sav` に戻します。
- エディターで保存する前に**ゲームを終了**してください。
- ゲームを開くときに Steam Cloud がどちらのファイルを保持するか
  聞いてきたら、**ローカル**（編集済みの方）を選んでください。
- 最初のテストは少数のアイテムで行い、残りを解放する前に
  ゲーム内で確認してください。

## 注意事項と正直な制限

- **有料DLCアイテム**（ペイントジョブとアーマー）はリストに
  ラベルが付いています：エディターはセーブに解放情報を書き込み
  ますが、アイテムを表示・装備するには Steam で購入した DLC が
  必要な場合があります — DLC がなければ表示されないことが
  あります。StreamSuit 5000 はコンテンツパートナー向け
  （通常販売されていません）で、Hospital Gown は医務室内部の
  もののため、通常通り装備できない場合があります。
- **Yuletide Elf** ペイントジョブはエルフ衣装のデフォルト素材で、
  通常のゲームのペイントジョブ一覧には表示されません
  （衣装は MOD なしでは塗装できません）。表示されるのは
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover)
  MOD を使った場合のみです。
- **保留中、検証済みGUIDがどの公開情報源にもないためリスト外**：
  アーマー **Lifejacket**（Space Beach Party 2023 — Fandom wiki
  だけが言及し、プレビューもありません。イベントの公式発表は
  帽子にしか触れておらず、ゲームファイルの抽出データにも
  アイテムがないため、おそらく未リリースのアセットです）と、
  DLC **Rocked and Loaded** のペイントジョブ。当てずっぽうの
  コードは入れません：間違った GUID はゲームに無視されるか、
  アイテムを一覧表示する画面を壊す可能性があります。
- エディターは実際のセーブのコピーでテスト済みです
  （何も選択しない＝ファイルが同一、1アイテム、複数アイテム、
  カタログ全体を再読み込み、再適用しても重複しない）。EXE も
  コピーを開いて保存するテスト済みです。それでも**バックアップを
  使ってください**：そのために存在します。

## GUID情報源のクレジット

アイテムのGUIDは、ゲームファイルから抽出されたデータに由来し、
2つの情報源で照合され、実際のテスト用セーブで検証されています
（GUIDの16進数がセーブ内の生バイトと一致します）：

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`、ゲームのクック済み UE4.27 アセットから抽出。
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`、
  ゲームファイルから抽出（バージョン1.40）。

これらのデータベースの作者と DRG のモッディングコミュニティに
感謝します。

## ライセンス

[MIT](LICENSE) — 著作権表示を保持すれば、自由に使用・改変・
共有できます。

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
