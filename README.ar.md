[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | **العربية** | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — محرر ملف حفظ Deep Rock Galactic

عند الفتح، يطلب منك المحرر اختيار اللغة (13 لغة) ويفتح الواجهة بالكامل باللغة المختارة؛ ويتذكر اختيارك الأخير ويبرزه في شاشة البدء. باستخدام `--lang <الرمز>` يمكنك تخطي شاشة الاختيار.

محرر ملف حفظ مجاني ومفتوح المصدر للعبة **Deep Rock Galactic**
(Steam/Windows) يفتح مستحضرات التجميل الخاصة بالفعاليات والدهانات
والدروع ويُكمل Performance Pass للمواسم السابقة — **باختيار كل
عنصر على حدة**، في علامات تبويب صغيرة قابلة للتوسيع، دون الحاجة
إلى تثبيت أي شيء سوى البرنامج نفسه.

> **مشروع من صنع المعجبين، دون أي انتماء إلى Ghost Ship Games أو
> Coffee Stain Publishing.** Deep Rock Galactic علامة تجارية
> لأصحابها. استخدمه على مسؤوليتك: تعديل ملف الحفظ قد تكون له
> عواقب غير متوقعة، ولذلك يقوم المحرر بعمل نسخة احتياطية تلقائية
> قبل الكتابة (انظر [سلامة ملف الحفظ](#سلامة-ملف-الحفظ)).

![علامة تبويب Passe de Temporada](docs/preview-passe.png)

## ما الذي يفعله

- **187 عنصرًا** في 11 علامة تبويب قابلة للتوسيع، ولكل عنصر خانة
  اختيار لتختاره واحدًا تلو الآخر (مع البحث بالاسم و"Selecionar
  todos" أي تحديد الكل و"Limpar" أي مسح كاختصارات):
  - **مستحضرات تجميل الفعاليات** — تلك التي تعود كل عام وتلك التي
    لن تعود أبدًا:
    - Aniversário (9، لا تعود)، Eventos Steam (3، لا تعود) و
      Operation ROGUE CORE (1، معول Reclaimer، لا تعود)
    - Halloween (11)، Yuletide/Natal (17)، Festival Lunar (6)،
      The Great Egg Hunt (7)، Space Beach Party (6) و
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura (102)** — جميع دهانات الدروع في اللعبة،
    بما فيها دهانات Natal/Yuletide وLederhosen.
  - **Armaduras (17 مجموعة)** — هياكل الدروع للفئات الأربع:
    MK1–MK6 وScale Brigade ومجموعات DLC وHospital Gown. وبإضافة
    Yuletide Elf وLederhosen (الموجودتين أصلًا في علامات تبويب
    الفعاليات)، يصبح المجموع **19 مجموعة مرسومة** في الإجمال.
- **Passe de Temporada (Performance Pass + Scrip)** — علامة تبويب
  تعرض كل موسم (من 1 إلى 7) مع المستوى وScrip والمكافآت المستردة
  المقروءة من ملف حفظك، وتُكمل المواسم التي تحددها حتى المستوى
  100، مع ترك Scrip عند القيمة التي تحددها (الافتراضي 100، وهو
  ما يغطي Cosmetic Tree بالكامل). لا يزيد إلا: لا يُزال شيء ولا
  يُخفَّض شيء، والموسم الحالي يأتي غير محدد.
- **حالة كل عنصر في ملف حفظك**: ✔ **Possui** (يملك، أخضر، مقفل)،
  ◐ **Parcial** (جزئي، برتقالي — مجموعة لا تملكها إلا في بعض
  الفئات؛ تحديدها يُكمل الفئات الناقصة) و✘ **Não possui** (لا
  يملك، أحمر، جاهز للتحديد). تعرض كل علامة تبويب عدد ما تملكه
  بالفعل، مثل "possui 13 de 102".
- **نسخة احتياطية تلقائية** بالتاريخ والوقت بجانب ملف الحفظ قبل
  أي كتابة، وكتابة لا تضيف إلا ما ينقص: إلغاء تحديد عنصر لا يزيل
  شيئًا أبدًا وإعادة التطبيق لا تكرر شيئًا.

![علامة تبويب Armaduras](docs/preview-armaduras.png)

القائمة الكاملة، عنصرًا بعنصر، مع المصدر وGUIDs، موجودة في
[`CATALOGO.md`](CATALOGO.md)؛ والبيانات التي يستخدمها البرنامج
موجودة في [`catalogo_eventos.json`](catalogo_eventos.json).

## كيفية الاستخدام (EXE من Release — موصى به)

1. نزّل **`DRG-Eventos-Editor.exe`** من صفحة
   [Releases](../../releases) في هذا المستودع وانقر عليه نقرًا
   مزدوجًا. لا تحتاج إلى تثبيت Python أو أي شيء آخر؛ إنه برنامج
   واحد، دون أي تبعيات.
2. بما أن EXE ليس له توقيع رقمي، قد يعرض Windows SmartScreen
   تحذيرًا أزرق ("حمى Windows جهاز الكمبيوتر الخاص بك"). انقر على
   **Mais informações** (مزيد من المعلومات) ثم على **Executar
   assim mesmo** (التشغيل على أي حال). بعض برامج مكافحة الفيروسات
   أيضًا تستغرب البرامج المعبأة بـPyInstaller؛ فإذا حظرها برنامجك،
   حرّر الملف من الحجر الصحي الخاص به.
3. انقر على **Abrir _Player.sav…** واختر ملف حفظك، الموجود في
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`
   (الملف `<seuSteamID>_Player.sav`).
4. وسّع علامات التبويب الصغيرة، وحدد العناصر (و/أو المواسم) التي
   تريدها، و**أغلق اللعبة** وانقر على
   **SALVAR — Liberar selecionados** في الزاوية السفلية اليمنى
   (Ctrl+S يحفظ أيضًا).
5. افتح اللعبة وتحقق في خزانة الملابس (Wardrobe) الخاصة بكل قزم.
   عناصر Bosco (Yuletide Special) تظهر في شاشة Bosco، والمعاول
   في شاشة المعول.

## Passe de Temporada: الاسترداد يدوي داخل اللعبة

إكمال موسم في المحرر يرفع التذكرة إلى المستوى 100 ويضبط Scrip،
لكن **المكافآت تُسترد داخل اللعبة**، تمامًا مثل التذكرة العادية:

1. افتح **Season Terminal** في Space Rig.
2. فعّل الموسم في **Season Selection**.
3. استرد مكافآت التذكرة وأنفق Scrip في **Cosmetic Tree** للحصول
   على التخصيصات الحصرية لذلك الموسم، باختيار كل عنصر على حدة هناك.
4. كرر ذلك لكل موسم وعد إلى الموسم الحالي في النهاية.

إذا ظهر موسم في المحرر بعبارة "ative 1x no jogo antes" (فعّله مرة
واحدة في اللعبة أولًا)، فهو غير موجود بعد في ملف حفظك: فعّله مرة
واحدة في المحطة، وأغلق اللعبة وافتح ملف الحفظ من جديد في المحرر.

**نصيحة للاختبار الأول:** أكمل موسمًا واحدًا فقط (أو عناصر
قليلة)، وادخل اللعبة وتأكد من أنك استردت كل شيء قبل فتح الباقي.

## التشغيل من الكود المصدري

يتطلب **Python 3** (https://www.python.org/downloads/ — على
Windows، حدد "Add python.exe to PATH" أثناء التثبيت). يستخدم
المحرر **المكتبة القياسية فقط** (بما فيها tkinter): لا توجد أي
تبعية لتثبيتها.

- على Windows، انقر نقرًا مزدوجًا على **`ABRIR_EDITOR.bat`**، أو
  شغّل:

  ```
  py -3 editor_eventos.py
  ```

- الاستخدام عبر سطر الأوامر (اختياري):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## تجميع EXE

مع تثبيت Python 3 وPyInstaller (`pip install pyinstaller`)، في
مجلد المشروع:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

يضمّن `--add-data` الكتالوج في الملف التنفيذي: عند التشغيل
مجمّدًا، يعثر البرنامج على `catalogo_eventos.json` بجانب الوحدة
نفسها (المجلد المؤقت لـPyInstaller)، ولذلك يعمل EXE وحده، دون
JSON بجانبه. النتيجة تكون في `dist\DRG-Eventos-Editor.exe`.

## سلامة ملف الحفظ

- قبل الكتابة، ينشئ المحرر **نسخة احتياطية تلقائية** في **نفس
  مجلد ملف الحفظ**، باسم
  `<seuSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav`. كل حفظ
  ينشئ نسخة احتياطية جديدة، دون حذف القديمة. للاستعادة: أغلق
  اللعبة، واحذف (أو أعد تسمية) ملف الحفظ الحالي وأعد تسمية
  النسخة الاحتياطية إلى `<seuSteamID>_Player.sav`.
- **أغلق اللعبة قبل الحفظ** في المحرر.
- إذا سألت Steam Cloud أي ملف يجب الاحتفاظ به عند فتح اللعبة،
  اختر **المحلي** (إنه المعدَّل).
- قم بالاختبار الأول بعناصر قليلة وتحقق في اللعبة قبل فتح الباقي.

## تحذيرات وقيود صادقة

- **عناصر DLC المدفوعة** (الدهانات والدروع) موسومة في القائمة:
  يكتب المحرر الفتح في ملف الحفظ، لكن اللعبة قد تتطلب DLC
  المشتراة على Steam لكي يظهر العنصر ويُجهَّز — دون DLC، قد لا
  يظهر. StreamSuit 5000 خاصة بشريك محتوى (لا تُباع عادة) وHospital
  Gown داخلية خاصة بالمستوصف، وقد لا تُجهَّز بشكل طبيعي.
- دهان **Yuletide Elf** هو المادة الافتراضية لزي القزم ولا يظهر
  في قائمة دهانات اللعبة العادية (الزي غير قابل للدهان دون تعديل)؛
  لا يظهر إلا مع تعديل
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover).
- **معلقة، خارج القائمة لعدم وجود GUID موثّق** في أي مصدر عام:
  درع **Lifejacket** (Space Beach Party 2023 — لا تذكره إلا ويكي
  Fandom، دون معاينة؛ إعلان الفعالية الرسمي لا يذكر إلا القبعات
  واستخراجات ملفات اللعبة لا تحتوي على العنصر، ولذلك فهو على
  الأرجح أصل غير منشور) ودهان DLC **Rocked and Loaded**. الكود
  المخمّن لا يدخل: GUID خاطئ قد تتجاهله اللعبة أو يكسر الشاشة
  التي تسرد العنصر.
- اختُبر المحرر على نسخ من ملف حفظ حقيقي (لا شيء محدد = ملف
  مطابق؛ عنصر واحد؛ عدة عناصر؛ الكتالوج بأكمله أعيدت قراءته؛
  إعادة التطبيق دون تكرار) واختُبر EXE بفتح نسخة وحفظها. مع ذلك،
  **استخدم النسخة الاحتياطية**: لهذا وُجدت.

## مصادر GUID

جاءت GUIDs الخاصة بالعناصر من بيانات مستخرجة من ملفات اللعبة،
مقاطعة بين مصدرين وموثّقة مقابل ملف حفظ اختبار حقيقي (hex الخاص
بـGUID يطابق البايتات الخام في ملف الحفظ):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`، مستخرج من أصول UE4.27 المطهوة للعبة.
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`، مستخرج
  من ملفات اللعبة (الإصدار 1.40).

شكرًا لمؤلفي تلك القواعد ولمجتمع تعديل DRG.

## الترخيص

[MIT](LICENSE) — استخدم وعدّل وشارك كما تشاء، مع الاحتفاظ بإشعار
حقوق النشر.

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
