[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | **हिन्दी** | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — Deep Rock Galactic सेव एडिटर

खुलने पर एडिटर आपसे भाषा चुनने को कहता है (13 भाषाएँ) और पूरा इंटरफ़ेस चुनी हुई भाषा में खोलता है; आपकी पिछली पसंद याद रखी जाती है और शुरुआती स्क्रीन पर उजागर होती है। `--lang <कोड>` से चयन स्क्रीन छोड़ी जा सकती है।

**Deep Rock Galactic** (Steam/Windows) के लिए मुफ़्त और ओपन सोर्स सेव एडिटर,
जो इवेंट कॉस्मेटिक्स, पेंटजॉब और आर्मर अनलॉक करता है और पिछली सीज़न के
Performance Pass को पूरा करता है — खुलने वाले छोटे टैब में **आइटम-दर-आइटम
चुनकर**, प्रोग्राम के अलावा कुछ भी इंस्टॉल किए बिना।

> **फैन प्रोजेक्ट, Ghost Ship Games या Coffee Stain Publishing से कोई संबंध
> नहीं।** Deep Rock Galactic अपने-अपने मालिकों का ट्रेडमार्क है। अपने जोखिम
> पर उपयोग करें: सेव एडिट करने के अप्रत्याशित परिणाम हो सकते हैं, इसलिए
> एडिटर लिखने से पहले अपने आप बैकअप बनाता है
> (देखें [सेव की सुरक्षा](#सेव-की-सुरक्षा))।

![Passe de Temporada टैब](docs/preview-passe.png)

## यह क्या करता है

- खुलने वाले 11 टैब में **187 आइटम**, हर आइटम के साथ चेकबॉक्स ताकि आप एक-एक
  करके चुन सकें (नाम से खोज, शॉर्टकट के रूप में "Selecionar todos" —सभी चुनें—
  और "Limpar" —साफ़ करें— सहित):
  - **इवेंट कॉस्मेटिक्स** — जो हर साल लौटते हैं और जो कभी नहीं लौटते:
    - Aniversário (9, नहीं लौटता), Eventos Steam (3, नहीं लौटता) और
      Operation ROGUE CORE (1, Reclaimer पिकैक्स, नहीं लौटता)
    - Halloween (11), Yuletide/Natal (17), Festival Lunar (6),
      The Great Egg Hunt (7), Space Beach Party (6) और
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura (102)** — गेम के सभी आर्मर पेंटजॉब, जिनमें
    Natal/Yuletide वाले और Lederhosen शामिल हैं।
  - **Armaduras (17 सेट)** — 4 क्लास के आर्मर फ्रेमवर्क: MK1–MK6,
    Scale Brigade, DLC सेट और Hospital Gown। Yuletide Elf और Lederhosen
    (जो पहले से इवेंट टैब में हैं) मिलाकर कुल **19 सेट मैप किए गए** हैं।
- **Passe de Temporada (Performance Pass + Scrip)** — वह टैब जो हर सीज़न
  (1 से 7) को आपके सेव से पढ़े गए लेवल, Scrip और क्लेम किए गए रिवार्ड के साथ
  दिखाता है, और आपके चुने हुए सीज़न को लेवल 100 तक पूरा करता है, Scrip को
  आपके तय किए मान पर छोड़ता है (डिफ़ॉल्ट 100, जो पूरी Cosmetic Tree को कवर
  करता है)। यह केवल बढ़ाता है: कुछ भी हटाया या घटाया नहीं जाता, और मौजूदा
  सीज़न बिना चुने आता है।
- **आपके सेव में हर आइटम की स्थिति**: ✔ **Possui** (आपके पास है, हरा,
  लॉक), ◐ **Parcial** (आंशिक, नारंगी — वह सेट जो आपके पास केवल कुछ क्लास
  में है; चुनने पर कमी पूरी हो जाती है) और ✘ **Não possui** (आपके पास नहीं
  है, लाल, चुनने के लिए तैयार)। हर टैब दिखाता है कि आपके पास कितने हैं,
  जैसे "possui 13 de 102" (102 में से 13 आपके पास हैं)।
- किसी भी लेखन से पहले सेव के बगल में तारीख और समय के साथ **ऑटोमैटिक
  बैकअप**, और ऐसा लेखन जो केवल कमी को जोड़ता है: किसी आइटम को अनचेक करने
  से कभी कुछ नहीं हटता और फिर से लागू करने से डुप्लिकेट नहीं बनता।

![Armaduras टैब](docs/preview-armaduras.png)

आइटम-दर-आइटम पूरी सूची, स्रोत और GUIDs के साथ, [`CATALOGO.md`](CATALOGO.md)
में है; प्रोग्राम जिन डेटा का उपयोग करता है वे
[`catalogo_eventos.json`](catalogo_eventos.json) में हैं।

## कैसे उपयोग करें (Release का EXE — अनुशंसित)

1. इस रिपॉज़िटरी के [Releases](../../releases) पेज से
   **`DRG-Eventos-Editor.exe`** डाउनलोड करें और उस पर डबल-क्लिक करें।
   Python या कुछ और इंस्टॉल करने की ज़रूरत नहीं; यह बिना निर्भरता वाला एकल
   प्रोग्राम है।
2. चूँकि EXE पर डिजिटल हस्ताक्षर नहीं है, Windows SmartScreen नीली चेतावनी
   दिखा सकता है ("Windows ने आपके PC की सुरक्षा की")। **अधिक जानकारी** पर
   क्लिक करें और फिर **फिर भी चलाएँ** पर क्लिक करें। कुछ एंटीवायरस भी
   PyInstaller से पैक किए गए प्रोग्रामों पर संदेह करते हैं; यदि आपका
   एंटीवायरस उसे ब्लॉक करे, तो उसके क्वारंटीन में फ़ाइल को अनुमति दें।
3. **Abrir _Player.sav…** (_Player.sav खोलें…) पर क्लिक करें और अपना सेव
   चुनें, जो
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\` में होता है
   (`<आपकाSteamID>_Player.sav` फ़ाइल)।
4. छोटे टैब खोलें, जो आइटम (और/या सीज़न) आप चाहते हैं उन्हें चुनें, **गेम
   बंद करें** और नीचे-दाएँ कोने में
   **SALVAR — Liberar selecionados** (सेव करें — चुने हुए अनलॉक करें) पर
   क्लिक करें (Ctrl+S भी सेव करता है)।
5. गेम खोलें और हर ड्वार्फ के वार्डरोब (Wardrobe) में जाँचें। Bosco के आइटम
   (Yuletide Special) Bosco स्क्रीन पर दिखते हैं, और पिकैक्स पिकैक्स स्क्रीन
   पर।

## Passe de Temporada: क्लेम गेम में मैन्युअल है

एडिटर में सीज़न पूरा करने से पास लेवल 100 तक बढ़ जाता है और Scrip समायोजित
हो जाता है, लेकिन **रिवार्ड गेम के अंदर क्लेम किए जाते हैं**, बिल्कुल सामान्य
पास की तरह:

1. Space Rig में **Season Terminal** खोलें।
2. **Season Selection** में सीज़न सक्रिय करें।
3. पास के रिवार्ड क्लेम करें और **Cosmetic Tree** में Scrip खर्च करके उस
   सीज़न के विशेष कस्टमाइज़ेशन लें, वहाँ अंदर आइटम-दर-आइटम चुनकर।
4. हर सीज़न के लिए दोहराएँ और अंत में मौजूदा सीज़न पर लौट आएँ।

यदि कोई सीज़न एडिटर में "ative 1x no jogo antes" (पहले गेम में 1 बार सक्रिय
करें) के रूप में दिखे, तो वह अभी आपके सेव में मौजूद नहीं है: उसे टर्मिनल में
एक बार सक्रिय करें, गेम बंद करें और एडिटर में सेव फिर से खोलें।

**पहले टेस्ट की सलाह:** केवल एक सीज़न (या कुछ आइटम) पूरा करें, गेम में जाएँ
और बाकी अनलॉक करने से पहले पुष्टि करें कि आपने सब क्लेम कर लिया।

## सोर्स कोड से चलाएँ

इसके लिए **Python 3** चाहिए (https://www.python.org/downloads/ — Windows पर,
इंस्टॉलेशन में "Add python.exe to PATH" चुनें)। एडिटर **केवल स्टैंडर्ड
लाइब्रेरी** का उपयोग करता है (tkinter सहित): इंस्टॉल करने के लिए कोई निर्भरता
नहीं।

- Windows पर, **`ABRIR_EDITOR.bat`** पर डबल-क्लिक करें, या चलाएँ:

  ```
  py -3 editor_eventos.py
  ```

- कमांड लाइन उपयोग (वैकल्पिक):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## EXE कंपाइल करें

Python 3 और PyInstaller इंस्टॉल होने पर (`pip install pyinstaller`), प्रोजेक्ट
फ़ोल्डर में:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

`--add-data` कैटलॉग को एक्सेक्यूटेबल में एम्बेड करता है: फ़्रोज़न चलने पर,
प्रोग्राम `catalogo_eventos.json` को अपने मॉड्यूल के बगल में (PyInstaller का
अस्थायी फ़ोल्डर) खोजता है, इसलिए EXE बगल में JSON के बिना अकेले काम करता है।
परिणाम `dist\DRG-Eventos-Editor.exe` में होता है।

## सेव की सुरक्षा

- लिखने से पहले, एडिटर **सेव के उसी फ़ोल्डर** में
  `<आपकाSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav` नाम से **ऑटोमैटिक
  बैकअप** बनाता है। हर सेव एक नया बैकअप बनाता है, पुराने मिटाए बिना।
  पुनर्स्थापित करने के लिए: गेम बंद करें, मौजूदा सेव मिटाएँ (या नाम बदलें)
  और बैकअप का नाम वापस `<आपकाSteamID>_Player.sav` कर दें।
- एडिटर में सेव करने से पहले **गेम बंद करें**।
- यदि गेम खोलते समय Steam Cloud पूछे कि कौन-सी फ़ाइल रखनी है, तो **स्थानीय**
  फ़ाइल चुनें (वही एडिट की हुई है)।
- पहला टेस्ट कुछ आइटम के साथ करें और बाकी अनलॉक करने से पहले गेम में
  जाँचें।

## ईमानदार चेतावनियाँ और सीमाएँ

- **पेड DLC आइटम** (पेंटजॉब और आर्मर) सूची में लेबल किए गए हैं: एडिटर सेव
  में अनलॉक लिखता है, लेकिन गेम आइटम के दिखने और इक्विप होने के लिए Steam
  पर DLC खरीदा होना माँग सकता है — DLC के बिना, वह नहीं दिख सकता।
  StreamSuit 5000 कंटेंट पार्टनर के लिए है (सामान्यतः नहीं बेचा जाता) और
  Hospital Gown इन्फ़र्मरी के अंदर की है, इसलिए सामान्य रूप से इक्विप नहीं हो
  सकती।
- **Yuletide Elf** पेंटजॉब एल्फ़ पोशाक का डिफ़ॉल्ट मटेरियल है और सामान्य गेम
  की पेंटजॉब सूची में नहीं दिखता (पोशाक मॉड के बिना पेंट नहीं हो सकती); यह
  केवल इस मॉड के साथ दिखता है:
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover).
- **लंबित, किसी भी सार्वजनिक स्रोत में GUID सत्यापित न होने के कारण सूची से
  बाहर**: **Lifejacket** आर्मर (Space Beach Party 2023 — केवल Fandom विकी
  बिना प्रीव्यू के इसका उल्लेख करती है; इवेंट की आधिकारिक घोषणा केवल टोपियों
  का उल्लेख करती है और गेम फ़ाइलों के एक्सट्रैक्शन में यह आइटम नहीं है,
  इसलिए संभवतः यह एक अनरिलीज़्ड एसेट है) और DLC **Rocked and Loaded** का
  पेंटजॉब। अंदाज़ा लगाया गया कोड नहीं डाला जाता: गलत GUID को गेम अनदेखा कर
  सकता है या आइटम सूचीबद्ध करने वाली स्क्रीन को तोड़ सकता है।
- एडिटर का टेस्ट असली सेव की प्रतियों पर किया गया (कुछ न चुनना = फ़ाइल समान;
  एक आइटम; कई; पूरा कैटलॉग फिर पढ़ा गया; बिना डुप्लिकेट फिर लागू) और EXE
  का टेस्ट एक प्रति खोलकर सेव करके किया गया। फिर भी, **बैकअप का उपयोग
  करें**: वह इसी के लिए है।

## GUID स्रोतों का श्रेय

आइटम के GUID गेम फ़ाइलों से निकाले गए डेटा से आए, दो स्रोतों के बीच क्रॉस-चेक
किए गए और असली टेस्ट सेव के विरुद्ध सत्यापित किए गए (GUID का hex सेव के कच्चे
बाइट से मेल खाता है):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, गेम के कुक किए गए UE4.27 एसेट से निकाला गया।
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`, गेम फ़ाइलों से
  निकाला गया (संस्करण 1.40)।

उन डेटाबेस के लेखकों और DRG मॉडिंग समुदाय को धन्यवाद।

## लाइसेंस

[MIT](LICENSE) — कॉपीराइट सूचना बनाए रखते हुए, इच्छानुसार उपयोग करें, संशोधित
करें और साझा करें।

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
