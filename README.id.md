[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | **Bahasa Indonesia** | [বাংলা](README.bn.md)

# DRG Eventos Editor — editor save Deep Rock Galactic

Saat dibuka, editor meminta Anda memilih bahasa (13 bahasa) dan membuka seluruh antarmuka dalam bahasa yang dipilih; pilihan terakhir diingat dan ditandai di layar awal. Dengan `--lang <kode>` Anda dapat melewati layar pemilihan.

Editor save gratis dan open source untuk **Deep Rock Galactic**
(Steam/Windows) yang membuka kosmetik event, paintjob, dan armor,
serta menyelesaikan Performance Pass musim-musim sebelumnya —
**memilih item satu per satu**, di tab-tab yang bisa diperluas,
tanpa perlu menginstal apa pun selain programnya sendiri.

> **Proyek penggemar, tidak berafiliasi dengan Ghost Ship Games
> atau Coffee Stain Publishing.** Deep Rock Galactic adalah merek
> dagang pemiliknya masing-masing. Gunakan dengan risiko sendiri:
> mengedit save bisa menimbulkan akibat yang tidak terduga, karena
> itu editor membuat backup otomatis sebelum menulis (lihat
> [Keamanan save](#keamanan-save)).

![Tab Passe de Temporada](docs/preview-passe.png)

## Yang bisa dilakukannya

- **187 item** di 11 tab yang bisa diperluas, setiap item dengan
  checkbox agar Anda bisa memilih satu per satu (dengan pencarian
  berdasarkan nama, "Selecionar todos" (pilih semua) dan "Limpar"
  (bersihkan) sebagai pintasan):
  - **Kosmetik event** — yang kembali setiap tahun dan yang tidak
    akan pernah kembali:
    - Aniversário (ulang tahun, 9, tidak kembali), Eventos Steam
      (event Steam, 3, tidak kembali), dan Operation ROGUE CORE
      (1, beliung Reclaimer, tidak kembali)
    - Halloween (11), Yuletide/Natal (17), Festival Lunar (6),
      The Great Egg Hunt (7), Space Beach Party (6), dan
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura (paintjob armor, 102)** — semua paintjob
    armor di game, termasuk yang Natal/Yuletide dan Lederhosen.
  - **Armaduras (armor, 17 set)** — framework armor untuk 4 kelas:
    MK1–MK6, Scale Brigade, set-set DLC, dan Hospital Gown.
    Ditambah Yuletide Elf dan Lederhosen (yang sudah ada di tab
    event), total ada **19 set yang terpetakan**.
- **Passe de Temporada (Performance Pass + Scrip)** — tab yang
  menampilkan setiap musim (1 sampai 7) dengan level, Scrip, dan
  hadiah yang sudah diklaim, dibaca dari save Anda, dan
  menyelesaikan musim yang Anda tandai sampai level 100, dengan
  Scrip sesuai nilai yang Anda tentukan (bawaan 100, cukup untuk
  seluruh Cosmetic Tree). Hanya menambah: tidak ada yang dihapus
  atau dikurangi, dan musim saat ini tidak tercentang secara
  bawaan.
- **Status setiap item di save Anda**: ✔ **Possui** (punya, hijau,
  terkunci), ◐ **Parcial** (sebagian, oranye — set yang hanya Anda
  miliki di beberapa kelas; mencentangnya melengkapi yang kurang),
  dan ✘ **Não possui** (tidak punya, merah, siap dicentang).
  Setiap tab menunjukkan berapa banyak yang sudah Anda miliki,
  misalnya "possui 13 de 102".
- **Backup otomatis** bertanggal dan berwaktu di samping save
  sebelum penulisan apa pun, dan penulisan yang hanya menambahkan
  yang kurang: menghapus centang item tidak pernah menghapus apa
  pun dan menerapkan ulang tidak menggandakan.

![Tab Armaduras](docs/preview-armaduras.png)

Daftar lengkapnya, item per item, dengan asal dan GUID, ada di
[`CATALOGO.md`](CATALOGO.md); data yang dipakai program ada di
[`catalogo_eventos.json`](catalogo_eventos.json).

## Cara menggunakan (EXE dari Release — direkomendasikan)

1. Unduh **`DRG-Eventos-Editor.exe`** di halaman
   [Releases](../../releases) repositori ini dan klik dua kali.
   Tidak perlu menginstal Python atau apa pun; ini program tunggal
   tanpa dependensi.
2. Karena EXE-nya tidak memiliki tanda tangan digital, Windows
   SmartScreen mungkin menampilkan peringatan biru ("O Windows
   protegeu o seu PC", artinya "Windows melindungi PC Anda").
   Klik **Mais informações** (info selengkapnya), lalu
   **Executar assim mesmo** (tetap jalankan). Beberapa antivirus
   juga curiga pada program yang dikemas dengan PyInstaller; jika
   antivirus Anda memblokirnya, izinkan file tersebut dari
   karantinanya.
3. Klik **Abrir _Player.sav…** (buka _Player.sav…) dan pilih save
   Anda, yang berada di
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`
   (file `<seuSteamID>_Player.sav`).
4. Perluas tab-tabnya, centang item (dan/atau musim) yang Anda
   inginkan, **tutup game-nya**, lalu klik
   **SALVAR — Liberar selecionados** (simpan — buka yang dipilih)
   di sudut kanan bawah (Ctrl+S juga menyimpan).
5. Buka game dan periksa di Wardrobe setiap dwarf. Item Bosco
   (Yuletide Special) muncul di layar Bosco, dan beliung di layar
   beliung.

## Passe de Temporada: klaimnya manual di dalam game

Menyelesaikan musim di editor menaikkan pass ke level 100 dan
menyesuaikan Scrip, tetapi **hadiahnya diklaim di dalam game**,
sama seperti pass biasa:

1. Buka **Season Terminal** di Space Rig.
2. Aktifkan musim di **Season Selection**.
3. Klaim hadiah pass dan belanjakan Scrip di **Cosmetic Tree**
   untuk mendapatkan kustomisasi eksklusif musim tersebut, memilih
   item satu per satu di sana.
4. Ulangi untuk setiap musim dan kembali ke musim saat ini di akhir.

Jika sebuah musim muncul di editor sebagai "ative 1x no jogo antes"
(aktifkan dulu 1x di dalam game), musim itu belum ada di save Anda:
aktifkan sekali di terminal, tutup game, dan buka save lagi di
editor.

**Tips tes pertama:** selesaikan hanya satu musim (atau sedikit
item), masuk ke game, dan pastikan semuanya berhasil diklaim
sebelum membuka sisanya.

## Menjalankan dari kode sumber

Membutuhkan **Python 3** (https://www.python.org/downloads/ — di
Windows, centang "Add python.exe to PATH" saat instalasi). Editor
hanya menggunakan **pustaka standar** (termasuk tkinter): tidak ada
dependensi yang perlu diinstal.

- Di Windows, klik dua kali **`ABRIR_EDITOR.bat`**, atau jalankan:

  ```
  py -3 editor_eventos.py
  ```

- Penggunaan lewat baris perintah (opsional):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## Mengompilasi EXE

Dengan Python 3 dan PyInstaller terinstal (`pip install
pyinstaller`), di folder proyek:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

`--add-data` menyematkan katalog ke dalam executable: saat berjalan
dalam keadaan frozen, program menemukan `catalogo_eventos.json` di
samping modulnya sendiri (folder sementara PyInstaller), sehingga
EXE berfungsi sendiri, tanpa JSON di sampingnya. Hasilnya ada di
`dist\DRG-Eventos-Editor.exe`.

## Keamanan save

- Sebelum menulis, editor membuat **backup otomatis** di **folder
  yang sama dengan save**, dengan nama
  `<seuSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav`. Setiap
  penyimpanan membuat backup baru, tanpa menghapus yang lama.
  Untuk memulihkan: tutup game, hapus (atau ganti nama) save saat
  ini, dan ganti nama backup kembali menjadi
  `<seuSteamID>_Player.sav`.
- **Tutup game sebelum menyimpan** di editor.
- Jika Steam Cloud bertanya file mana yang harus dipertahankan saat
  membuka game, pilih yang **lokal** (itu yang sudah diedit).
- Lakukan tes pertama dengan sedikit item dan periksa di dalam game
  sebelum membuka sisanya.

## Peringatan dan keterbatasan yang jujur

- **Item DLC berbayar** (paintjob dan armor) diberi label di
  daftar: editor menulis pembukaannya ke save, tetapi game mungkin
  mengharuskan DLC yang dibeli di Steam agar item muncul dan bisa
  dipakai — tanpa DLC, item mungkin tidak muncul. StreamSuit 5000
  adalah milik mitra konten (tidak dijual secara normal) dan
  Hospital Gown adalah item internal ruang medis, sehingga mungkin
  tidak bisa dipakai secara normal.
- Paintjob **Yuletide Elf** adalah material bawaan kostum elf dan
  tidak muncul di daftar paintjob game normal (kostumnya tidak bisa
  dicat tanpa mod); paintjob ini hanya muncul dengan mod
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover).
- **Tertunda, di luar daftar karena tidak punya GUID terverifikasi**
  di sumber publik mana pun: armor **Lifejacket** (Space Beach
  Party 2023 — hanya wiki Fandom yang menyebutnya, tanpa pratinjau;
  pengumuman resmi event hanya menyebut topi dan ekstraksi file
  game tidak memiliki item tersebut, jadi kemungkinan itu aset yang
  belum dirilis) dan paintjob DLC **Rocked and Loaded**. Kode
  tebakan tidak dimasukkan: GUID yang salah bisa diabaikan game
  atau merusak layar yang menampilkan item tersebut.
- Editor telah diuji pada salinan save asli (tidak ada yang dipilih
  = file identik; satu item; beberapa item; seluruh katalog dibaca
  ulang; menerapkan ulang tanpa menggandakan) dan EXE telah diuji
  membuka dan menyimpan salinan. Meski begitu, **gunakan backup**:
  untuk itulah backup ada.

## Kredit sumber GUID

GUID item berasal dari data yang diekstrak dari file game,
disilangkan antara dua sumber dan divalidasi terhadap save tes asli
(heksadesimal GUID cocok dengan byte mentah di save):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, diekstrak dari aset UE4.27 game yang sudah
  di-cook.
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`,
  diekstrak dari file game (versi 1.40).

Terima kasih kepada penulis basis data tersebut dan komunitas
modding DRG.

## Lisensi

[MIT](LICENSE) — gunakan, ubah, dan bagikan sesuka Anda, dengan
tetap mencantumkan pemberitahuan hak cipta.

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
