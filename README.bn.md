[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | **বাংলা**

# DRG Eventos Editor — Deep Rock Galactic সেভ এডিটর

খোলার সময় এডিটর আপনাকে ভাষা বেছে নিতে বলে (13টি ভাষা) এবং পুরো ইন্টারফেস নির্বাচিত ভাষায় খোলে; আপনার শেষ পছন্দ মনে রাখা হয় এবং শুরুর স্ক্রিনে হাইলাইট করা হয়। `--lang <কোড>` দিয়ে নির্বাচন স্ক্রিন এড়ানো যায়।

**Deep Rock Galactic** (Steam/Windows)-এর জন্য বিনামূল্যের ও
ওপেন-সোর্স সেভ এডিটর, যা ইভেন্ট কসমেটিকস, পেইন্টজব ও আর্মার
আনলক করে এবং আগের সিজনগুলোর Performance Pass সম্পূর্ণ করে —
প্রসারণযোগ্য ট্যাবে **আইটেম একে একে বেছে নিয়ে**, প্রোগ্রামটি
ছাড়া আর কিছুই ইনস্টল না করে।

> **ফ্যান প্রজেক্ট, Ghost Ship Games বা Coffee Stain Publishing-এর
> সঙ্গে কোনো সম্পর্ক নেই।** Deep Rock Galactic সংশ্লিষ্ট মালিকদের
> ট্রেডমার্ক। নিজের ঝুঁকিতে ব্যবহার করুন: সেভ সম্পাদনায় অপ্রত্যাশিত
> পরিণতি হতে পারে, তাই এডিটর লেখার আগে স্বয়ংক্রিয় ব্যাকআপ
> তৈরি করে ([সেভের নিরাপত্তা](#সেভের-নিরাপত্তা) দেখুন)।

![Passe de Temporada ট্যাব](docs/preview-passe.png)

## এটি যা করে

- প্রসারণযোগ্য 11টি ট্যাবে **187টি আইটেম**, প্রতিটি আইটেমে
  চেকবক্সসহ যাতে আপনি একে একে বেছে নিতে পারেন (নাম দিয়ে
  খোঁজা, "Selecionar todos" (সব নির্বাচন করুন) ও "Limpar"
  (পরিষ্কার করুন) শর্টকাটসহ):
  - **ইভেন্ট কসমেটিকস** — যেগুলো প্রতি বছর ফিরে আসে এবং যেগুলো
    আর কখনো ফিরবে না:
    - Aniversário (বার্ষিকী, 9, আর ফিরবে না), Eventos Steam
      (Steam ইভেন্ট, 3, আর ফিরবে না) এবং Operation ROGUE CORE
      (1, Reclaimer পিক্যাক্স, আর ফিরবে না)
    - Halloween (11), Yuletide/Natal (17), Festival Lunar (6),
      The Great Egg Hunt (7), Space Beach Party (6) এবং
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura (আর্মার পেইন্টজব, 102)** — গেমের সব
    আর্মার পেইন্টজব, Natal/Yuletide-এরগুলো এবং Lederhosen সহ।
  - **Armaduras (আর্মার, 17টি সেট)** — 4টি ক্লাসের আর্মার
    ফ্রেমওয়ার্ক: MK1–MK6, Scale Brigade, DLC সেটগুলো এবং
    Hospital Gown। Yuletide Elf ও Lederhosen যোগ করলে (যেগুলো
    ইতিমধ্যে ইভেন্ট ট্যাবে আছে), মোট **19টি সেট ম্যাপ করা**
    হয়েছে।
- **Passe de Temporada (Performance Pass + Scrip)** — এমন একটি
  ট্যাব যা প্রতিটি সিজন (1 থেকে 7) আপনার সেভ থেকে পড়া লেভেল,
  Scrip ও সংগ্রহ করা পুরস্কারসহ দেখায়, এবং আপনি যেসব সিজনে
  টিক দেবেন সেগুলোকে লেভেল 100 পর্যন্ত সম্পূর্ণ করে, Scrip
  আপনার নির্ধারিত মানে রেখে (ডিফল্ট 100, যা পুরো Cosmetic
  Tree-এর জন্য যথেষ্ট)। শুধু বাড়ায়: কিছুই সরানো বা কমানো হয়
  না, এবং বর্তমান সিজনটি ডিফল্টভাবে আনচেক থাকে।
- **আপনার সেভে প্রতিটি আইটেমের অবস্থা**: ✔ **Possui** (আছে,
  সবুজ, লক করা), ◐ **Parcial** (আংশিক, কমলা — যে সেটটি আপনার
  শুধু কয়েকটি ক্লাসে আছে; টিক দিলে বাকিগুলো সম্পূর্ণ হয়) এবং
  ✘ **Não possui** (নেই, লাল, টিক দেওয়ার জন্য প্রস্তুত)।
  প্রতিটি ট্যাব দেখায় আপনার কাছে ইতিমধ্যে কতগুলো আছে, যেমন
  "possui 13 de 102"।
- যেকোনো লেখার আগে সেভের পাশে তারিখ ও সময়সহ **স্বয়ংক্রিয়
  ব্যাকআপ**, এবং লেখা শুধু যা নেই তাই যোগ করে: কোনো আইটেমের
  টিক তুলে নিলে কখনো কিছু সরানো হয় না এবং আবার প্রয়োগ করলে
  ডুপ্লিকেট হয় না।

![Armaduras ট্যাব](docs/preview-armaduras.png)

উৎস ও GUID সহ আইটেম অনুযায়ী সম্পূর্ণ তালিকা আছে
[`CATALOGO.md`](CATALOGO.md)-এ; প্রোগ্রাম যে ডেটা ব্যবহার করে তা
আছে [`catalogo_eventos.json`](catalogo_eventos.json)-এ।

## কীভাবে ব্যবহার করবেন (Release-এর EXE — সুপারিশকৃত)

1. এই রিপোজিটরির [Releases](../../releases) পেজ থেকে
   **`DRG-Eventos-Editor.exe`** ডাউনলোড করে তাতে ডাবল-ক্লিক
   করুন। Python বা অন্য কিছু ইনস্টল করার দরকার নেই; এটি
   নির্ভরতাহীন একটি একক প্রোগ্রাম।
2. EXE-টির ডিজিটাল স্বাক্ষর না থাকায় Windows SmartScreen একটি
   নীল সতর্কবার্তা দেখাতে পারে ("O Windows protegeu o seu PC",
   অর্থাৎ "Windows আপনার PC সুরক্ষিত করেছে")।
   **Mais informações** (আরও তথ্য)-এ ক্লিক করুন, তারপর
   **Executar assim mesmo** (যেভাবেই হোক চালান)-এ ক্লিক করুন।
   কিছু অ্যান্টিভাইরাসও PyInstaller দিয়ে প্যাকেজ করা প্রোগ্রাম
   নিয়ে সন্দেহ করে; আপনারটি ব্লক করলে, তার কোয়ারেন্টাইন থেকে
   ফাইলটি ছেড়ে দিন।
3. **Abrir _Player.sav…** (_Player.sav খুলুন…)-এ ক্লিক করে আপনার
   সেভ বেছে নিন, যা আছে
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`-এ
   (`<seuSteamID>_Player.sav` ফাইল)।
4. ট্যাবগুলো প্রসারিত করুন, আপনার পছন্দের আইটেমগুলোতে
   (এবং/অথবা সিজনগুলোতে) টিক দিন, **গেমটি বন্ধ করুন** এবং
   নিচের ডান কোণে **SALVAR — Liberar selecionados** (সংরক্ষণ —
   নির্বাচিতগুলো আনলক করুন)-এ ক্লিক করুন (Ctrl+S দিয়েও সংরক্ষণ
   হয়)।
5. গেম খুলে প্রতিটি বামনের Wardrobe-এ যাচাই করুন। Bosco-র
   আইটেমগুলো (Yuletide Special) Bosco স্ক্রিনে এবং পিক্যাক্সগুলো
   পিক্যাক্স স্ক্রিনে দেখা যায়।

## Passe de Temporada: সংগ্রহ গেমের ভিতরে ম্যানুয়াল

এডিটরে একটি সিজন সম্পূর্ণ করলে পাস লেভেল 100-এ ওঠে এবং Scrip
সমন্বয় হয়, কিন্তু **পুরস্কারগুলো গেমের ভিতরে সংগ্রহ করতে হয়**,
সাধারণ পাসের মতোই:

1. Space Rig-এ **Season Terminal** খুলুন।
2. **Season Selection**-এ সিজনটি সক্রিয় করুন।
3. পাসের পুরস্কার সংগ্রহ করুন এবং **Cosmetic Tree**-তে Scrip
   খরচ করে সেই সিজনের এক্সক্লুসিভ কাস্টমাইজেশনগুলো নিন,
   সেখানেই আইটেম একে একে বেছে নিয়ে।
4. প্রতিটি সিজনের জন্য পুনরাবৃত্তি করুন এবং শেষে বর্তমান সিজনে
   ফিরে যান।

কোনো সিজন এডিটরে "ative 1x no jogo antes" (আগে গেমে 1 বার
সক্রিয় করুন) হিসেবে দেখালে, সেটি এখনো আপনার সেভে নেই:
টার্মিনালে একবার সক্রিয় করুন, গেম বন্ধ করুন এবং এডিটরে আবার
সেভ খুলুন।

**প্রথম পরীক্ষার পরামর্শ:** শুধু একটি সিজন (বা অল্প কয়েকটি
আইটেম) সম্পূর্ণ করুন, গেমে ঢুকে নিশ্চিত করুন যে সব সংগ্রহ
করতে পেরেছেন, তারপর বাকিগুলো আনলক করুন।

## সোর্স কোড থেকে চালানো

**Python 3** প্রয়োজন (https://www.python.org/downloads/ —
Windows-এ ইনস্টলেশনের সময় "Add python.exe to PATH"-এ টিক দিন)।
এডিটর শুধু **স্ট্যান্ডার্ড লাইব্রেরি** ব্যবহার করে (tkinter সহ):
ইনস্টল করার মতো কোনো নির্ভরতা নেই।

- Windows-এ **`ABRIR_EDITOR.bat`**-এ ডাবল-ক্লিক করুন, অথবা
  চালান:

  ```
  py -3 editor_eventos.py
  ```

- কমান্ড লাইন ব্যবহার (ঐচ্ছিক):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## EXE কম্পাইল করা

Python 3 ও PyInstaller ইনস্টল থাকলে (`pip install pyinstaller`),
প্রজেক্ট ফোল্ডারে:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

`--add-data` ক্যাটালগটিকে এক্সিকিউটেবলের ভিতরে এম্বেড করে:
ফ্রোজেন অবস্থায় চালালে প্রোগ্রামটি নিজের মডিউলের পাশে
(PyInstaller-এর অস্থায়ী ফোল্ডারে) `catalogo_eventos.json` খুঁজে
পায়, তাই EXE পাশে JSON ছাড়াই একা কাজ করে। ফলাফল থাকে
`dist\DRG-Eventos-Editor.exe`-এ।

## সেভের নিরাপত্তা

- লেখার আগে, এডিটর **সেভের একই ফোল্ডারে**
  `<seuSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav` নামে একটি
  **স্বয়ংক্রিয় ব্যাকআপ** তৈরি করে। প্রতিটি সংরক্ষণে নতুন
  ব্যাকআপ তৈরি হয়, পুরনোগুলো মুছে ফেলা হয় না। পুনরুদ্ধার
  করতে: গেম বন্ধ করুন, বর্তমান সেভ মুছে ফেলুন (বা নাম বদলান)
  এবং ব্যাকআপের নাম আবার `<seuSteamID>_Player.sav` করুন।
- এডিটরে সংরক্ষণের আগে **গেম বন্ধ করুন**।
- গেম খোলার সময় Steam Cloud কোন ফাইলটি রাখবে জিজ্ঞেস করলে,
  **লোকাল** ফাইলটি বেছে নিন (সেটিই সম্পাদিত)।
- প্রথম পরীক্ষা অল্প কয়েকটি আইটেম দিয়ে করুন এবং বাকিগুলো
  আনলক করার আগে গেমে যাচাই করুন।

## সতর্কবার্তা ও সৎ সীমাবদ্ধতা

- **পেইড DLC আইটেমগুলো** (পেইন্টজব ও আর্মার) তালিকায় লেবেল
  করা আছে: এডিটর সেভে আনলক লিখে দেয়, কিন্তু আইটেমটি দেখা
  ও পরার জন্য গেম Steam-এ কেনা DLC দাবি করতে পারে — DLC ছাড়া
  আইটেমটি নাও দেখাতে পারে। StreamSuit 5000 কনটেন্ট পার্টনারের
  (সাধারণভাবে বিক্রি হয় না) এবং Hospital Gown ইনফার্মারির
  অভ্যন্তরীণ আইটেম, তাই স্বাভাবিকভাবে পরা নাও যেতে পারে।
- **Yuletide Elf** পেইন্টজবটি এলফ পোশাকের ডিফল্ট ম্যাটেরিয়াল
  এবং সাধারণ গেমের পেইন্টজব তালিকায় দেখা যায় না (মড ছাড়া
  পোশাকটি রং করা যায় না); এটি শুধু
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover)
  মডসহ দেখা যায়।
- **মুলতুবি, কোনো পাবলিক উৎসে যাচাইকৃত GUID না থাকায় তালিকার
  বাইরে**: **Lifejacket** আর্মার (Space Beach Party 2023 — শুধু
  Fandom wiki উল্লেখ করে, প্রিভিউ ছাড়া; ইভেন্টের অফিসিয়াল
  ঘোষণায় শুধু টুপির কথা আছে এবং গেম ফাইলের এক্সট্রাকশনে
  আইটেমটি নেই, তাই সম্ভবত এটি একটি অপ্রকাশিত অ্যাসেট) এবং
  **Rocked and Loaded** DLC-র পেইন্টজব। অনুমান করা কোড ঢোকে
  না: ভুল GUID গেম উপেক্ষা করতে পারে বা আইটেম তালিকাভুক্ত করা
  স্ক্রিনটি ভেঙে দিতে পারে।
- এডিটরটি একটি আসল সেভের কপিতে পরীক্ষা করা হয়েছে (কিছুই
  নির্বাচন না করা = ফাইল অভিন্ন; একটি আইটেম; কয়েকটি; পুরো
  ক্যাটালগ আবার পড়া; ডুপ্লিকেট ছাড়া আবার প্রয়োগ) এবং EXE-টি
  একটি কপি খুলে সংরক্ষণ করে পরীক্ষা করা হয়েছে। তবুও,
  **ব্যাকআপ ব্যবহার করুন**: সেজন্যই এটি আছে।

## GUID উৎসের কৃতিত্ব

আইটেমগুলোর GUID এসেছে গেম ফাইল থেকে বের করা ডেটা থেকে, দুটি
উৎসের মধ্যে মিলিয়ে এবং একটি আসল পরীক্ষামূলক সেভের বিপরীতে
যাচাই করে (GUID-এর হেক্স সেভের কাঁচা বাইটের সঙ্গে মেলে):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, গেমের কুক করা UE4.27 অ্যাসেট থেকে বের করা।
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`, গেম
  ফাইল থেকে বের করা (সংস্করণ 1.40)।

ওই ডেটাবেসগুলোর লেখকদের এবং DRG মডিং কমিউনিটিকে ধন্যবাদ।

## লাইসেন্স

[MIT](LICENSE) — কপিরাইট নোটিশ রেখে, ইচ্ছেমতো ব্যবহার, পরিবর্তন
ও শেয়ার করুন।

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
