[Português](README.md) | **English** | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — Deep Rock Galactic save editor

On startup, the editor asks you to choose a language (13 languages) and opens the whole interface in the chosen language; your last choice is remembered and highlighted on the start screen. Use `--lang <code>` to skip the selection screen.

A free, open-source save editor for **Deep Rock Galactic**
(Steam/Windows) that unlocks event cosmetics, paintjobs and armor
frameworks and completes the Performance Pass from past seasons —
**picking item by item**, in expandable tabs, with nothing to install
besides the program itself.

> **Fan project, not affiliated with Ghost Ship Games or Coffee
> Stain Publishing.** Deep Rock Galactic is a trademark of its
> respective owners. Use at your own risk: editing a save can have
> unforeseen consequences, which is why the editor makes an automatic
> backup before writing (see [Save safety](#save-safety)).

![Passe de Temporada (Season Pass) tab](docs/preview-passe.png)

## What it does

- **187 items** in 11 expandable tabs, each item with a checkbox so
  you can choose them one by one (with name search, "Selecionar todos"
  ["Select all"] and "Limpar" ["Clear"] as shortcuts):
  - **Event cosmetics** — the ones that come back every year and the
    ones that never come back:
    - Anniversary (9, does not return), Steam Events (3, does not
      return) and Operation ROGUE CORE (1, the Reclaimer pickaxe,
      does not return)
    - Halloween (11), Yuletide/Christmas (17), Lunar Festival (6),
      The Great Egg Hunt (7), Space Beach Party (6) and
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura / Armor Paintjobs (102)** — every armor
    paintjob in the game, including the Christmas/Yuletide ones and
    Lederhosen.
  - **Armaduras / Armor (17 sets)** — the armor frameworks for all 4
    classes: MK1–MK6, Scale Brigade, the DLC sets and the Hospital
    Gown. Counting Yuletide Elf and Lederhosen (which are already in
    the event tabs), that makes **19 mapped sets** in total.
- **Passe de Temporada (Performance Pass + Scrip)** — a tab that shows
  each season (1 to 7) with its level, Scrip and claimed rewards read
  from your save, and completes the seasons you tick up to level 100,
  leaving Scrip at the value you set (default 100, which covers the
  whole Cosmetic Tree). It only ever increases: nothing is removed or
  reduced, and the current season comes unticked.
- **Status of each item in your save**: ✔ **Possui** ["Owned"] (green,
  locked), ◐ **Parcial** ["Partial"] (orange — a set you only have on
  some classes; ticking it completes the missing ones) and
  ✘ **Não possui** ["Not owned"] (red, ready to tick). Each tab shows
  how many you already have, like "possui 13 de 102" ["owns 13 of 102"].
- **Automatic backup** with date and time next to the save before any
  write, and writing that only adds what is missing: unticking an item
  never removes anything, and reapplying does not duplicate.

![Armaduras (Armor) tab](docs/preview-armaduras.png)

The complete list, item by item, with origins and GUIDs, is in
[`CATALOGO.md`](CATALOGO.md); the data the program uses lives in
[`catalogo_eventos.json`](catalogo_eventos.json).

## How to use (Release EXE — recommended)

1. Download **`DRG-Eventos-Editor.exe`** from the
   [Releases](../../releases) page of this repository and double-click
   it. You do not need to install Python or anything else; it is a
   single program with no dependencies.
2. Since the EXE has no digital signature, Windows SmartScreen may
   show a blue warning ("Windows protected your PC"). Click
   **More info** and then **Run anyway**. Some antivirus programs are
   also wary of programs packaged with PyInstaller; if yours blocks
   it, release the file from its quarantine.
3. Click **Abrir _Player.sav…** ["Open _Player.sav…"] and choose your
   save, which lives in
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`
   (the `<yourSteamID>_Player.sav` file).
4. Expand the tabs, tick the items (and/or seasons) you want,
   **close the game** and click
   **SALVAR — Liberar selecionados** ["SAVE — Unlock selected"] in the
   bottom-right corner (Ctrl+S also saves).
5. Open the game and check the Wardrobe of each dwarf. Bosco items
   (Yuletide Special) show up on the Bosco screen, and pickaxes on
   the pickaxe screen.

## Season Pass: claiming is manual in-game

Completing a season in the editor raises the pass to level 100 and
adjusts the Scrip, but **the rewards are claimed inside the game**,
just like the regular pass:

1. Open the **Season Terminal** on the Space Rig.
2. Activate the season under **Season Selection**.
3. Claim the pass rewards and spend the Scrip in the
   **Cosmetic Tree** to get that season's exclusive customizations,
   picking item by item in there.
4. Repeat for each season and switch back to the current season at
   the end.

If a season shows up in the editor as "ative 1x no jogo antes"
["activate once in-game first"], it does not exist in your save yet:
activate it once at the terminal, close the game and open the save in
the editor again.

**First-test tip:** complete just one season (or a few items), go
into the game and confirm you claimed everything before unlocking the
rest.

## Running from source

Requires **Python 3** (https://www.python.org/downloads/ — on Windows,
tick "Add python.exe to PATH" during installation). The editor uses
**only the standard library** (tkinter included): no dependencies to
install.

- On Windows, double-click **`ABRIR_EDITOR.bat`**, or run:

  ```
  py -3 editor_eventos.py
  ```

- Command-line use (optional):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## Building the EXE

With Python 3 and PyInstaller installed (`pip install pyinstaller`),
in the project folder:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

The `--add-data` embeds the catalog into the executable: when running
frozen, the program locates `catalogo_eventos.json` next to its own
module (PyInstaller's temporary folder), so the EXE works on its own,
without the JSON alongside it. The result ends up in
`dist\DRG-Eventos-Editor.exe`.

## Save safety

- Before writing, the editor creates an **automatic backup** in the
  **same folder as the save**, named
  `<yourSteamID>_Player.sav.backup-YYYYMMDD-HHMMSS.sav`. Each save
  creates a new backup, without deleting the old ones. To restore:
  close the game, delete (or rename) the current save and rename the
  backup back to `<yourSteamID>_Player.sav`.
- **Close the game before saving** in the editor.
- If Steam Cloud asks which file to keep when you open the game,
  choose the **local** one (that is the edited one).
- Do your first test with just a few items and check in-game before
  unlocking the rest.

## Honest warnings and limitations

- **Paid DLC items** (paintjobs and armor) are labeled in the list:
  the editor writes the unlock into the save, but the game may require
  the DLC purchased on Steam for the item to appear and be equippable
  — without the DLC, it may not appear. The StreamSuit 5000 is a
  content-partner item (not normally sold) and the Hospital Gown is
  internal to the med bay, so it may not equip normally.
- The **Yuletide Elf** paintjob is the default material of the elf
  outfit and does not appear in the normal game's paintjob list (the
  outfit is not paintable without a mod); it only shows up with the
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover)
  mod.
- **Pending, left out of the list for having no verified GUID** in any
  public source: the **Lifejacket** armor (Space Beach Party 2023 —
  only the Fandom wiki mentions it, with no preview; the official
  event announcement only mentions hats, and extractions of the game
  files do not contain the item, so it is probably an unreleased
  asset) and the **Rocked and Loaded** DLC paintjob. Guessed code
  does not go in: a wrong GUID can be ignored by the game or break
  the screen that lists the item.
- The editor was tested on copies of a real save (nothing selected =
  identical file; one item; several; the whole catalog re-read;
  reapplying without duplicating) and the EXE was tested opening and
  saving a copy. Even so, **use the backup**: that is what it is for.

## GUID source credits

The item GUIDs came from data extracted from the game files,
cross-checked between two sources and validated against a real test
save (the GUID hex matches the raw bytes in the save):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, extracted from the game's cooked UE4.27 assets.
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`, extracted
  from the game files (version 1.40).

Thanks to the authors of those databases and to the DRG modding
community.

## License

[MIT](LICENSE) — use, modify and share as you like, keeping the
copyright notice.

## What's new in v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language screen](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- **Resources tab** (first): credits, Perk Points, minerals, brewing ingredients, Error Cubes, Blank Matrix Cores and Data Cells. Gold/Nitra/Morkite are mission resources and are not stored in the save.
- **Settings > Language** switches language live without closing or losing selections; classic menu bar with shortcuts (Ctrl+O, Ctrl+S, Ctrl+F).
- Optional new-version notice via GitHub Releases (can be turned off in Settings); to enable it in a fork, change `REPO_GITHUB` in `editor_eventos.py`. Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
