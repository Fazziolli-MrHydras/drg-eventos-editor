[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | **Français** | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — éditeur de sauvegarde de Deep Rock Galactic

À l'ouverture, l'éditeur vous demande de choisir la langue (13 langues) et ouvre toute l'interface dans la langue choisie ; le dernier choix est mémorisé et mis en évidence sur l'écran de démarrage. Avec `--lang <code>`, vous pouvez sauter l'écran de sélection.

Éditeur de sauvegarde gratuit et open source pour **Deep Rock
Galactic** (Steam/Windows) qui débloque les cosmétiques d'événement,
les peintures et les armures et complète le Performance Pass des
saisons précédentes — **en choisissant élément par élément**, dans de
petits onglets dépliables, sans rien avoir à installer d'autre que le
programme lui-même.

> **Projet de fan, sans affiliation avec Ghost Ship Games ni Coffee
> Stain Publishing.** Deep Rock Galactic est une marque de ses
> propriétaires respectifs. Utilisez-le à vos risques et périls :
> modifier une sauvegarde peut avoir des conséquences imprévues,
> c'est pourquoi l'éditeur crée une sauvegarde automatique avant
> d'écrire (voir [Sécurité de la sauvegarde](#sécurité-de-la-sauvegarde)).

![Onglet Passe de Temporada](docs/preview-passe.png)

## Ce qu'il fait

- **187 éléments** dans 11 onglets dépliables, chaque élément avec
  une case à cocher pour le choisir un par un (avec recherche par
  nom, « Selecionar todos » (tout sélectionner) et « Limpar »
  (effacer) comme raccourcis) :
  - **Cosmétiques d'événement** — ceux qui reviennent chaque année et
    ceux qui ne reviendront jamais :
    - Aniversário (9, ne revient pas), Eventos Steam (3, ne revient
      pas) et Operation ROGUE CORE (1, la pioche Reclaimer, ne
      revient pas)
    - Halloween (11), Yuletide/Natal (17), Festival Lunar (6),
      The Great Egg Hunt (7), Space Beach Party (6) et
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura (102)** — toutes les peintures d'armure
    du jeu, y compris celles de Natal/Yuletide et la Lederhosen.
  - **Armaduras (17 ensembles)** — les frameworks d'armure des
    4 classes : MK1–MK6, Scale Brigade, les ensembles de DLC et la
    Hospital Gown. En ajoutant Yuletide Elf et Lederhosen (déjà
    présentes dans les onglets d'événement), cela fait **19 ensembles
    cartographiés** au total.
- **Passe de Temporada (Performance Pass + Scrip)** — onglet qui
  affiche chaque saison (1 à 7) avec niveau, Scrip et récompenses
  récupérées lus dans votre sauvegarde, et complète les saisons que
  vous cochez jusqu'au niveau 100, en laissant le Scrip à la valeur
  que vous définissez (100 par défaut, ce qui couvre toute la
  Cosmetic Tree). Il ne fait qu'augmenter : rien n'est retiré ni
  réduit, et la saison en cours arrive décochée.
- **Statut de chaque élément dans votre sauvegarde** : ✔ **Possui**
  (possédé, vert, verrouillé), ◐ **Parcial** (partiel, orange —
  ensemble que vous n'avez que dans certaines classes ; le cocher
  complète celles qui manquent) et ✘ **Não possui** (non possédé,
  rouge, prêt à cocher). Chaque onglet affiche combien vous en avez
  déjà, par exemple « possui 13 de 102 ».
- **Sauvegarde automatique** avec date et heure à côté de la
  sauvegarde avant toute écriture, et écriture qui n'ajoute que ce
  qui manque : décocher un élément ne retire jamais rien et réappliquer
  ne duplique rien.

![Onglet Armaduras](docs/preview-armaduras.png)

La liste complète, élément par élément, avec origine et GUIDs, se
trouve dans [`CATALOGO.md`](CATALOGO.md) ; les données utilisées par
le programme se trouvent dans
[`catalogo_eventos.json`](catalogo_eventos.json).

## Comment l'utiliser (EXE de la Release — recommandé)

1. Téléchargez **`DRG-Eventos-Editor.exe`** sur la page
   [Releases](../../releases) de ce dépôt et double-cliquez dessus.
   Pas besoin d'installer Python ni quoi que ce soit d'autre ; c'est
   un programme unique, sans dépendances.
2. Comme l'EXE n'a pas de signature numérique, Windows SmartScreen
   peut afficher un avertissement bleu (« Windows a protégé votre
   PC »). Cliquez sur **Mais informações** (plus d'informations) puis
   sur **Executar assim mesmo** (exécuter quand même). Certains
   antivirus se méfient aussi des programmes empaquetés avec
   PyInstaller ; si le vôtre le bloque, libérez le fichier de sa
   quarantaine.
3. Cliquez sur **Abrir _Player.sav…** et choisissez votre sauvegarde,
   qui se trouve dans
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`
   (fichier `<seuSteamID>_Player.sav`).
4. Dépliez les petits onglets, cochez les éléments (et/ou les
   saisons) que vous voulez, **fermez le jeu** et cliquez sur
   **SALVAR — Liberar selecionados** dans le coin inférieur droit
   (Ctrl+S enregistre aussi).
5. Ouvrez le jeu et vérifiez dans la garde-robe (Wardrobe) de chaque
   nain. Les éléments de Bosco (Yuletide Special) apparaissent sur
   l'écran de Bosco, et les pioches sur l'écran de pioche.

## Passe de Temporada : la récupération est manuelle dans le jeu

Compléter une saison dans l'éditeur monte le pass au niveau 100 et
ajuste le Scrip, mais **les récompenses se récupèrent dans le jeu**,
comme pour le pass normal :

1. Ouvrez le **Season Terminal** dans la Space Rig.
2. Activez la saison dans **Season Selection**.
3. Récupérez les récompenses du pass et dépensez le Scrip dans la
   **Cosmetic Tree** pour obtenir les personnalisations exclusives de
   cette saison, en choisissant élément par élément là-dedans.
4. Répétez pour chaque saison et revenez à la saison en cours à la
   fin.

Si une saison apparaît dans l'éditeur comme « ative 1x no jogo antes »
(activez-la 1 fois dans le jeu avant), elle n'existe pas encore dans
votre sauvegarde : activez-la une fois au terminal, fermez le jeu et
rouvrez la sauvegarde dans l'éditeur.

**Conseil pour le premier test :** complétez une seule saison (ou
peu d'éléments), entrez dans le jeu et confirmez que vous avez tout
récupéré avant de débloquer le reste.

## Exécuter depuis le code source

Requiert **Python 3** (https://www.python.org/downloads/ — sous
Windows, cochez « Add python.exe to PATH » à l'installation).
L'éditeur n'utilise que **la bibliothèque standard** (tkinter
inclus) : aucune dépendance à installer.

- Sous Windows, double-cliquez sur **`ABRIR_EDITOR.bat`**, ou
  exécutez :

  ```
  py -3 editor_eventos.py
  ```

- Utilisation en ligne de commande (optionnel) :

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## Compiler l'EXE

Avec Python 3 et PyInstaller installés (`pip install pyinstaller`),
dans le dossier du projet :

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

L'option `--add-data` intègre le catalogue dans l'exécutable : en
exécution gelée, le programme localise `catalogo_eventos.json` à côté
du module lui-même (dossier temporaire de PyInstaller), donc l'EXE
fonctionne seul, sans le JSON à côté. Le résultat se trouve dans
`dist\DRG-Eventos-Editor.exe`.

## Sécurité de la sauvegarde

- Avant d'écrire, l'éditeur crée une **sauvegarde automatique** dans
  le **même dossier que la sauvegarde**, nommée
  `<seuSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav`. Chaque
  enregistrement crée une nouvelle sauvegarde, sans supprimer les
  anciennes. Pour restaurer : fermez le jeu, supprimez (ou renommez)
  la sauvegarde actuelle et renommez la sauvegarde de secours en
  `<seuSteamID>_Player.sav`.
- **Fermez le jeu avant d'enregistrer** dans l'éditeur.
- Si Steam Cloud demande quel fichier conserver à l'ouverture du jeu,
  choisissez le **local** (c'est celui modifié).
- Faites le premier test avec peu d'éléments et vérifiez dans le jeu
  avant de débloquer le reste.

## Avertissements et limites honnêtes

- **Éléments de DLC payants** (peintures et armures) sont étiquetés
  dans la liste : l'éditeur écrit le déblocage dans la sauvegarde,
  mais le jeu peut exiger le DLC acheté sur Steam pour que l'élément
  apparaisse et puisse être équipé — sans le DLC, il peut ne pas
  apparaître. La StreamSuit 5000 est réservée à un partenaire de
  contenu (non vendue normalement) et la Hospital Gown est interne à
  l'infirmerie, pouvant ne pas s'équiper normalement.
- La peinture **Yuletide Elf** est le matériau par défaut du costume
  d'elfe et n'apparaît pas dans la liste des peintures du jeu normal
  (le costume n'est pas peignable sans mod) ; elle n'apparaît qu'avec
  le mod
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover).
- **En attente, hors liste faute de GUID vérifié** dans aucune source
  publique : l'armure **Lifejacket** (Space Beach Party 2023 — seul
  le wiki Fandom la cite, sans aperçu ; l'annonce officielle de
  l'événement ne cite que des chapeaux et les extractions des
  fichiers du jeu ne contiennent pas l'élément, donc c'est
  probablement un asset non publié) et la peinture du DLC **Rocked
  and Loaded**. Aucun code deviné n'entre : un GUID erroné peut être
  ignoré par le jeu ou casser l'écran qui liste l'élément.
- L'éditeur a été testé sur des copies d'une vraie sauvegarde (rien
  de sélectionné = fichier identique ; un élément ; plusieurs ; tout
  le catalogue relu ; réapplication sans doublon) et l'EXE a été
  testé en ouvrant et en enregistrant une copie. Malgré tout,
  **utilisez la sauvegarde** : c'est pour cela qu'elle existe.

## Crédits des sources de GUID

Les GUIDs des éléments proviennent de données extraites des fichiers
du jeu, croisées entre deux sources et validées contre une vraie
sauvegarde de test (l'hex du GUID correspond aux octets bruts dans la
sauvegarde) :

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, extrait des assets cuits UE4.27 du jeu.
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`, extrait
  des fichiers du jeu (version 1.40).

Merci aux auteurs de ces bases et à la communauté de modding de DRG.

## Licence

[MIT](LICENSE) — utilisez, modifiez et partagez librement, en
conservant l'avis de copyright.

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
