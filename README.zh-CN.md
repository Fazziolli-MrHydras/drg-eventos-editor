[Português](README.md) | [English](README.en.md) | [Русский](README.ru.md) | **简体中文** | [한국어](README.ko.md) | [Español](README.es.md) | [हिन्दी](README.hi.md) | [العربية](README.ar.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [日本語](README.ja.md) | [Bahasa Indonesia](README.id.md) | [বাংলা](README.bn.md)

# DRG Eventos Editor — Deep Rock Galactic 存档编辑器

启动时，编辑器会让你选择语言（13 种语言），并以所选语言打开整个界面；上次的选择会被记住并在初始界面中突出显示。使用 `--lang <代码>` 可跳过选择界面。

一款免费、开源的 **Deep Rock Galactic**（Steam/Windows）存档编辑器，
可解锁活动外观、涂装和护甲，并补完往期赛季的 Performance Pass——
**逐件勾选**，在可展开的选项卡中操作，除了程序本身无需安装任何东西。

> **粉丝作品，与 Ghost Ship Games 或 Coffee Stain Publishing
> 无任何关联。** Deep Rock Galactic 是其各自所有者的商标。
> 使用风险自负：编辑存档可能带来意想不到的后果，因此编辑器在
> 写入前会自动备份（见[存档安全](#存档安全)）。

![Passe de Temporada（赛季通行证）选项卡](docs/preview-passe.png)

## 功能

- **187 件物品**，分布在 11 个可展开的选项卡中，每件物品都有复选框，
  可逐件勾选（支持按名称搜索，并有 “Selecionar todos”［“全选”］和
  “Limpar”［“清除”］快捷操作）：
  - **活动外观**——每年返场的和永不返场的：
    - Anniversary（9 件，不返场）、Steam Events（3 件，不返场）和
      Operation ROGUE CORE（1 件，即 Reclaimer 矿镐，不返场）
    - Halloween（11 件）、Yuletide/圣诞（17 件）、Lunar Festival
      （6 件）、The Great Egg Hunt（7 件）、Space Beach Party
      （6 件）和 Oktoberfest/Rocktoberfest（8 件）
  - **Pinturas de Armadura / 护甲涂装（102 件）**——游戏中全部护甲
    涂装，包括圣诞/Yuletide 涂装和 Lederhosen。
  - **Armaduras / 护甲（17 套）**——4 个职业的护甲框架：MK1–MK6、
    Scale Brigade、DLC 套装和 Hospital Gown。再加上 Yuletide Elf
    和 Lederhosen（已在活动选项卡中），总共**已映射 19 套**。
- **Passe de Temporada（Performance Pass + Scrip）**——该选项卡会
  显示每个赛季（1 到 7）的等级、Scrip 和已领取奖励（均从你的存档
  读取），并把你勾选的赛季补完到 100 级，同时把 Scrip 设为你指定的
  数值（默认 100，足够买下整棵 Cosmetic Tree）。只增不减：不会移除
  或减少任何东西，且当前赛季默认不勾选。
- **每件物品在你存档中的状态**：✔ **Possui**［“已拥有”］（绿色，
  已锁定）、◐ **Parcial**［“部分拥有”］（橙色——只有部分职业拥有的
  套装；勾选可补齐缺少的职业）和 ✘ **Não possui**［“未拥有”］
  （红色，可勾选）。每个选项卡都会显示你已拥有的数量，例如
  “possui 13 de 102”［“已拥有 102 件中的 13 件”］。
- 任何写入前都会在存档旁生成带日期和时间的**自动备份**，且写入只
  添加缺少的内容：取消勾选绝不会移除任何东西，重复应用也不会重复。

![Armaduras（护甲）选项卡](docs/preview-armaduras.png)

完整的逐件清单（含来源和 GUID）见 [`CATALOGO.md`](CATALOGO.md)；
程序使用的数据在 [`catalogo_eventos.json`](catalogo_eventos.json) 中。

## 使用方法（Release 中的 EXE——推荐）

1. 从本仓库的 [Releases](../../releases) 页面下载
   **`DRG-Eventos-Editor.exe`** 并双击运行。无需安装 Python 或其他
   任何东西；它是一个无依赖的单文件程序。
2. 由于该 EXE 没有数字签名，Windows SmartScreen 可能会显示蓝色
   警告（“Windows 已保护你的电脑”）。点击**更多信息**，然后点击
   **仍要运行**。某些杀毒软件也会对用 PyInstaller 打包的程序
   起疑；如果你的杀毒软件拦截了它，请将其从隔离区中放行。
3. 点击 **Abrir _Player.sav…**［“打开 _Player.sav…”］，选择你的
   存档，它位于
   `steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames\`
   （即 `<你的SteamID>_Player.sav` 文件）。
4. 展开选项卡，勾选你想要的物品（和/或赛季），**关闭游戏**，然后
   点击右下角的 **SALVAR — Liberar selecionados**
   ［“保存 — 解锁所选”］（Ctrl+S 也可以保存）。
5. 打开游戏，在每个矮人的 Wardrobe（衣柜）中查看。Bosco 的物品
   （Yuletide Special）出现在 Bosco 界面，矿镐出现在矿镐界面。

## 赛季通行证：奖励需在游戏内手动领取

在编辑器中补完一个赛季会把通行证升到 100 级并调整 Scrip，但
**奖励要在游戏内领取**，和正常通行证一样：

1. 在 Space Rig 上打开 **Season Terminal**。
2. 在 **Season Selection** 中激活该赛季。
3. 领取通行证奖励，并在 **Cosmetic Tree** 中花费 Scrip，逐件选取
   该赛季的专属外观。
4. 每个赛季重复上述步骤，最后切回当前赛季。

如果某个赛季在编辑器中显示为 “ative 1x no jogo antes”
［“请先在游戏内激活一次”］，说明它还不存在于你的存档中：先在终端
激活它一次，关闭游戏，再在编辑器中重新打开存档。

**首次测试建议：**只补完一个赛季（或少数几件物品），进入游戏确认
全部领取成功后，再解锁其余内容。

## 从源代码运行

需要 **Python 3**（https://www.python.org/downloads/ ——在 Windows
上安装时勾选 “Add python.exe to PATH”）。编辑器**仅使用标准库**
（包含 tkinter）：无需安装任何依赖。

- 在 Windows 上双击 **`ABRIR_EDITOR.bat`**，或运行：

  ```
  py -3 editor_eventos.py
  ```

- 命令行用法（可选）：

  ```
  py -3 editor_eventos.py --list
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --check
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --apply "Pumpkin King" "Party Hat - Year One"
  py -3 editor_eventos.py --save "C:\...\123_Player.sav" --season 1,2,3,4,6 --scrip 100
  ```

## 编译 EXE

在已安装 Python 3 和 PyInstaller（`pip install pyinstaller`）的
情况下，在项目文件夹中运行：

```
pyinstaller --onefile --windowed --name DRG-Eventos-Editor --add-data "catalogo_eventos.json;." editor_eventos.py
```

`--add-data` 会把目录数据嵌入可执行文件：以冻结方式运行时，程序
会在自身模块旁（PyInstaller 的临时文件夹）找到
`catalogo_eventos.json`，因此 EXE 可独立运行，旁边无需放 JSON。
结果生成在 `dist\DRG-Eventos-Editor.exe`。

## 存档安全

- 写入前，编辑器会在**存档所在的同一文件夹**中创建**自动备份**，
  文件名为 `<你的SteamID>_Player.sav.backup-YYYYMMDD-HHMMSS.sav`。
  每次保存都会新建一份备份，不会删除旧备份。恢复方法：关闭游戏，
  删除（或重命名）当前存档，再把备份重命名回
  `<你的SteamID>_Player.sav`。
- **在编辑器中保存前先关闭游戏。**
- 如果打开游戏时 Steam Cloud 询问保留哪个文件，请选择**本地**
  文件（那是编辑过的）。
- 首次测试只用少数几件物品，并在游戏内确认后，再解锁其余内容。

## 诚实的警告与限制

- **付费 DLC 物品**（涂装和护甲）在列表中有标注：编辑器会把解锁
  写入存档，但游戏可能要求在 Steam 上购买相应 DLC，物品才能出现
  并装备——没有 DLC，它可能不会出现。StreamSuit 5000 是内容合作
  伙伴物品（通常不出售），Hospital Gown 是医务舱内部物品，可能
  无法正常装备。
- **Yuletide Elf** 涂装是精灵套装的默认材质，不会出现在原版游戏的
  涂装列表中（不装模组时该套装不可涂装）；它只会配合
  [Cosmetic Restriction Remover](https://mod.io/g/drg/m/cosmetic-restriction-remover)
  模组出现。
- **待定物品，因在任何公开来源中都没有已验证的 GUID 而未列入**：
  **Lifejacket** 护甲（Space Beach Party 2023——只有 Fandom wiki
  提到它，且没有预览图；官方活动公告只提到了帽子，从游戏文件中
  提取的数据里也没有该物品，所以它很可能是未发布的资源）和 DLC
  **Rocked and Loaded** 的涂装。猜测的代码不会加入：错误的 GUID
  可能被游戏忽略，或导致列出该物品的界面崩溃。
- 编辑器已在真实存档的副本上测试（不选任何东西 = 文件完全一致；
  一件物品；多件物品；整个目录重新读取；重复应用不重复），EXE 也
  已测试打开并保存副本。即便如此，**请使用备份**：它就是为此而
  存在的。

## GUID 来源致谢

物品 GUID 来自从游戏文件中提取的数据，经两个来源交叉核对，并用
真实测试存档验证（GUID 的十六进制与存档中的原始字节一致）：

- [`Francy02/deep-rock-galactic-save-lab`](https://github.com/Francy02/deep-rock-galactic-save-lab)
  ——`game_data.json`，提取自游戏烹制后的 UE4.27 资源。
- `zXIJz999/Deep-Rock-Galactic-Save-Editor`——`items.tsv`，提取自
  游戏文件（1.40 版）。

感谢这些数据库的作者以及 DRG 模组社区。

## 许可证

[MIT](LICENSE)——可自由使用、修改和分享，但须保留版权声明。

## v1.0.0

![version](docs/badge-versao.svg) ![license](docs/badge-licenca.svg) ![languages](docs/badge-idiomas.svg)

![Language](docs/preview-idiomas.png)

![Editor](docs/preview-editor-novo.png)

- Resources tab (first): Credits, Perk Points, Croppa, Umanite, Jadiz, Magnite, Bismor, Enor Pearl, Phazyonite, Barley Bulb, Malt Star, Starch Nut, Yeast Cone, Error Cubes, Blank Matrix Cores, Data Cells. Gold/Nitra/Morkite: mission only, not in the save.
- Settings > Language: live switch, no restart, selections kept. Ctrl+O / Ctrl+S / Ctrl+F.
- Optional update notice (GitHub Releases; set `REPO_GITHUB` in `editor_eventos.py`). Portable EXE, no installer. By: Fazziolli / MrHydras. Flags: [flagcdn.com](https://flagpedia.net).
