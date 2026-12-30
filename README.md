**Português** | [English](README.en.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — editor de save do Deep Rock Galactic

Ao abrir, o editor pede para você escolher o idioma (13 línguas) e abre toda a interface na língua escolhida; a última escolha fica lembrada e destacada na tela inicial. Com `--lang <código>` dá para pular a tela de seleção.

Editor de save gratuito e de código aberto para o **Deep Rock Galactic**
(Steam/Windows) que libera cosméticos de evento, pinturas e armaduras
e completa o Performance Pass das temporadas anteriores — **escolhendo
item por item**, em abinhas expansíveis, sem precisar instalar nada
além do próprio programa.

> **Projeto de fã, sem afiliação com a Ghost Ship Games ou a Coffee
> Stain Publishing.** Deep Rock Galactic é marca dos seus respectivos
> donos. Use por sua conta e risco: editar save pode ter consequências
> imprevistas, por isso o editor faz backup automático antes de gravar
> (veja [Segurança do save](#segurança-do-save)).

![Aba Passe de Temporada](docs/preview-passe.png)

## O que ele faz

- **187 itens** em 11 abas expansíveis, cada item com checkbox para
  você escolher um por um (com busca por nome, "Selecionar todos" e
  "Limpar" como atalhos):
  - **Cosméticos de evento** — os que voltam todo ano e os que nunca
    mais voltam:
    - Aniversário (9, não volta), Eventos Steam (3, não volta) e
      Operation ROGUE CORE (1, a picareta Reclaimer, não volta)
    - Halloween (11), Yuletide/Natal (17), Festival Lunar (6),
      The Great Egg Hunt (7), Space Beach Party (6) e
      Oktoberfest/Rocktoberfest (8)
  - **Pinturas de Armadura (102)** — todas as pinturas de armadura do
    jogo, incluindo as de Natal/Yuletide e a Lederhosen.
  - **Armaduras (17 conjuntos)** — os frameworks de armadura das 4
    classes: MK1–MK6, Scale Brigade, os conjuntos de DLC e a Hospital
    Gown. Somando Yuletide Elf e Lederhosen (que já estão nas abas de
    evento), são **19 conjuntos mapeados** no total.
- **Passe de Temporada (Performance Pass + Scrip)** — aba que mostra
  cada temporada (1 a 7) com nível, Scrip e recompensas resgatadas
  lidos do seu save, e completa as temporadas que você marcar até o
  nível 100, deixando o Scrip no valor que você definir (padrão 100,
  que cobre a Cosmetic Tree inteira). Só aumenta: nada é removido nem
  reduzido, e a temporada atual vem desmarcada.
- **Status de cada item no seu save**: ✔ **Possui** (verde, travado),
  ◐ **Parcial** (laranja — conjunto que você só tem em algumas
  classes; marcar completa as que faltam) e ✘ **Não possui**
  (vermelho, pronto para marcar). Cada aba mostra quantos você já tem,
  tipo "possui 13 de 102".
- **Backup automático** com data e hora ao lado do save antes de
  qualquer gravação, e escrita que só adiciona o que falta:
  desmarcar um item nunca remove nada e reaplicar não duplica.

![Aba Armaduras](docs/preview-armaduras.png)

A lista completa, item a item, com origem e GUIDs, está em
[`CATALOGO.md`](CATALOGO.md); os dados que o programa usa ficam em
[`catalogo_eventos.json`](catalogo_eventos.json).

## Como usar (EXE da Release — recomendado)

1. Baixe o **`DRG-Eventos-Editor.exe`** na página de
   [Releases](../../releases) deste repositório e clique duas vezes
   nele. Não precisa instalar Python nem mais nada; é um programa
   único, sem dependências.
2. Como o EXE não tem assinatura digital, o Windows SmartScreen pode
   mostrar um aviso azul ("O Windows protegeu o seu PC"). Clique em
   **Mais informações** e depois em **Executar assim mesmo**. Alguns
   antivírus também estranham programas empacotados com PyInstaller;
   se o seu bloquear, libere o arquivo na quarentena dele.
3. Clique em **Abrir _Player.sav…** e escolha o seu save, que fica em
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`
   (arquivo `<seuSteamID>_Player.sav`).
4. Expanda as abinhas, marque os itens (e/ou as temporadas) que você
   quer, **feche o jogo** e clique em
   **SALVAR — Liberar selecionados** no canto inferior direito
   (Ctrl+S também salva).
5. Abra o jogo e confira no guarda-roupa (Wardrobe) de cada anão. Os
   itens do Bosco (Yuletide Special) aparecem na tela do Bosco, e as
   picaretas na tela de picareta.

## Passe de Temporada: o resgate é manual no jogo

Completar uma temporada no editor sobe o passe para o nível 100 e
ajusta o Scrip, mas **as recompensas são resgatadas dentro do jogo**,
igual ao passe normal:

1. Abra o **Season Terminal** na Space Rig.
2. Ative a temporada em **Season Selection**.
3. Resgate as recompensas do passe e gaste o Scrip na
   **Cosmetic Tree** para pegar as customizações exclusivas daquela
   temporada, escolhendo item a item lá dentro.
4. Repita por temporada e volte para a temporada atual no fim.

Se uma temporada aparecer no editor como "ative 1x no jogo antes", ela
ainda não existe no seu save: ative ela uma vez no terminal, feche o
jogo e abra o save de novo no editor.

**Dica de primeiro teste:** complete só uma temporada (ou poucos
itens), entre no jogo e confirme que resgatou tudo antes de liberar o
resto.

## Rodar do código-fonte

Requer **Python 3** (https://www.python.org/downloads/ — no Windows,
marque "Add python.exe to PATH" na instalação). O editor usa **só a
biblioteca padrão** (tkinter incluso): nenhuma dependência para
instalar.

- No Windows, clique duas vezes em **`ABRIR_EDITOR.bat`**, ou rode:

  ```
  py -3 editor_eventos.py
  ```

- Uso por linha de comando (opcional):

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## Compilar o EXE

Com Python 3 e PyInstaller instalados (`pip install pyinstaller`), na
pasta do projeto:

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

O `--add-data` embute o catálogo no executável: ao rodar congelado, o
programa localiza o `catalogo_eventos.json` ao lado do próprio módulo
(pasta temporária do PyInstaller), então o EXE funciona sozinho, sem o
JSON do lado. O resultado fica em `dist\DRG-Eventos-Editor.exe`.

## Segurança do save

- Antes de gravar, o editor cria um **backup automático** na **mesma
  pasta do save**, com nome
  `<seuSteamID>_Player.sav.backup-AAAAMMDD-HHMMSS.sav`. Cada salvamento
  cria um backup novo, sem apagar os antigos. Para restaurar: feche o
  jogo, apague (ou renomeie) o save atual e renomeie o backup de volta
  para `<seuSteamID>_Player.sav`.
- **Feche o jogo antes de salvar** no editor.
- Se a Steam Cloud perguntar qual arquivo manter ao abrir o jogo,
  escolha o **local** (é o editado).
- Faça o primeiro teste com poucos itens e confira no jogo antes de
  liberar o resto.

## Avisos e limitações honestas

- **Itens de DLC paga** (pinturas e armaduras) estão rotulados na
  lista: o editor grava o desbloqueio no save, mas o jogo pode exigir
  a DLC comprada na Steam para o item aparecer e equipar — sem a DLC,
  pode não aparecer. A StreamSuit 5000 é de parceiro de conteúdo (não
  vendida normalmente) e a Hospital Gown é interna da enfermaria,
  podendo não equipar normalmente.
- A pintura **Yuletide Elf** é o material padrão do traje de elfo e
  não aparece na lista de pinturas do jogo normal (o traje não é
  pintável sem mod); ela só aparece com o mod
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover).
- **Pendentes, fora da lista por não terem GUID verificado** em
  nenhuma fonte pública: a armadura **Lifejacket** (Space Beach Party
  2023 — só a wiki Fandom cita, sem preview; o anúncio oficial do
  evento só cita chapéus e as extrações dos arquivos do jogo não têm
  o item, então provavelmente é um asset não lançado) e a pintura da
  DLC **Rocked and Loaded**. Código chutado não entra: um GUID errado
  pode ser ignorado pelo jogo ou quebrar a tela que lista o item.
- O editor foi testado em cópias de um save real (nada selecionado =
  arquivo idêntico; um item; vários; catálogo inteiro relido;
  reaplicar sem duplicar) e o EXE foi testado abrindo e salvando uma
  cópia. Ainda assim, **use o backup**: é para isso que ele existe.

## Créditos das fontes de GUID

Os GUIDs dos itens vieram de dados extraídos dos arquivos do jogo,
cruzados entre duas fontes e validados contra um save real de teste
(o hex do GUID corresponde aos bytes crus no save):

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  — `game_data.json`, extraído de assets cozidos UE4.27 do jogo.
- `zXIJz999/Deep-Rock-Galactic-Save-Editor` — `items.tsv`, extraído
  dos arquivos do jogo (versão 1.40).

Obrigado aos autores dessas bases e à comunidade de modding do DRG.

## Licença

[MIT](LICENSE) — use, modifique e compartilhe à vontade, mantendo o
aviso de copyright.

## Novidades da v1.0.0

![versão](docs/badge-versao.svg) ![licença](docs/badge-licenca.svg) ![idiomas](docs/badge-idiomas.svg)

![Tela de idioma](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- **Aba Recursos** (primeira): créditos, Perk Points, minerais, ingredientes de cerveja, Error Cubes, Blank Matrix Cores e Data Cells. Gold/Nitra/Morkite são de missão e não ficam no save.
- Menu **Configurações > Idioma** troca a língua ao vivo, sem fechar e sem perder marcações; barra de menu clássica com atalhos (Ctrl+O, Ctrl+S, Ctrl+F).
- Aviso opcional de nova versão via GitHub Releases (desligável em Configurações); para ativar num fork, troque `REPO_GITHUB` em `editor_eventos.py`. EXE portátil, sem instalador. By: Fazziolli / MrHydras. Bandeiras: [flagcdn.com](https://flagpedia.net).
