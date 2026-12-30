[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | **Deutsch** | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — Save-Editor für Deep Rock Galactic

Beim Start fragt der Editor nach der Sprache (13 Sprachen) und öffnet die gesamte Oberfläche in der gewählten Sprache; die letzte Auswahl wird gespeichert und auf dem Startbildschirm hervorgehoben. Mit `--lang <Code>` lässt sich der Auswahlbildschirm überspringen.

Kostenloser Open-Source-Save-Editor für **Deep Rock Galactic**
(Steam/Windows), der Event-Kosmetika, Lackierungen und Rüstungen
freischaltet und den Performance Pass früherer Seasons vervollständigt
— **Element für Element ausgewählt**, in kleinen aufklappbaren Tabs,
ohne dass außer dem Programm selbst etwas installiert werden muss.

> **Fanprojekt, ohne Zugehörigkeit zu Ghost Ship Games oder Coffee
> Stain Publishing.** Deep Rock Galactic ist eine Marke ihrer
> jeweiligen Eigentümer. Nutzung auf eigenes Risiko: Das Bearbeiten
> eines Saves kann unvorhergesehene Folgen haben, deshalb erstellt
> der Editor vor dem Schreiben automatisch ein Backup (siehe
> [Sicherheit der Speicherdatei](#sicherheit-der-speicherdatei)).

![Tab Passe de Temporada](docs/preview-passe.png)

## Was er tut

- **187 Elemente** in 11 aufklappbaren Tabs, jedes Element mit
  Checkbox, damit du es einzeln auswählen kannst (mit Namenssuche,
  „Selecionar todos“ (alle auswählen) und „Limpar“ (leeren) als
  Abkürzungen):
  - **Event-Kosmetika** — die, die jedes Jahr zurückkehren, und die,
    die nie wieder zurückkehren:
    - Aniversário (9, kehrt nicht zurück), Eventos Steam (3, kehrt
      nicht zurück) und Operation ROGUE CORE (1, die Spitzhacke
      Reclaimer, kehrt nicht zurück)
    - Halloween (11), Yuletide/Natal (17), Festival Lunar (6),
      The Great Egg Hunt (7), Space Beach Party (6) und
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura (102)** — alle Rüstungslackierungen des
    Spiels, einschließlich der von Natal/Yuletide und der Lederhosen.
  - **Armaduras (17 Sets)** — die Rüstungs-Frameworks der 4 Klassen:
    MK1–MK6, Scale Brigade, die DLC-Sets und die Hospital Gown.
    Zusammen mit Yuletide Elf und Lederhosen (die bereits in den
    Event-Tabs stehen) sind es insgesamt **19 erfasste Sets**.
- **Passe de Temporada (Performance Pass + Scrip)** — Tab, der jede
  Season (1 bis 7) mit Stufe, Scrip und eingelösten Belohnungen aus
  deinem Save anzeigt und die von dir markierten Seasons bis Stufe
  100 vervollständigt, wobei Scrip auf dem von dir festgelegten Wert
  bleibt (Standard 100, was den gesamten Cosmetic Tree abdeckt). Es
  erhöht nur: Nichts wird entfernt oder reduziert, und die aktuelle
  Season ist zunächst nicht markiert.
- **Status jedes Elements in deinem Save**: ✔ **Possui** (besitzt,
  grün, gesperrt), ◐ **Parcial** (teilweise, orange — ein Set, das
  du nur in einigen Klassen hast; Markieren vervollständigt die
  fehlenden) und ✘ **Não possui** (besitzt nicht, rot, bereit zum
  Markieren). Jeder Tab zeigt, wie viele du schon hast, etwa
  „possui 13 de 102“.
- **Automatisches Backup** mit Datum und Uhrzeit neben dem Save vor
  jedem Schreiben, und ein Schreiben, das nur hinzufügt, was fehlt:
  Das Abwählen eines Elements entfernt nie etwas, und erneutes
  Anwenden dupliziert nichts.

![Tab Armaduras](docs/preview-armaduras.png)

Die vollständige Liste, Element für Element, mit Herkunft und GUIDs,
steht in [`CATALOGO.md`](CATALOGO.md); die Daten, die das Programm
verwendet, stehen in [`catalogo_eventos.json`](catalogo_eventos.json).

## So verwendest du ihn (EXE aus der Release — empfohlen)

1. Lade die **`DRG-Eventos-Editor.exe`** auf der
   [Releases](../../releases)-Seite dieses Repositorys herunter und
   doppelklicke darauf. Du musst weder Python noch sonst etwas
   installieren; es ist ein einziges Programm ohne Abhängigkeiten.
2. Da die EXE keine digitale Signatur hat, kann Windows SmartScreen
   eine blaue Warnung anzeigen („Der Computer wurde durch Windows
   geschützt“). Klicke auf **Mais informações** (weitere
   Informationen) und dann auf **Executar assim mesmo** (trotzdem
   ausführen). Manche Antivirenprogramme misstrauen auch mit
   PyInstaller verpackten Programmen; falls deines sie blockiert,
   gib die Datei aus seiner Quarantäne frei.
3. Klicke auf **Abrir _Player.sav…** und wähle deinen Save, der in
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\` liegt
   (Datei `<seuSteamID>_Player.sav`).
4. Klappe die kleinen Tabs auf, markiere die Elemente (und/oder
   Seasons), die du willst, **schließe das Spiel** und klicke unten
   rechts auf **SALVAR — Liberar selecionados** (Ctrl+S speichert
   ebenfalls).
5. Öffne das Spiel und prüfe es im Kleiderschrank (Wardrobe) jedes
   Zwergs. Bosco-Elemente (Yuletide Special) erscheinen auf dem
   Bosco-Bildschirm und Spitzhacken auf dem Spitzhacken-Bildschirm.

## Passe de Temporada: Das Einlösen erfolgt manuell im Spiel

Eine Season im Editor zu vervollständigen hebt den Pass auf Stufe
100 und passt Scrip an, aber **die Belohnungen werden im Spiel
eingelöst**, genau wie beim normalen Pass:

1. Öffne das **Season Terminal** in der Space Rig.
2. Aktiviere die Season in **Season Selection**.
3. Löse die Pass-Belohnungen ein und gib Scrip im **Cosmetic Tree**
   aus, um die exklusiven Anpassungen dieser Season zu erhalten,
   wobei du dort Element für Element auswählst.
4. Wiederhole dies für jede Season und kehre am Ende zur aktuellen
   Season zurück.

Wenn eine Season im Editor als „ative 1x no jogo antes“ (aktiviere
sie vorher 1-mal im Spiel) erscheint, existiert sie noch nicht in
deinem Save: Aktiviere sie einmal am Terminal, schließe das Spiel
und öffne den Save erneut im Editor.

**Tipp für den ersten Test:** Vervollständige nur eine Season (oder
wenige Elemente), geh ins Spiel und bestätige, dass du alles
eingelöst hast, bevor du den Rest freischaltest.

## Aus dem Quellcode ausführen

Erfordert **Python 3** (https://www.python.org/downloads/ — unter
Windows bei der Installation „Add python.exe to PATH“ markieren). Der
Editor verwendet **nur die Standardbibliothek** (tkinter
einschließlich): keine zu installierenden Abhängigkeiten.

- Unter Windows doppelklicke auf **`ABRIR_EDITOR.bat`** oder führe
  aus:

  ```
  py -3 editor_eventos.py
  ```

- Kommandozeilennutzung (optional):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## Die EXE kompilieren

Mit installiertem Python 3 und PyInstaller
(`pip install pyinstaller`), im Projektordner:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

`--add-data` bettet den Katalog in die ausführbare Datei ein: Beim
Ausführen als eingefrorenes Programm findet das Programm
`catalogo_eventos.json` neben dem Modul selbst (temporärer Ordner von
PyInstaller), sodass die EXE allein funktioniert, ohne JSON daneben.
Das Ergebnis liegt in `dist\DRG-Eventos-Editor.exe`.

## Sicherheit der Speicherdatei

- Vor dem Schreiben erstellt der Editor ein **automatisches Backup**
  im **selben Ordner wie der Save**, mit dem Namen
  `<seuSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav`. Jeder
  Speichervorgang erstellt ein neues Backup, ohne die alten zu
  löschen. Zum Wiederherstellen: Schließe das Spiel, lösche (oder
  benenne um) den aktuellen Save und benenne das Backup zurück in
  `<seuSteamID>_Player.sav`.
- **Schließe das Spiel, bevor du im Editor speicherst.**
- Wenn Steam Cloud beim Öffnen des Spiels fragt, welche Datei
  behalten werden soll, wähle die **lokale** (sie ist die bearbeitete).
- Mache den ersten Test mit wenigen Elementen und prüfe im Spiel,
  bevor du den Rest freischaltest.

## Ehrliche Warnungen und Einschränkungen

- **Elemente bezahlter DLCs** (Lackierungen und Rüstungen) sind in
  der Liste gekennzeichnet: Der Editor schreibt die Freischaltung in
  den Save, aber das Spiel kann die auf Steam gekaufte DLC verlangen,
  damit das Element erscheint und ausgerüstet werden kann — ohne die
  DLC erscheint es möglicherweise nicht. Die StreamSuit 5000 gehört
  zu einem Content-Partner (wird normalerweise nicht verkauft) und
  die Hospital Gown ist intern aus der Krankenstation und lässt sich
  möglicherweise nicht normal ausrüsten.
- Die Lackierung **Yuletide Elf** ist das Standardmaterial des
  Elfenkostüms und erscheint nicht in der Lackierungsliste des
  normalen Spiels (das Kostüm ist ohne Mod nicht lackierbar); sie
  erscheint nur mit der Mod
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover).
- **Ausstehend, nicht in der Liste, da keine verifizierte GUID** in
  irgendeiner öffentlichen Quelle vorliegt: die Rüstung **Lifejacket**
  (Space Beach Party 2023 — nur das Fandom-Wiki erwähnt sie, ohne
  Vorschau; die offizielle Event-Ankündigung erwähnt nur Hüte, und
  Extraktionen der Spieldateien enthalten das Element nicht, also ist
  es wahrscheinlich ein nicht veröffentlichtes Asset) und die
  Lackierung der DLC **Rocked and Loaded**. Erratener Code kommt
  nicht hinein: Eine falsche GUID kann vom Spiel ignoriert werden
  oder den Bildschirm beschädigen, der das Element auflistet.
- Der Editor wurde an Kopien eines echten Saves getestet (nichts
  ausgewählt = identische Datei; ein Element; mehrere; der gesamte
  Katalog erneut gelesen; erneutes Anwenden ohne Duplikate), und die
  EXE wurde durch Öffnen und Speichern einer Kopie getestet.
  Trotzdem: **Verwende das Backup** — dafür ist es da.

## Quellenangaben für die GUIDs

Die GUIDs der Elemente stammen aus Daten, die aus den Spieldateien
extrahiert, zwischen zwei Quellen abgeglichen und gegen einen echten
Test-Save validiert wurden (das Hex der GUID entspricht den Rohbytes
im Save):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, extrahiert aus gekochten UE4.27-Assets des
  Spiels.
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`, extrahiert
  aus den Spieldateien (Version 1.40).

Danke an die Autoren dieser Datenbanken und an die DRG-Modding-Community.

## Lizenz

[MIT](LICENSE) — verwende, ändere und teile nach Belieben, unter
Beibehaltung des Copyright-Hinweises.

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
