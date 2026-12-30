[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | **Español** | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — editor de guardado de Deep Rock Galactic

Al abrirlo, el editor te pide elegir el idioma (13 idiomas) y abre toda la interfaz en el idioma elegido; la última elección se recuerda y se destaca en la pantalla inicial. Con `--lang <código>` puedes saltar la pantalla de selección.

Editor de guardado gratuito y de código abierto para **Deep Rock Galactic**
(Steam/Windows) que desbloquea cosméticos de evento, pinturas y armaduras
y completa el Performance Pass de las temporadas anteriores — **eligiendo
ítem por ítem**, en pestañitas expandibles, sin necesidad de instalar nada
más que el propio programa.

> **Proyecto de fans, sin afiliación con Ghost Ship Games ni con Coffee
> Stain Publishing.** Deep Rock Galactic es marca de sus respectivos
> dueños. Úsalo bajo tu propio riesgo: editar un guardado puede tener
> consecuencias imprevistas, por eso el editor hace una copia de seguridad
> automática antes de escribir (ver
> [Seguridad del guardado](#seguridad-del-guardado)).

![Pestaña Passe de Temporada](docs/preview-passe.png)

## Qué hace

- **187 ítems** en 11 pestañas expandibles, cada ítem con una casilla para
  que elijas uno por uno (con búsqueda por nombre, "Selecionar todos"
  —seleccionar todos— y "Limpar" —limpiar— como atajos):
  - **Cosméticos de evento** — los que vuelven cada año y los que nunca
    más vuelven:
    - Aniversário (9, no vuelve), Eventos Steam (3, no vuelve) y
      Operation ROGUE CORE (1, el pico Reclaimer, no vuelve)
    - Halloween (11), Yuletide/Natal (17), Festival Lunar (6),
      The Great Egg Hunt (7), Space Beach Party (6) y
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura (102)** — todas las pinturas de armadura del
    juego, incluidas las de Natal/Yuletide y la Lederhosen.
  - **Armaduras (17 conjuntos)** — los frameworks de armadura de las 4
    clases: MK1–MK6, Scale Brigade, los conjuntos de DLC y la Hospital
    Gown. Sumando Yuletide Elf y Lederhosen (que ya están en las pestañas
    de evento), son **19 conjuntos mapeados** en total.
- **Passe de Temporada (Performance Pass + Scrip)** — pestaña que muestra
  cada temporada (1 a 7) con nivel, Scrip y recompensas reclamadas leídos
  de tu guardado, y completa las temporadas que marques hasta el nivel
  100, dejando el Scrip en el valor que definas (por defecto 100, que
  cubre toda la Cosmetic Tree). Solo aumenta: nada se elimina ni se
  reduce, y la temporada actual viene desmarcada.
- **Estado de cada ítem en tu guardado**: ✔ **Possui** (lo tienes, verde,
  bloqueado), ◐ **Parcial** (naranja — conjunto que solo tienes en algunas
  clases; marcarlo completa las que faltan) y ✘ **Não possui** (no lo
  tienes, rojo, listo para marcar). Cada pestaña muestra cuántos ya
  tienes, tipo "possui 13 de 102" (tienes 13 de 102).
- **Copia de seguridad automática** con fecha y hora junto al guardado
  antes de cualquier escritura, y una escritura que solo agrega lo que
  falta: desmarcar un ítem nunca elimina nada y reaplicar no duplica.

![Pestaña Armaduras](docs/preview-armaduras.png)

La lista completa, ítem por ítem, con origen y GUIDs, está en
[`CATALOGO.md`](CATALOGO.md); los datos que usa el programa están en
[`catalogo_eventos.json`](catalogo_eventos.json).

## Cómo usar (EXE de la Release — recomendado)

1. Descarga el **`DRG-Eventos-Editor.exe`** en la página de
   [Releases](../../releases) de este repositorio y haz doble clic en él.
   No hace falta instalar Python ni nada más; es un programa único, sin
   dependencias.
2. Como el EXE no tiene firma digital, Windows SmartScreen puede mostrar
   un aviso azul ("Windows protegió tu PC"). Haz clic en **Más
   información** y después en **Ejecutar de todas formas**. Algunos
   antivirus también desconfían de los programas empaquetados con
   PyInstaller; si el tuyo lo bloquea, libera el archivo en su cuarentena.
3. Haz clic en **Abrir _Player.sav…** (abrir _Player.sav…) y elige tu
   guardado, que está en
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`
   (archivo `<tuSteamID>_Player.sav`).
4. Expande las pestañitas, marca los ítems (y/o las temporadas) que
   quieras, **cierra el juego** y haz clic en
   **SALVAR — Liberar selecionados** (guardar — desbloquear seleccionados)
   en la esquina inferior derecha (Ctrl+S también guarda).
5. Abre el juego y revisa en el guardarropa (Wardrobe) de cada enano. Los
   ítems del Bosco (Yuletide Special) aparecen en la pantalla del Bosco, y
   los picos en la pantalla de pico.

## Passe de Temporada: el reclamo es manual en el juego

Completar una temporada en el editor sube el pase al nivel 100 y ajusta el
Scrip, pero **las recompensas se reclaman dentro del juego**, igual que en
el pase normal:

1. Abre el **Season Terminal** en la Space Rig.
2. Activa la temporada en **Season Selection**.
3. Reclama las recompensas del pase y gasta el Scrip en la
   **Cosmetic Tree** para obtener las personalizaciones exclusivas de esa
   temporada, eligiendo ítem por ítem allí dentro.
4. Repite por temporada y vuelve a la temporada actual al final.

Si una temporada aparece en el editor como "ative 1x no jogo antes"
(actívala 1 vez en el juego antes), todavía no existe en tu guardado:
actívala una vez en la terminal, cierra el juego y abre el guardado de
nuevo en el editor.

**Consejo para la primera prueba:** completa solo una temporada (o pocos
ítems), entra al juego y confirma que reclamaste todo antes de desbloquear
el resto.

## Ejecutar desde el código fuente

Requiere **Python 3** (https://www.python.org/downloads/ — en Windows,
marca "Add python.exe to PATH" en la instalación). El editor usa **solo la
biblioteca estándar** (tkinter incluido): ninguna dependencia para
instalar.

- En Windows, haz doble clic en **`ABRIR_EDITOR.bat`**, o ejecuta:

  ```
  py -3 editor_eventos.py
  ```

- Uso por línea de comandos (opcional):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## Compilar el EXE

Con Python 3 y PyInstaller instalados (`pip install pyinstaller`), en la
carpeta del proyecto:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

El `--add-data` incrusta el catálogo en el ejecutable: al ejecutarse
congelado, el programa localiza el `catalogo_eventos.json` junto al propio
módulo (carpeta temporal de PyInstaller), así que el EXE funciona solo, sin
el JSON al lado. El resultado queda en `dist\DRG-Eventos-Editor.exe`.

## Seguridad del guardado

- Antes de escribir, el editor crea una **copia de seguridad automática**
  en la **misma carpeta del guardado**, con nombre
  `<tuSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav`. Cada guardado crea
  una copia nueva, sin borrar las anteriores. Para restaurar: cierra el
  juego, borra (o renombra) el guardado actual y renombra la copia de
  vuelta a `<tuSteamID>_Player.sav`.
- **Cierra el juego antes de guardar** en el editor.
- Si Steam Cloud pregunta qué archivo mantener al abrir el juego, elige el
  **local** (es el editado).
- Haz la primera prueba con pocos ítems y revisa en el juego antes de
  desbloquear el resto.

## Avisos y limitaciones honestas

- **Ítems de DLC de pago** (pinturas y armaduras) están etiquetados en la
  lista: el editor escribe el desbloqueo en el guardado, pero el juego
  puede exigir el DLC comprado en Steam para que el ítem aparezca y se
  equipe — sin el DLC, puede no aparecer. La StreamSuit 5000 es de socio
  de contenido (no se vende normalmente) y la Hospital Gown es interna de
  la enfermería, por lo que puede no equiparse normalmente.
- La pintura **Yuletide Elf** es el material por defecto del traje de elfo
  y no aparece en la lista de pinturas del juego normal (el traje no es
  pintable sin mod); solo aparece con el mod
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover).
- **Pendientes, fuera de la lista por no tener GUID verificado** en
  ninguna fuente pública: la armadura **Lifejacket** (Space Beach Party
  2023 — solo la wiki de Fandom la cita, sin vista previa; el anuncio
  oficial del evento solo cita sombreros y las extracciones de los
  archivos del juego no tienen el ítem, así que probablemente es un asset
  no lanzado) y la pintura del DLC **Rocked and Loaded**. Código adivinado
  no entra: un GUID erróneo puede ser ignorado por el juego o romper la
  pantalla que lista el ítem.
- El editor fue probado en copias de un guardado real (nada seleccionado =
  archivo idéntico; un ítem; varios; catálogo entero releído; reaplicar
  sin duplicar) y el EXE fue probado abriendo y guardando una copia. Aun
  así, **usa la copia de seguridad**: para eso existe.

## Créditos de las fuentes de GUID

Los GUIDs de los ítems vinieron de datos extraídos de los archivos del
juego, cruzados entre dos fuentes y validados contra un guardado real de
prueba (el hex del GUID corresponde a los bytes crudos en el guardado):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, extraído de assets cocinados UE4.27 del juego.
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`, extraído de los
  archivos del juego (versión 1.40).

Gracias a los autores de esas bases y a la comunidad de modding de DRG.

## Licencia

[MIT](LICENSE) — usa, modifica y comparte a voluntad, manteniendo el aviso
de copyright.

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
