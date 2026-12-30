#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DRG Eventos Editor — cosméticos de evento do Deep Rock Galactic.

Editor companheiro, escrito do zero, para liberar cosméticos gratuitos de
evento (os que voltam e os que nunca voltam) escolhendo um por um.
Não usa nenhuma biblioteca externa: só a biblioteca padrão do Python 3.

Como funciona: lê o save GVAS (_Player.sav), localiza as listas
CharacterSaves[].Vanity.UnLockedVanityItemIDs (GUIDs por personagem),
UnlockedPickaxeParts (set de GUIDs) e UnlockedItemSkins (mapa
item -> set de GUIDs de framework/paintjob, ex.: Bosco), insere apenas
os GUIDs marcados que
ainda não existem e recalcula counts/tamanhos de todas as propriedades
ancestrais. Antes de gravar no arquivo original, faz backup com data/hora.
Desmarcar um item nunca remove nada do save.
"""
import argparse
import re
import datetime
import json
import os
import shutil
import struct
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from idiomas import CODIGOS, IDIOMAS, traduzir  # noqa: E402
CATALOGO = os.path.join(AQUI, "catalogo_eventos.json")

VERSAO = "1.0.0"
# Repositorio oficial no GitHub, usado pelo aviso de nova versao
# (consulta a release mais recente; nunca baixa nem instala nada).
# Num fork, troque pelo seu usuario/repositorio e rebuilde o EXE.
REPO_GITHUB = "Fazziolli-MrHydras/drg-eventos-editor"
ANOES = ["Driller", "Engineer", "Gunner", "Scout"]

# Âncoras para identificar a classe de cada registro de personagem:
# GUIDs das armaduras MK5 (mesma fonte do catálogo). Se não der para
# detectar, assume a ordem Driller/Engineer/Gunner/Scout nos 4 primeiros.
# Performance Pass: 5.000 Performance Points por nível, 100 níveis.
# Completar uma temporada = XP 500.000 + Scrip (Tokens) suficiente; o
# resgate das recompensas e a Cosmetic Tree são manuais no Season
# Terminal do jogo (reativando a temporada). GUIDs das temporadas
# conferidos em game_data.json + items.tsv (+ fork do outro editor S1-S6).
XP_POR_NIVEL = 5000
XP_PASSE_COMPLETO = 500000
TEMPORADAS = [
    (1, "Rival Incursion", "A47D407EC0E4364892CE2E03DE7DF0B3"),
    (2, "Rival Escalation", "B860B55F1D1BB54D8EE2E41FDA9F5838"),
    (3, "Plaguefall", "D8810F6C76D374419AE6A18EF5B3BA26"),
    (4, "Critical Corruption", "0A3AE2198CA5B649B56E4E11D6762AC6"),
    (5, "Drilling Deeper", "82F3091744BBDE4DB1A0C6766C0716EF"),
    (6, "Relics of Hoxxes", "E1BF9763D4582E4FB4F6DE7F40554632"),
    (7, "Contingency Protocol", "FFBB9B9722B47B46B3E678CB06EBE1EC"),
]

# Recursos persistentes do save. Credits/PerkPoints sao IntProperty de
# topo; os demais vivem em Resources.OwnedResources, mapa GUID -> float
# (GUIDs conferidos no save de teste + definitions.py do fork
# AnthonyMichaelTDM, lido como referencia). Gold/Nitra/Morkite sao de
# missao e nao ficam no save. Dois GUIDs do mapa do save de teste
# (539D7B83...=118 e 2A712A97...=2) nao tem nome confirmado em fonte
# publica: ficam de fora, intocados.
# (chave, nome no jogo, guid ou None, teto)
RECURSOS = [
    ("creditos", "Credits", None, 999999999),
    ("perk_points", "Perk Points", None, 99999),
    ("croppa", "Croppa", "8AA7FB43293A0B49B8BE42FFE068A44C", 999999),
    ("umanite", "Umanite", "5F2BCF8347760A42A23B6EDC07C0941D", 999999),
    ("jadiz", "Jadiz", "22BC4F7D07D13E43BFCA81BD9C14B1AF", 999999),
    ("magnite", "Magnite", "AADED8766C227D408032AFD18D63561E", 999999),
    ("bismor", "Bismor", "AF0DC4FE8361BB48B32C92CC97E21DE7", 999999),
    ("enor_pearl", "Enor Pearl", "488D05146F5F754BA3D4610D08C0603E", 999999),
    ("phazyonite", "Phazyonite", "67668AAE828FDB48A9111E1B912DBFA4", 999999),
    ("barley_bulb", "Barley Bulb", "22DAA757AD7A8049891B17EDCC2FE098", 999999),
    ("malt_star", "Malt Star", "41EA550C1D46C54BBE2E9CA5A7ACCB06", 999999),
    ("starch_nut", "Starch Nut", "72312204E287BC41815540A0CF881280", 999999),
    ("yeast_cone", "Yeast Cone", "078548B93232C04085F892E084A74100", 999999),
    ("error_cubes", "Error Cubes", "5828652C9A5DE845A9E2E1B8B463C516", 999999),
    ("blank_cores", "Blank Matrix Cores",
     "A10CB2853871FB499AC854A1CDE2202C", 999999),
    ("data_cells", "Data Cells", "99FA526AD87748459498905A278693F6", 999999),
]
MINERAIS = ["croppa", "umanite", "jadiz", "magnite", "bismor",
            "enor_pearl", "phazyonite"]

ANCORAS_CLASSE = {
    "4A58EC12F780644C89EFAD844FE98E85": "Driller",    # MK5 Drill Suit
    "EEA60DFA8224F740AEF8A80E1F5DD9C4": "Engineer",   # MK5 Engineer Suit
    "E4DE0716E323FA41A5AFF226D806EDE2": "Gunner",     # MK5 Gunner Suit
    "B3F0D548AA88C34E9F484FE185075A4C": "Scout",      # MK5 Scout Suit
    "7C34048CE0E76346910AF701C9FCE639": "Driller",    # MK3 Drill Suit
    "2E441C2AA8A1A64A95B52191A5FDD215": "Engineer",   # MK3 Engineer Suit
    "A1D7C5E5CA296E4A81C4FDBEA1226EA8": "Gunner",     # MK3 Gunner Suit
    "30C4AFD7E386CB4891E21FA5164BC165": "Scout",      # MK3 Scout Suit
}


# ---------------------------------------------------------------- GVAS ---
class Leitor:
    def __init__(self, dados, off=0):
        self.d = dados
        self.off = off

    def i32(self):
        v = struct.unpack_from("<i", self.d, self.off)[0]
        self.off += 4
        return v

    def u8(self):
        v = self.d[self.off]
        self.off += 1
        return v

    def fstr(self):
        n = self.i32()
        if n > 0:
            s = self.d[self.off:self.off + n - 1].decode("utf-8", "replace")
            self.off += n
            return s
        if n < 0:
            s = self.d[self.off:self.off - n * 2 - 2].decode("utf-16le", "replace")
            self.off += -n * 2
            return s
        return ""


def ler_cabecalho(dados):
    if dados[:4] != b"GVAS":
        raise ValueError("Arquivo não é um save GVAS do Unreal (magic != GVAS).")
    r = Leitor(dados, 4)
    r.i32(); r.i32(); r.off += 6; r.i32(); r.fstr(); r.i32()
    for _ in range(r.i32()):
        r.off += 16; r.i32()
    classe = r.fstr()
    return classe, r.off


def ler_propriedade(r):
    nome = r.fstr()
    if nome in ("None", ""):
        return None
    tipo = r.fstr()
    size_off = r.off
    tamanho = r.i32()
    r.i32()  # array index
    extra = {}
    if tipo == "StructProperty":
        extra["struct"] = r.fstr(); r.off += 16
    elif tipo == "BoolProperty":
        extra["bool"] = r.u8()
    elif tipo in ("ByteProperty", "EnumProperty"):
        extra["enum"] = r.fstr()
    elif tipo == "ArrayProperty":
        extra["inner"] = r.fstr()
    elif tipo == "MapProperty":
        extra["key"] = r.fstr(); extra["value"] = r.fstr()
    elif tipo == "SetProperty":
        extra["inner"] = r.fstr()
    if r.u8():  # property guid presente
        r.off += 16
    return {"nome": nome, "tipo": tipo, "tamanho": tamanho,
            "size_off": size_off, "value_off": r.off, "extra": extra}


def ler_lista(dados, off):
    """Lê uma lista de propriedades terminada em None. Retorna (props, fim)."""
    r = Leitor(dados, off)
    props = []
    while True:
        p = ler_propriedade(r)
        if p is None:
            break
        props.append(p)
        r.off = p["value_off"] + p["tamanho"]
    return props, r.off


def mapa(props):
    return {p["nome"]: p for p in props}


class Save:
    """Localiza as estruturas de desbloqueio dentro do save."""

    def __init__(self, dados):
        self.dados = dados
        self.classe, off = ler_cabecalho(dados)
        if "FSDSaveGame" not in self.classe:
            raise ValueError(f"Classe inesperada no save: {self.classe}")
        topo, fim = ler_lista(dados, off)
        self.topo = mapa(topo)
        self.fim_propriedades = fim
        self._ler_personagens()
        self._ler_picaretas()
        self._ler_item_skins()
        self._ler_temporadas()
        self._ler_recursos()

    def _ler_personagens(self):
        cs = self.topo["CharacterSaves"]
        r = Leitor(self.dados, cs["value_off"])
        qtd = r.i32()
        inner = ler_propriedade(r)
        self.cs_prop = cs
        self.cs_inner = inner
        self.personagens = []
        off = inner["value_off"]
        for _ in range(qtd):
            filhos, fim = ler_lista(self.dados, off)
            fd = mapa(filhos)
            vanity = fd["Vanity"]
            vfilhos, _ = ler_lista(self.dados, vanity["value_off"])
            vd = mapa(vfilhos)
            arr = vd["UnLockedVanityItemIDs"]
            rr = Leitor(self.dados, arr["value_off"])
            cnt = rr.i32()
            ainner = ler_propriedade(rr)
            inicio = ainner["value_off"]
            guids = [self.dados[inicio + i * 16:inicio + (i + 1) * 16].hex().upper()
                     for i in range(cnt)]
            xp = struct.unpack_from("<i", self.dados, fd["XP"]["value_off"])[0]
            self.personagens.append({
                "xp": xp, "vanity_prop": vanity, "array_prop": arr,
                "array_inner": ainner, "count_off": arr["value_off"],
                "insert_off": inicio + cnt * 16, "guids": guids,
                "guid_set": set(guids),
            })
            off = fim
        self.classes = self._detectar_classes()

    def _detectar_classes(self):
        classes = []
        usadas = set()
        for i, p in enumerate(self.personagens):
            detectada = None
            for guid, anao in ANCORAS_CLASSE.items():
                if guid in p["guid_set"] and anao not in usadas:
                    detectada = anao
                    break
            if detectada is None and i < len(ANOES) and ANOES[i] not in usadas:
                detectada = ANOES[i]
            if detectada:
                usadas.add(detectada)
            classes.append(detectada)
        return classes

    def _ler_picaretas(self):
        prop = self.topo["UnlockedPickaxeParts"]
        remover, cnt = struct.unpack_from("<ii", self.dados, prop["value_off"])
        inicio = prop["value_off"] + 8
        guids = [self.dados[inicio + i * 16:inicio + (i + 1) * 16].hex().upper()
                 for i in range(cnt)]
        self.picaretas = {"prop": prop, "count_off": prop["value_off"] + 4,
                          "insert_off": inicio + cnt * 16, "guids": guids,
                          "guid_set": set(guids)}

    def _ler_item_skins(self):
        """UnlockedItemSkins: mapa GUID do item (arma/Bosco) -> struct
        com uma propriedade "Skins" (SetProperty de GUIDs de
        framework/paintjob)."""
        prop = self.topo.get("UnlockedItemSkins")
        if prop is None:
            self.item_skins = None
            return
        remover, cnt = struct.unpack_from("<ii", self.dados,
                                          prop["value_off"])
        entradas = {}
        off = prop["value_off"] + 8
        for _ in range(cnt):
            chave = self.dados[off:off + 16].hex().upper()
            filhos, fim = ler_lista(self.dados, off + 16)
            skins = mapa(filhos)["Skins"]
            srem, scnt = struct.unpack_from("<ii", self.dados,
                                            skins["value_off"])
            inicio = skins["value_off"] + 8
            guids = [self.dados[inicio + i * 16:inicio + (i + 1) * 16]
                     .hex().upper() for i in range(scnt)]
            entradas[chave] = {
                "skins_prop": skins, "count_off": skins["value_off"] + 4,
                "insert_off": inicio + scnt * 16, "guids": guids,
                "guid_set": set(guids)}
            off = fim
        self.item_skins = {"prop": prop,
                           "count_off": prop["value_off"] + 4,
                           "fim": prop["value_off"] + prop["tamanho"],
                           "cursor_fim": off, "entradas": entradas}

    def _ler_temporadas(self):
        """SeasonSave.Seasons: mapa GUID da temporada -> struct com
        XP (Performance Points), Tokens (Scrip) e RewardsClaimed.
        Temporada ausente do mapa = nunca ativada no jogo."""
        self.temporadas = {}
        self.temporada_ativa = None
        prop = self.topo.get("SeasonSave")
        if prop is None:
            return
        filhos, _ = ler_lista(self.dados, prop["value_off"])
        fd = mapa(filhos)
        if "ActiveSeason" in fd:
            self.temporada_ativa = struct.unpack_from(
                "<i", self.dados, fd["ActiveSeason"]["value_off"])[0]
        seasons = fd.get("Seasons")
        if seasons is None:
            return
        _remover, cnt = struct.unpack_from(
            "<ii", self.dados, seasons["value_off"])
        off = seasons["value_off"] + 8
        por_guid = {guid: (num, nome) for num, nome, guid in TEMPORADAS}
        for _ in range(cnt):
            chave_off = off
            guid = self.dados[off:off + 16].hex().upper()
            filhos, fim = ler_lista(self.dados, off + 16)
            sd = mapa(filhos)
            info = {"guid": guid, "chave_off": chave_off,
                    "xp": None, "tokens": None, "resgatados": None}
            if "XP" in sd:
                info["xp_off"] = sd["XP"]["value_off"]
                info["xp"] = struct.unpack_from(
                    "<i", self.dados, info["xp_off"])[0]
            if "Tokens" in sd:
                info["tokens_off"] = sd["Tokens"]["value_off"]
                info["tokens"] = struct.unpack_from(
                    "<i", self.dados, info["tokens_off"])[0]
            if "RewardsClaimed" in sd:
                try:
                    info["resgatados"] = self._contar_resgatados(
                        sd["RewardsClaimed"])
                except Exception:  # noqa: BLE001 - só leitura informativa
                    info["resgatados"] = None
            if guid in por_guid:
                num, nome = por_guid[guid]
                info["numero"], info["nome"] = num, nome
                self.temporadas[num] = info
            off = fim

    def _ler_recursos(self):
        """Credits/PerkPoints (int de topo) + OwnedResources (float)."""
        self.recursos = {}
        for chave, _nome, guid, _teto in RECURSOS:
            if chave == "creditos":
                prop = self.topo.get("Credits")
            elif chave == "perk_points":
                prop = self.topo.get("PerkPoints")
            else:
                prop = None
            if prop is not None:
                self.recursos[chave] = {
                    "valor": struct.unpack_from(
                        "<i", self.dados, prop["value_off"])[0],
                    "off": prop["value_off"], "tipo": "int"}
        self.recursos_mapa = None
        prop = self.topo.get("Resources")
        if prop is None:
            return
        filhos, _ = ler_lista(self.dados, prop["value_off"])
        fd = mapa(filhos)
        mapa_prop = fd.get("OwnedResources")
        if mapa_prop is None:
            return
        _remover, cnt = struct.unpack_from(
            "<ii", self.dados, mapa_prop["value_off"])
        por_guid = {guid: chave for chave, _n, guid, _t in RECURSOS if guid}
        off = mapa_prop["value_off"] + 8
        for _ in range(cnt):
            guid = self.dados[off:off + 16].hex().upper()
            if guid in por_guid:
                self.recursos[por_guid[guid]] = {
                    "valor": int(struct.unpack_from(
                        "<f", self.dados, off + 16)[0]),
                    "off": off + 16, "tipo": "float"}
            off += 20
        self.recursos_mapa = {
            "struct_prop": prop, "mapa_prop": mapa_prop,
            "count_off": mapa_prop["value_off"] + 4,
            "insert_off": mapa_prop["value_off"] + mapa_prop["tamanho"]}

    def _contar_resgatados(self, prop):
        r = Leitor(self.dados, prop["value_off"])
        qtd = r.i32()
        inner = ler_propriedade(r)
        off = inner["value_off"]
        resgatados = 0
        for _ in range(qtd):
            filhos, fim = ler_lista(self.dados, off)
            fd = mapa(filhos)
            normal = fd.get("NormalClaimed")
            if normal and normal["extra"].get("bool"):
                resgatados += 1
            off = fim
        return resgatados

    def inteiro(self, nome):
        return struct.unpack_from("<i", self.dados, self.topo[nome]["value_off"])[0]

    def resumo(self):
        return {
            "classe_save": self.classe,
            "creditos": self.inteiro("Credits"),
            "perk_points": self.inteiro("PerkPoints"),
            "personagens": [
                {"classe": self.classes[i], "xp": p["xp"],
                 "vanity_desbloqueados": len(p["guids"])}
                for i, p in enumerate(self.personagens)],
            "partes_picareta": len(self.picaretas["guids"]),
            "itens_com_skins": (len(self.item_skins["entradas"])
                                if self.item_skins else 0),
            "temporada_ativa": self.temporada_ativa,
            "temporadas": [
                {"numero": num, "nome": nome,
                 "xp": self.temporadas[num]["xp"],
                 "nivel": (self.temporadas[num]["xp"] // XP_POR_NIVEL
                           if self.temporadas[num]["xp"] is not None
                           else None),
                 "scrip": self.temporadas[num]["tokens"],
                 "resgatados": self.temporadas[num]["resgatados"]}
                for num, nome, _guid in TEMPORADAS
                if num in self.temporadas],
            "tamanho_bytes": len(self.dados),
        }


def carregar_catalogo(caminho=CATALOGO):
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def id_item(evento, item):
    return f"{evento}|{item['nome']}|{item['tipo']}"


def estado_itens(save, catalogo):
    """Para cada item do catálogo: já liberado em todos os destinos?"""
    por_classe = {}
    for i, classe in enumerate(save.classes):
        if classe:
            por_classe[classe] = save.personagens[i]
    estados = {}
    for ev in catalogo["eventos"]:
        for item in ev["itens"]:
            faltando = []
            if item["destino"] == "pickaxe":
                for g in item["guids"]:
                    if g["guid"] not in save.picaretas["guid_set"]:
                        faltando.append(g["guid"])
            elif item["destino"] == "item_skin":
                entrada = (save.item_skins["entradas"].get(item["chave"])
                           if save.item_skins else None)
                atuais = entrada["guid_set"] if entrada else set()
                for g in item["guids"]:
                    if g["guid"] not in atuais:
                        faltando.append(g["guid"])
            else:
                for g in item["guids"]:
                    for anao in g["anoes"]:
                        p = por_classe.get(anao)
                        if p is None or g["guid"] not in p["guid_set"]:
                            faltando.append((anao, g["guid"]))
            if item["destino"] == "vanity":
                total = sum(len(g["anoes"]) for g in item["guids"])
            else:
                total = len(item["guids"])
            estados[id_item(ev["evento"], item)] = {
                "liberado": not faltando, "faltando": faltando,
                "total": total,
                "parcial": bool(faltando) and len(faltando) < total}
    return estados


def aplicar(save, catalogo, selecionados):
    """
    Retorna (novos_bytes, relatorio). Só adiciona GUIDs que faltam;
    nunca remove nem duplica.
    """
    por_classe = {}
    for i, classe in enumerate(save.classes):
        if classe:
            por_classe[classe] = i
    # inserções: insert_off -> {"bytes": bytearray, "sizes": [size_off...],
    #                           "count_off": int, "count_delta": int}
    insercoes = {}
    adicionados = []

    def registrar(insert_off, guid_hex, size_offs, count_off,
                  count_delta=1, raw=None):
        ins = insercoes.setdefault(insert_off, {
            "bytes": bytearray(), "sizes": size_offs,
            "count_off": count_off, "count_delta": 0})
        ins["bytes"] += raw if raw is not None else bytes.fromhex(guid_hex)
        ins["count_delta"] += count_delta

    for ev in catalogo["eventos"]:
        for item in ev["itens"]:
            if id_item(ev["evento"], item) not in selecionados:
                continue
            if item["destino"] == "pickaxe":
                pic = save.picaretas
                for g in item["guids"]:
                    if g["guid"] in pic["guid_set"]:
                        continue
                    registrar(pic["insert_off"], g["guid"],
                              [pic["prop"]["size_off"]], pic["count_off"])
                    adicionados.append((item["nome"], "picareta", g["guid"]))
            elif item["destino"] == "item_skin":
                if not save.item_skins:
                    raise ValueError(
                        "Save sem UnlockedItemSkins; nao da para liberar "
                        f"{item['nome']}.")
                rotulo = item.get("destino_rotulo", "item")
                entrada = save.item_skins["entradas"].get(item["chave"])
                if entrada is None:
                    # Item ainda sem entrada no mapa: cria a entrada
                    # inteira (chave + struct Skins) no fim do mapa.
                    guids = [g["guid"] for g in item["guids"]]
                    registrar(save.item_skins["fim"], None,
                              [save.item_skins["prop"]["size_off"]],
                              save.item_skins["count_off"], count_delta=1,
                              raw=_entrada_skins_bytes(item["chave"], guids))
                    for guid in guids:
                        adicionados.append((item["nome"], rotulo, guid))
                else:
                    for g in item["guids"]:
                        if g["guid"] in entrada["guid_set"]:
                            continue
                        registrar(entrada["insert_off"], g["guid"], [
                            entrada["skins_prop"]["size_off"],
                            save.item_skins["prop"]["size_off"],
                        ], entrada["count_off"])
                        adicionados.append((item["nome"], rotulo, g["guid"]))
            else:
                for g in item["guids"]:
                    for anao in g["anoes"]:
                        idx = por_classe.get(anao)
                        if idx is None:
                            continue
                        p = save.personagens[idx]
                        if g["guid"] in p["guid_set"]:
                            continue
                        registrar(p["insert_off"], g["guid"], [
                            p["array_prop"]["size_off"],
                            p["array_inner"]["size_off"],
                            p["vanity_prop"]["size_off"],
                            save.cs_inner["size_off"],
                            save.cs_prop["size_off"],
                        ], p["count_off"])
                        adicionados.append((item["nome"], anao, g["guid"]))

    dados = bytearray(save.dados)
    # Da última inserção para a primeira: offsets anteriores não se movem.
    for insert_off in sorted(insercoes, reverse=True):
        ins = insercoes[insert_off]
        delta = len(ins["bytes"])
        for size_off in ins["sizes"]:
            atual = struct.unpack_from("<i", dados, size_off)[0]
            struct.pack_into("<i", dados, size_off, atual + delta)
        atual = struct.unpack_from("<i", dados, ins["count_off"])[0]
        struct.pack_into("<i", dados, ins["count_off"],
                         atual + ins["count_delta"])
        dados[insert_off:insert_off] = ins["bytes"]
    return bytes(dados), adicionados


def aplicar_temporadas(dados, save, selecao):
    """Completa temporadas do Performance Pass.

    selecao: {numero_da_temporada: scrip_alvo}. Escreve só dois int32
    no lugar por temporada (XP e Tokens), sem mudar tamanho nem counts:
    XP = max(atual, 500000) e Tokens = max(atual, alvo) — nunca reduz.
    Retorna (novos_bytes, mudancas). Temporada ausente do save é erro:
    precisa ser ativada uma vez no Season Terminal do jogo antes.
    """
    novos = bytearray(dados)
    mudancas = []
    for num in sorted(selecao):
        alvo = selecao[num]
        if not isinstance(alvo, int) or not 0 <= alvo <= 999:
            raise ValueError(f"Scrip-alvo inválido para a temporada {num}: "
                             f"{alvo!r} (use inteiro de 0 a 999).")
        info = save.temporadas.get(num)
        if info is None or info["xp"] is None or info["tokens"] is None:
            raise ValueError(
                f"Temporada {num} não está no save; ative ela uma vez no "
                "Season Terminal do jogo antes de completar pelo editor.")
        xp_novo = max(info["xp"], XP_PASSE_COMPLETO)
        tokens_novo = max(info["tokens"], alvo)
        if xp_novo != info["xp"]:
            struct.pack_into("<i", novos, info["xp_off"], xp_novo)
        if tokens_novo != info["tokens"]:
            struct.pack_into("<i", novos, info["tokens_off"], tokens_novo)
        if xp_novo != info["xp"] or tokens_novo != info["tokens"]:
            mudancas.append({
                "numero": num, "nome": info["nome"],
                "xp_antes": info["xp"], "xp_depois": xp_novo,
                "scrip_antes": info["tokens"], "scrip_depois": tokens_novo})
    return bytes(novos), mudancas


def _fstr_bytes(texto):
    b = texto.encode("utf-8") + b"\x00"
    return struct.pack("<i", len(b)) + b


def _entrada_skins_bytes(chave_hex, guids_hex):
    """Entrada nova do mapa UnlockedItemSkins: chave (GUID do item) +
    struct-valor com a propriedade Skins (set de GUIDs), terminada em
    None. Mesmo formato das entradas existentes no save."""
    valor_set = struct.pack("<ii", 0, len(guids_hex)) + b"".join(
        bytes.fromhex(g) for g in guids_hex)
    skins = (_fstr_bytes("Skins") + _fstr_bytes("SetProperty")
             + struct.pack("<ii", len(valor_set), 0)
             + _fstr_bytes("StructProperty") + b"\x00" + valor_set)
    return bytes.fromhex(chave_hex) + skins + _fstr_bytes("None")


def aplicar_recursos(dados, valores):
    """Grava valores finais de recursos. Retorna (novos_bytes, mudancas).

    valores: {chave: int}. Igual ao atual nao muda bytes. Recurso
    ausente do mapa e inserido (entrada nova GUID+float, contagem e
    tamanhos ancestrais ajustados). Reduzir e aplicado: e a escolha
    explicita de quem digitou. Reparseia os bytes recebidos, entao
    pode rodar depois de cosmeticos/Passe no mesmo SALVAR."""
    save = Save(dados)
    tetos = {c: teto for c, _n, _g, teto in RECURSOS}
    nomes = {c: n for c, n, _g, _t in RECURSOS}
    guids = {c: g for c, _n, g, _t in RECURSOS}
    for chave, valor in valores.items():
        if chave not in tetos:
            raise ValueError(f"Recurso desconhecido: {chave}")
        if not isinstance(valor, int) or not 0 <= valor <= tetos[chave]:
            raise ValueError(
                f"{nomes[chave]}: valor fora de 0..{tetos[chave]}: {valor}")
    novos = bytearray(dados)
    mudancas = []
    insercoes = []
    for chave, valor in valores.items():
        atual = save.recursos.get(chave)
        if atual is not None and atual["valor"] == valor:
            continue
        if atual is None:
            insercoes.append((chave, valor))
            mudancas.append({"chave": chave, "nome": nomes[chave],
                             "antes": 0, "depois": valor})
            continue
        fmt = "<i" if atual["tipo"] == "int" else "<f"
        struct.pack_into(fmt, novos, atual["off"], valor)
        mudancas.append({"chave": chave, "nome": nomes[chave],
                         "antes": atual["valor"], "depois": valor})
    if insercoes:
        if save.recursos_mapa is None:
            raise ValueError("Save sem Resources.OwnedResources.")
        info = save.recursos_mapa
        bloco = b"".join(bytes.fromhex(guids[c]) + struct.pack("<f", v)
                         for c, v in insercoes)
        novos[info["insert_off"]:info["insert_off"]] = bloco
        cnt = struct.unpack_from("<i", dados, info["count_off"])[0]
        struct.pack_into("<i", novos, info["count_off"], cnt + len(insercoes))
        for prop in (info["mapa_prop"], info["struct_prop"]):
            tamanho = struct.unpack_from("<i", dados, prop["size_off"])[0]
            struct.pack_into("<i", novos, prop["size_off"],
                             tamanho + len(bloco))
    return bytes(novos), mudancas


def validar(dados):
    """Reparseia o save e confere estrutura até o fim do arquivo."""
    save = Save(dados)
    resto = dados[save.fim_propriedades:]
    if resto != b"\x00\x00\x00\x00":
        raise ValueError(f"Cauda inesperada após as propriedades: {resto.hex()}")
    for p in save.personagens:
        esperado = p["array_inner"]["tamanho"]
        if esperado != len(p["guids"]) * 16:
            raise ValueError("Tamanho do array de vanity inconsistente.")
        if len(set(p["guids"])) != len(p["guids"]):
            raise ValueError("GUID duplicado na lista de vanity.")
    if len(set(save.picaretas["guids"])) != len(save.picaretas["guids"]):
        raise ValueError("GUID duplicado nas partes de picareta.")
    if save.item_skins:
        if save.item_skins["cursor_fim"] != save.item_skins["fim"]:
            raise ValueError("Mapa UnlockedItemSkins nao fecha no tamanho.")
        for chave, entrada in save.item_skins["entradas"].items():
            if entrada["skins_prop"]["tamanho"] != \
                    8 + len(entrada["guids"]) * 16:
                raise ValueError(
                    f"Tamanho do set Skins inconsistente ({chave}).")
            if len(set(entrada["guids"])) != len(entrada["guids"]):
                raise ValueError(
                    f"GUID duplicado no set Skins de {chave}.")
    return save


def gravar_com_backup(caminho, novos_bytes):
    carimbo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = f"{caminho}.backup-{carimbo}.sav"
    # Copia manual (nao shutil.copy2): o copy2 do Python 3.12 no Windows
    # usa CopyFile2, que nem todo ambiente implementa; ler/gravar os
    # bytes funciona em qualquer Windows e o resultado e identico.
    with open(caminho, "rb") as origem, open(backup, "wb") as destino:
        shutil.copyfileobj(origem, destino)
    try:
        shutil.copystat(caminho, backup)
    except OSError:
        pass
    tmp = caminho + ".tmp"
    with open(tmp, "wb") as f:
        f.write(novos_bytes)
    os.replace(tmp, caminho)
    return backup


# --------------------------------------------------------------- idioma ---
def caminho_preferencia_idioma():
    """Arquivo que lembra a última língua escolhida.

    Windows: %APPDATA%/DRG-Eventos-Editor/idioma.txt; Linux:
    $XDG_CONFIG_HOME ou ~/.config. Funciona no EXE onefile porque não
    depende da pasta temporária do PyInstaller. Se não der para gravar,
    o editor segue sem lembrar."""
    base = os.environ.get("APPDATA")
    if not base:
        base = os.environ.get("XDG_CONFIG_HOME") or os.path.join(
            os.path.expanduser("~"), ".config")
    return os.path.join(base, "DRG-Eventos-Editor", "idioma.txt")


def ler_preferencia_idioma():
    try:
        with open(caminho_preferencia_idioma(), encoding="utf-8") as f:
            codigo = f.read().strip()
        return codigo if codigo in CODIGOS else None
    except OSError:
        return None


def gravar_preferencia_idioma(codigo):
    try:
        caminho = caminho_preferencia_idioma()
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(codigo + "\n")
    except OSError:
        pass


def _caminho_preferencia(nome):
    return os.path.join(os.path.dirname(caminho_preferencia_idioma()), nome)


def _ler_preferencia(nome):
    try:
        with open(_caminho_preferencia(nome), encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return None


def _gravar_preferencia(nome, valor):
    try:
        caminho = _caminho_preferencia(nome)
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(valor + "\n")
    except OSError:
        pass


def ler_pasta_save():
    pasta = _ler_preferencia("pasta-save.txt")
    return pasta if pasta and os.path.isdir(pasta) else None


def gravar_pasta_save(pasta):
    if pasta:
        _gravar_preferencia("pasta-save.txt", pasta)


def ler_verificar_ao_abrir():
    return _ler_preferencia("verificar-atualizacoes.txt") != "0"


def gravar_verificar_ao_abrir(valor):
    _gravar_preferencia("verificar-atualizacoes.txt", "1" if valor else "0")


def detectar_pasta_savegames():
    """Acha FSD/Saved/SaveGames do DRG na Steam (sugestao inicial)."""
    rel = os.path.join("steamapps", "common", "Deep Rock Galactic",
                       "FSD", "Saved", "SaveGames")
    raizes = []
    if os.name == "nt":
        for var in ("ProgramFiles(x86)", "ProgramFiles"):
            base = os.environ.get(var)
            if base:
                raizes.append(os.path.join(base, "Steam"))
        raizes += [r"C:\Steam", r"D:\Steam", r"D:\SteamLibrary",
                   r"E:\SteamLibrary"]
    else:
        casa = os.path.expanduser("~")
        raizes += [os.path.join(casa, ".steam", "steam"),
                   os.path.join(casa, ".local", "share", "Steam")]
    # bibliotecas extras declaradas no libraryfolders.vdf
    for raiz in list(raizes):
        vdf = os.path.join(raiz, "steamapps", "libraryfolders.vdf")
        try:
            with open(vdf, encoding="utf-8", errors="ignore") as f:
                for caminho in re.findall(r'"path"\s+"([^"]+)"', f.read()):
                    raizes.append(caminho.replace("\\\\", "\\"))
        except OSError:
            pass
    for raiz in raizes:
        candidato = os.path.join(raiz, rel)
        if os.path.isdir(candidato):
            return candidato
    return None


def _tupla_versao(texto):
    numeros = re.findall(r"\d+", str(texto or ""))
    return tuple(int(n) for n in numeros[:3]) or (0,)


def consultar_ultima_release(abrir_url=None):
    """Consulta a release mais recente no GitHub.

    Retorna (tag, url) ou None (placeholder, rede fora, resposta
    inesperada). Nunca levanta excecao: quem chama decide se avisa."""
    if "SEU-USUARIO" in REPO_GITHUB:
        return None
    try:
        if abrir_url is None:
            import urllib.request
            pedido = urllib.request.Request(
                "https://api.github.com/repos/" + REPO_GITHUB
                + "/releases/latest",
                headers={"Accept": "application/vnd.github+json",
                         "User-Agent": "DRG-Eventos-Editor/" + VERSAO})
            abrir_url = lambda: urllib.request.urlopen(pedido, timeout=4)  # noqa: E731
        with abrir_url() as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))
        tag = dados.get("tag_name")
        url = dados.get("html_url") or (
            "https://github.com/" + REPO_GITHUB + "/releases")
        return (tag, url) if tag else None
    except Exception:  # noqa: BLE001 - rede fora = silencio
        return None


GRUPOS_TRADUZIDOS = {
    "Aniversário": "group_anniversary",
    "Eventos Steam": "group_steam_events",
    "Yuletide (Natal)": "group_yuletide",
    "Festival Lunar": "group_lunar",
    "Pinturas de Armadura": "group_paintjobs",
    "Armaduras": "group_armors",
}

TIPOS_TRADUZIDOS = {
    "pintura de armadura": "type_armor_paintjob",
    "headwear": "type_headwear",
    "armadura (framework)": "type_armor_framework",
    "pickaxe": "type_pickaxe",
    "armor": "type_armor",
    "tattoo": "type_tattoo",
    "framework do Bosco (+ paintjob)": "type_bosco",
}


def nome_grupo(t, evento):
    chave = GRUPOS_TRADUZIDOS.get(evento)
    return t(chave) if chave else evento


def nome_tipo(t, tipo):
    chave = TIPOS_TRADUZIDOS.get(tipo)
    return t(chave) if chave else tipo


def texto_origem(t, origem):
    """Traduz as origens genéricas do catálogo; o resto fica como está."""
    if not origem or origem == "origem não confirmada":
        return None
    fixas = {
        "DLC paga": "origin_dlc_paid",
        "DLC paga — pode exigir a DLC na Steam": "origin_dlc_may_require",
        "interna (medbay; não é desbloqueio normal)":
            "origin_internal_medbay_paint",
        "interna — enfermaria (medbay)": "origin_internal_medbay",
        "assignment Armor Hunt (rank)": "origin_assignment_armor_hunt",
        "padrão inicial (já vem liberada no jogo)":
            "origin_starting_default",
        "grátis — prestígio rank 100": "origin_free_prestige100",
        "DLC especial — Content Creator Partner": "origin_dlc_creator",
        "evento Oktoberfest/Rocktoberfest": "origin_event_oktoberfest",
    }
    if origem in fixas:
        return t(fixas[origem])
    if origem.startswith("evento Yuletide"):
        return t("origin_yuletide_elf_material")
    m = re.fullmatch(r"padrão da armadura (MK\d)", origem)
    if m:
        return t("origin_default_armor", mk=m.group(1))
    m = re.fullmatch(r"loja do jogo \(Accessory Shop\), rank (\d+)", origem)
    if m:
        return t("origin_shop_rank", rank=m.group(1))
    m = re.fullmatch(r"loja do jogo \(Accessory Shop\), Season (\d+)\+",
                     origem)
    if m:
        return t("origin_shop_season", season=m.group(1))
    return origem


# ------------------------------------------------------------------ GUI ---
def _centralizar(janela):
    janela.update_idletasks()
    w, h = janela.winfo_width(), janela.winfo_height()
    x = max(0, (janela.winfo_screenwidth() - w) // 2)
    y = max(0, (janela.winfo_screenheight() - h) // 3)
    janela.geometry(f"+{x}+{y}")


def _aplicar_icone(tk, janela):
    try:
        import icone
        imagem = tk.PhotoImage(data=icone.ICONE_PNG_B64)
        janela.iconphoto(True, imagem)
        janela._icone_ref = imagem  # segura a referencia
    except Exception:  # noqa: BLE001 - icone e cosmetico
        pass


def escolher_idioma():
    """Tela inicial profissional: grade alinhada de cartoes com bandeira.

    Retorna o codigo escolhido ou None se fechar sem escolher.
    A ultima escolha fica destacada (borda ambar + selo)."""
    import tkinter as tk

    import bandeiras
    import tema

    preferido = ler_preferencia_idioma()
    escolha = {"codigo": None}
    janela = tk.Tk()
    janela.title("DRG Eventos Editor — Language")
    _aplicar_icone(tk, janela)
    janela.configure(bg=tema.FUNDO)
    janela.resizable(False, False)

    cab = tk.Frame(janela, bg=tema.FUNDO)
    cab.pack(fill="x", padx=28, pady=(26, 4))
    tema.logo(cab, 46, fundo_pai=tema.FUNDO).pack(side="left")
    textos = tk.Frame(cab, bg=tema.FUNDO)
    textos.pack(side="left", padx=(14, 0))
    tk.Label(textos, text="DRG Eventos Editor", bg=tema.FUNDO,
             fg=tema.TEXTO, font=tema.fonte(tk, 19, "bold"),
             anchor="w").pack(anchor="w")
    tk.Label(textos,
             text="Selecione o idioma · Select language · "
                  "Выберите язык · 选择语言 · 언어 선택",
             bg=tema.FUNDO, fg=tema.TEXTO_MUTED,
             font=tema.fonte(tk, 10), anchor="w").pack(anchor="w")
    # linha divisoria ambar
    tk.Frame(janela, bg=tema.AMBAR, height=2).pack(
        fill="x", padx=28, pady=(14, 18))

    grade = tk.Frame(janela, bg=tema.FUNDO)
    grade.pack(padx=28)
    imagens = {}
    for codigo, nome in IDIOMAS:
        b64 = bandeiras.BANDEIRAS.get(codigo)
        imagens[codigo] = (tk.PhotoImage(data=b64) if b64 else None)
    # 3 colunas; 13 cartoes = 4 fileiras cheias + ultimo centralizado
    for i, (codigo, nome) in enumerate(IDIOMAS):
        def clicar(c=codigo):
            escolha["codigo"] = c
            gravar_preferencia_idioma(c)
            janela.destroy()
        cartao = tema.CartaoIdioma(
            grade, nome, imagens[codigo], clicar,
            preferido=(codigo == preferido), fundo_pai=tema.FUNDO)
        if i < 12:
            cartao.grid(row=i // 3, column=i % 3, padx=6, pady=6)
        else:
            cartao.grid(row=4, column=1, padx=6, pady=6)

    try:
        catalogo = carregar_catalogo()
        total = sum(len(ev["itens"]) for ev in catalogo["eventos"])
        abas = len(catalogo["eventos"]) + 2
    except Exception:  # noqa: BLE001 - rodape e so informativo
        total, abas = 187, 12
    tk.Label(janela,
             text=f"{total} itens · {abas} abas · 13 idiomas · "
                  "Rock and Stone!\nBy: Fazziolli / MrHydras · v"
                  + VERSAO,
             bg=tema.FUNDO, fg=tema.TEXTO_FRACO,
             font=tema.fonte(tk, 9)).pack(pady=(16, 20))
    _centralizar(janela)
    janela.mainloop()
    return escolha["codigo"]


def abrir_gui(idioma=None):
    if idioma is None:
        idioma = escolher_idioma()
        if idioma is None:
            return

    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    import bandeiras
    import tema

    def t(chave, **valores):
        return traduzir(estado["idioma"], chave, **valores)

    catalogo = carregar_catalogo()
    estado = {"caminho": None, "save": None, "vars": {}, "possui": set(),
              "grupos": [], "abertas": set(), "temp_vars": {},
              "scrip_vars": {}, "idioma": idioma, "marcados": set(),
              "temp_marcados": set(), "scrip_valores": {}, "busca": "",
              "busca_var": None, "atualizacao": None,
              "banner_fechado": False,
              "verificar_ao_abrir": ler_verificar_ao_abrir(),
              "recurso_vars": {}, "recurso_valores": {}}

    janela = tk.Tk()
    janela.title(t("window_title"))
    _aplicar_icone(tk, janela)
    janela.configure(bg=tema.FUNDO)
    janela.geometry("860x720")
    janela.minsize(680, 540)
    # Grade fixa: rodape tem linha propria; SALVAR nunca some.
    janela.columnconfigure(0, weight=1)

    primeira = {"valor": True}

    def construir():
        """Monta (ou remonta, ao trocar idioma) toda a interface."""
        # ------------------------------------------------------- barra de menu
        # Barra classica desenhada no tema (a nativa do tkinter destoa clara
        # no Windows), com dropdown de verdade: clique abre, Esc/clique
        # fora fecha, hover destaca, submenu de idiomas com bandeirinhas.
        imagens_bandeiras = {}
        for _codigo, _nome in IDIOMAS:
            _b64 = bandeiras.BANDEIRAS.get(_codigo)
            imagens_bandeiras[_codigo] = (tk.PhotoImage(data=_b64)
                                          if _b64 else None)
        menus_abertos = []

        def fechar_menus():
            while menus_abertos:
                painel = menus_abertos.pop()
                try:
                    painel.grab_release()
                except tk.TclError:
                    pass
                painel.destroy()

        def abrir_dropdown(x, y, itens, largura=230):
            """itens: dicts texto/comando/atalho/bandeira/marcado/submenu."""
            painel = tk.Toplevel(janela)
            painel.overrideredirect(True)
            painel.configure(bg=tema.BORDA)
            painel.geometry(f"+{x}+{y}")
            painel.attributes("-topmost", True)
            dentro = tk.Frame(painel, bg=tema.FUNDO_2)
            dentro.pack(padx=1, pady=1)
            menus_abertos.append(painel)

            def dentro_dos_paineis(px, py):
                for p in menus_abertos:
                    if (p.winfo_rootx() <= px <= p.winfo_rootx() + p.winfo_width()
                            and p.winfo_rooty() <= py
                            <= p.winfo_rooty() + p.winfo_height()):
                        return True
                return False

            def clique_global(evento):
                if not dentro_dos_paineis(evento.x_root, evento.y_root):
                    fechar_menus()
            painel.bind("<Button-1>", clique_global, add="+")
            painel.bind("<Escape>", lambda e: fechar_menus())

            for item in itens:
                if item.get("separador"):
                    tk.Frame(dentro, bg=tema.BORDA, height=1).pack(
                        fill="x", padx=10, pady=4)
                    continue
                linha = tk.Frame(dentro, bg=tema.FUNDO_2, width=largura,
                                 cursor="hand2")
                linha.pack(fill="x")
                linha.pack_propagate(False)
                linha.config(height=34)
                marca = tk.Label(linha, text="✓" if item.get("marcado") else "",
                                 bg=tema.FUNDO_2, fg=tema.AMBAR,
                                 font=tema.fonte(tk, 11, "bold"), width=2)
                marca.pack(side="left", padx=(6, 0))
                if item.get("bandeira") and imagens_bandeiras.get(item["bandeira"]):
                    bandeira_lbl = tk.Label(
                        linha, image=imagens_bandeiras[item["bandeira"]],
                        bg=tema.FUNDO_2)
                    bandeira_lbl.pack(side="left", padx=(2, 8))
                else:
                    bandeira_lbl = None
                rotulo = tk.Label(linha, text=item["texto"], bg=tema.FUNDO_2,
                                  fg=tema.TEXTO, font=tema.fonte(tk, 10),
                                  anchor="w")
                rotulo.pack(side="left", fill="x", expand=True)
                direita = None
                if item.get("submenu"):
                    direita = tk.Label(linha, text="▸", bg=tema.FUNDO_2,
                                       fg=tema.TEXTO_MUTED,
                                       font=tema.fonte(tk, 11))
                    direita.pack(side="right", padx=(0, 10))
                elif item.get("atalho"):
                    direita = tk.Label(linha, text=item["atalho"],
                                       bg=tema.FUNDO_2, fg=tema.TEXTO_FRACO,
                                       font=tema.fonte(tk, 9))
                    direita.pack(side="right", padx=(0, 12))
                pecas = [linha, marca, rotulo] + \
                    [w for w in (bandeira_lbl, direita) if w is not None]

                def hover(valor, pecas=pecas):
                    fundo = tema.PAINEL_2 if valor else tema.FUNDO_2
                    for w in pecas:
                        w.config(bg=fundo)

                def entrar(_e, item=item, linha=linha, hover=hover):
                    hover(True)
                    if item.get("submenu"):
                        # fecha submenu anterior, abre o novo ao lado
                        while len(menus_abertos) > 1:
                            extra = menus_abertos.pop()
                            extra.destroy()
                        abrir_dropdown(
                            painel.winfo_rootx() + painel.winfo_width() - 4,
                            linha.winfo_rooty(), item["submenu"](),
                            largura=240)
                        menus_abertos[-1].grab_set()

                def clicar(_e, item=item):
                    if item.get("submenu"):
                        return
                    comando = item.get("comando")
                    fechar_menus()
                    if comando:
                        comando()
                for w in pecas:
                    w.bind("<Enter>", entrar)
                    w.bind("<Leave>", lambda e, h=hover: h(False))
                    w.bind("<Button-1>", clicar)
            painel.update_idletasks()
            painel.grab_set()
            painel.focus_set()
            return painel

        def itens_idioma():
            return [{"texto": nome, "bandeira": codigo,
                     "marcado": codigo == estado["idioma"],
                     "comando": (lambda c=codigo: trocar_idioma(c))}
                    for codigo, nome in IDIOMAS]

        def sobre():
            total = sum(len(ev["itens"]) for ev in catalogo["eventos"])
            dlg = tk.Toplevel(janela)
            dlg.title(t("about_title"))
            dlg.configure(bg=tema.FUNDO)
            dlg.resizable(False, False)
            dlg.transient(janela)
            _aplicar_icone(tk, dlg)
            topo = tk.Frame(dlg, bg=tema.FUNDO)
            topo.pack(fill="x", padx=24, pady=(22, 6))
            tema.logo(topo, 54, fundo_pai=tema.FUNDO).pack(side="left")
            textos = tk.Frame(topo, bg=tema.FUNDO)
            textos.pack(side="left", padx=(14, 0))
            tk.Label(textos, text="DRG Eventos Editor", bg=tema.FUNDO,
                     fg=tema.TEXTO, font=tema.fonte(tk, 16, "bold"),
                     anchor="w").pack(anchor="w")
            tk.Label(textos,
                     text="v" + VERSAO + " · By: Fazziolli / MrHydras",
                     bg=tema.FUNDO, fg=tema.AMBAR,
                     font=tema.fonte(tk, 10, "bold"),
                     anchor="w").pack(anchor="w")
            corpo = (t("about_what") + "\n\n"
                     + t("about_body", total=total)
                     + "\nGUIDs: Francy02/deep-rock-galactic-save-lab"
                     + " · zXIJz999/Deep-Rock-Galactic-Save-Editor")
            tk.Label(dlg, text=corpo, bg=tema.FUNDO, fg=tema.TEXTO_MUTED,
                     font=tema.fonte(tk, 10), wraplength=420,
                     justify="left", anchor="w").pack(
                         fill="x", padx=24, pady=(8, 6))
            tema.Botao(dlg, "OK", comando=dlg.destroy, estilo="primario",
                       altura=36, fundo_pai=tema.FUNDO).pack(pady=(8, 20))
            dlg.update_idletasks()
            x = janela.winfo_rootx() + (janela.winfo_width()
                                        - dlg.winfo_width()) // 2
            y = janela.winfo_rooty() + (janela.winfo_height()
                                        - dlg.winfo_height()) // 3
            dlg.geometry(f"+{max(0, x)}+{max(0, y)}")
            dlg.grab_set()
            dlg.focus_set()

        barra_menu = tk.Frame(janela, bg=tema.FUNDO_2)
        barra_menu.grid(row=0, column=0, columnspan=2, sticky="ew")
        menus = [
            (t("menu_file"), lambda: [
                {"texto": t("menu_open"), "atalho": "Ctrl+O",
                 "comando": lambda: abrir()},
                {"texto": t("menu_save"), "atalho": "Ctrl+S",
                 "comando": lambda: aplicar_gui()},
                {"separador": True},
                {"texto": t("menu_exit"), "comando": janela.destroy},
            ]),
            (t("menu_edit"), lambda: [
                {"texto": t("menu_search"), "atalho": "Ctrl+F",
                 "comando": lambda: focar_busca()},
                {"separador": True},
                {"texto": t("select_all"),
                 "comando": lambda: marcar(True)},
                {"texto": t("clear"), "comando": lambda: marcar(False)},
            ]),
            (t("menu_settings"), lambda: [
                {"texto": t("menu_language"), "submenu": itens_idioma},
                {"separador": True},
                {"texto": t("menu_check_on_open"),
                 "marcado": estado["verificar_ao_abrir"],
                 "comando": alternar_verificacao},
            ]),
            (t("menu_help"), lambda: [
                {"texto": t("menu_check_updates"),
                 "comando": lambda: verificar_atualizacoes(manual=True)},
                {"texto": t("menu_about"), "comando": sobre},
            ]),
        ]
        for nome_menu, fabrica in menus:
            rotulo_menu = tk.Label(barra_menu, text=nome_menu, bg=tema.FUNDO_2,
                                   fg=tema.TEXTO, font=tema.fonte(tk, 10),
                                   padx=12, pady=5, cursor="hand2")
            rotulo_menu.pack(side="left")

            def abrir_menu(_e, rotulo_menu=rotulo_menu, fabrica=fabrica):
                if menus_abertos:
                    fechar_menus()
                    return
                rotulo_menu.config(bg=tema.PAINEL_2)
                abrir_dropdown(rotulo_menu.winfo_rootx(),
                               rotulo_menu.winfo_rooty()
                               + rotulo_menu.winfo_height(), fabrica(),
                               largura=300)
            rotulo_menu.bind("<Button-1>", abrir_menu)
            rotulo_menu.bind(
                "<Enter>", lambda e, r=rotulo_menu: r.config(bg=tema.PAINEL_2))
            rotulo_menu.bind(
                "<Leave>", lambda e, r=rotulo_menu: r.config(bg=tema.FUNDO_2))
        janela.bind("<Control-o>", lambda e: abrir())

        estilo = ttk.Style(janela)
        try:
            estilo.theme_use("clam")
        except tk.TclError:
            pass
        estilo.configure("Vertical.TScrollbar", background=tema.PAINEL_2,
                         troughcolor=tema.FUNDO, bordercolor=tema.FUNDO,
                         arrowcolor=tema.TEXTO_MUTED, relief="flat")
        estilo.map("Vertical.TScrollbar",
                   background=[("active", tema.BORDA_CLARA)])

        # ---------------------------------------------------------- cabecalho
        cab = tk.Frame(janela, bg=tema.FUNDO_2)
        cab.grid(row=1, column=0, columnspan=2, sticky="ew")
        tema.logo(cab, 42, fundo_pai=tema.FUNDO_2).pack(
            side="left", padx=(16, 12), pady=12)
        textos = tk.Frame(cab, bg=tema.FUNDO_2)
        textos.pack(side="left", fill="x", expand=True, pady=10)
        tk.Label(textos, text=t("window_title"), bg=tema.FUNDO_2,
                 fg=tema.TEXTO, font=tema.fonte(tk, 14, "bold"),
                 anchor="w").pack(anchor="w")
        rotulo_arquivo = tk.Label(textos, text=estado["caminho"] or t("no_save_open"),
                                  bg=tema.FUNDO_2, fg=tema.TEXTO_MUTED,
                                  font=tema.fonte(tk, 9), anchor="w")
        rotulo_arquivo.pack(anchor="w")
        botao_abrir = tema.Botao(cab, t("open_save_button"),
                                 comando=lambda: abrir(), estilo="primario",
                                 altura=40, fonte_tam=11,
                                 fundo_pai=tema.FUNDO_2)
        botao_abrir.pack(side="right", padx=16, pady=12)
        tema.Dica(tk, botao_abrir, t("tip_open"))
        tk.Frame(janela, bg=tema.AMBAR, height=2).grid(
            row=1, column=0, columnspan=2, sticky="sew")

        # ------------------------------------------- banner de atualizacao
        desloc = 0
        if estado["atualizacao"] and not estado["banner_fechado"]:
            desloc = 1
            tag, url = estado["atualizacao"]
            banner = tk.Frame(janela, bg="#3A2C14")
            banner.grid(row=2, column=0, columnspan=2, sticky="ew")
            tk.Frame(banner, bg=tema.AMBAR, width=4).pack(
                side="left", fill="y")
            tk.Label(banner, text=t("update_banner", versao=tag),
                     bg="#3A2C14", fg=tema.TEXTO,
                     font=tema.fonte(tk, 10, "bold")).pack(
                         side="left", padx=(12, 10), pady=8)
            tema.Botao(banner, t("update_open"),
                       comando=lambda: _abrir_url(url), estilo="primario",
                       altura=30, fonte_tam=10,
                       fundo_pai="#3A2C14").pack(side="left", pady=5)
            fechar = tk.Label(banner, text="✕", bg="#3A2C14",
                              fg=tema.TEXTO_MUTED,
                              font=tema.fonte(tk, 12, "bold"),
                              cursor="hand2", padx=12)
            fechar.pack(side="right")
            fechar.bind("<Button-1>", lambda e: fechar_banner())
        for _linha in range(6):
            janela.rowconfigure(_linha,
                                weight=1 if _linha == 3 + desloc else 0)

        # ------------------------------------------------------------- toolbar
        barra = tk.Frame(janela, bg=tema.FUNDO)
        barra.grid(row=2 + desloc, column=0, columnspan=2, sticky="ew",
                   padx=16, pady=(12, 4))
        tk.Label(barra, text=t("search_label"), bg=tema.FUNDO,
                 fg=tema.TEXTO_MUTED,
                 font=tema.fonte(tk, 10, "bold")).pack(side="left")
        busca_var = tk.StringVar(value=estado["busca"])
        estado["busca_var"] = busca_var
        busca = tk.Entry(barra, textvariable=busca_var, bg=tema.FUNDO_2,
                         fg=tema.TEXTO, insertbackground=tema.AMBAR,
                         relief="flat", font=tema.fonte(tk, 11),
                         highlightthickness=1, highlightbackground=tema.BORDA,
                         highlightcolor=tema.AMBAR)
        busca.pack(side="left", fill="x", expand=True, padx=(6, 12), ipady=7)
        tema.Dica(tk, busca, t("tip_search"))
        janela.bind("<Control-f>", lambda e: busca.focus_set())
        estado["focar_busca"] = busca.focus_set
        tema.Botao(barra, t("select_all"), comando=lambda: marcar(True),
                   altura=34, fundo_pai=tema.FUNDO).pack(side="left")
        tema.Botao(barra, t("clear"), comando=lambda: marcar(False),
                   altura=34, fundo_pai=tema.FUNDO).pack(side="left", padx=6)
        tema.Botao(barra, t("expand_tabs"),
                   comando=lambda: expandir_todas(True),
                   altura=34, estilo="fantasma",
                   fundo_pai=tema.FUNDO).pack(side="left")
        tema.Botao(barra, t("collapse"),
                   comando=lambda: expandir_todas(False),
                   altura=34, estilo="fantasma",
                   fundo_pai=tema.FUNDO).pack(side="left", padx=(6, 0))

        # --------------------------------------------------------------- lista
        canvas = tk.Canvas(janela, bg=tema.FUNDO, highlightthickness=0)
        rolagem = ttk.Scrollbar(janela, orient="vertical", command=canvas.yview)
        lista = tk.Frame(canvas, bg=tema.FUNDO)
        lista.bind("<Configure>",
                   lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        janela_lista = canvas.create_window((0, 0), window=lista, anchor="nw")
        canvas.configure(yscrollcommand=rolagem.set)
        canvas.bind("<Configure>",
                    lambda e: canvas.itemconfigure(janela_lista, width=e.width))
        canvas.grid(row=3 + desloc, column=0, sticky="nsew", padx=(16, 4), pady=8)
        rolagem.grid(row=3 + desloc, column=1, sticky="ns", pady=8, padx=(0, 8))

        def _roda_mouse(evento):
            delta = evento.delta
            if delta:
                canvas.yview_scroll(int(-delta / 120) or (-1 if delta > 0 else 1),
                                    "units")
            elif evento.num == 4:
                canvas.yview_scroll(-1, "units")
            elif evento.num == 5:
                canvas.yview_scroll(1, "units")
        canvas.bind_all("<MouseWheel>", _roda_mouse)
        canvas.bind_all("<Button-4>", _roda_mouse)
        canvas.bind_all("<Button-5>", _roda_mouse)

        # -------------------------------------------------------------- rodape
        tk.Frame(janela, bg=tema.BORDA, height=1).grid(
            row=4 + desloc, column=0, columnspan=2, sticky="new")
        rodape = tk.Frame(janela, bg=tema.FUNDO_2)
        rodape.grid(row=4 + desloc, column=0, columnspan=2, sticky="ew")
        coluna_status = tk.Frame(rodape, bg=tema.FUNDO_2)
        coluna_status.pack(side="left", fill="x", expand=True,
                           padx=16, pady=10)
        status = tk.Label(coluna_status, text=t("footer_initial"),
                          bg=tema.FUNDO_2, fg=tema.TEXTO_MUTED,
                          font=tema.fonte(tk, 10), wraplength=460,
                          justify="left", anchor="w")
        status.pack(anchor="w")
        tk.Label(coluna_status,
                 text="By: Fazziolli / MrHydras · v" + VERSAO,
                 bg=tema.FUNDO_2, fg=tema.TEXTO_FRACO,
                 font=tema.fonte(tk, 8)).pack(anchor="w", pady=(2, 0))
        botao_salvar = tema.Botao(rodape, t("save_button"),
                                  comando=lambda: aplicar_gui(),
                                  estilo="primario", altura=46,
                                  fonte_tam=12, fundo_pai=tema.FUNDO_2)
        botao_salvar.pack(side="right", padx=16, pady=10)
        tema.Dica(tk, botao_salvar, t("tip_save"))
        janela.bind("<Control-s>", lambda e: aplicar_gui())

        # ------------------------------------------------------ pecas da lista
        def cabecalho_grupo(caixa, grupo):
            """Cabecalho clicavel do cartao do grupo, redesenhado ao resize."""
            cab_canvas = tk.Canvas(caixa, height=52, bg=tema.PAINEL,
                                   highlightthickness=0, cursor="hand2",
                                   takefocus=1)
            cab_canvas.pack(fill="x")
            grupo["cabecalho"] = cab_canvas
            grupo["_hover_cab"] = False

            def desenhar(_evento=None):
                c = cab_canvas
                w = max(c.winfo_width(), 200)
                c.delete("all")
                face = tema.PAINEL_2 if grupo["_hover_cab"] else tema.PAINEL
                # cartao com sombra: face arredondada sobre o fundo da lista
                tema.ret_arredondado(c, 2, 4, w - 2, 50, 12,
                                     fill=tema.SOMBRA, outline="")
                tema.ret_arredondado(c, 1, 1, w - 3, 47, 12, fill=face,
                                     outline=tema.BORDA, width=1)
                # faixa ambar a esquerda quando aberto
                if grupo["aberta"]:
                    tema.ret_arredondado(c, 1, 10, 6, 38, 3, fill=tema.AMBAR,
                                         outline="")
                seta = "▼" if grupo["aberta"] else "▶"
                c.create_text(20, 24, text=seta, font=tema.fonte(tk, 11, "bold"),
                              fill=tema.AMBAR, anchor="w")
                if grupo["selo"]:
                    c.create_text(42, 17, text=grupo["titulo"],
                                  font=tema.fonte(tk, 12, "bold"),
                                  fill=tema.TEXTO, anchor="w")
                    c.create_text(42, 36, text=grupo["selo"],
                                  font=tema.fonte(tk, 9),
                                  fill=tema.TEXTO_MUTED, anchor="w")
                else:
                    c.create_text(42, 24, text=grupo["titulo"],
                                  font=tema.fonte(tk, 12, "bold"),
                                  fill=tema.TEXTO, anchor="w")
                # pill de contagem a direita
                import tkinter.font as tkfont
                f = tema.fonte(tk, 9, "bold")
                largura_pill = tkfont.Font(font=f).measure(grupo["resumo"]) + 22
                x2 = w - 14
                tema.ret_arredondado(c, x2 - largura_pill, 13, x2, 35, 11,
                                     fill=tema.CINZA_FUNDO, outline="")
                c.create_text(x2 - largura_pill / 2, 24, text=grupo["resumo"],
                              font=f, fill=tema.TEXTO)
                # "Selecionar todos" da aba: texto + caixinha a direita do
                # titulo, antes da pill. So nas abas de itens (Recursos e
                # Passe nao sao listas de itens e ficam sem).
                grupo["_regiao_sel"] = None
                if grupo.get("selecionar_todos"):
                    ids = grupo.get("ids", [])
                    selecionaveis = [i for i in ids
                                     if i not in estado["possui"]]
                    marcados = sum(1 for i in selecionaveis
                                   if estado["vars"].get(i) is not None
                                   and estado["vars"][i].get())
                    ativo = estado["save"] is not None and bool(selecionaveis)
                    tudo = bool(ids) and not selecionaveis or (
                        bool(selecionaveis) and marcados == len(selecionaveis))
                    parcial = 0 < marcados < len(selecionaveis)
                    f_sel = tema.fonte(tk, 10)
                    texto_sel = t("select_all")
                    largura_texto = tkfont.Font(font=f_sel).measure(texto_sel)
                    caixa_x2 = x2 - largura_pill - 16
                    caixa_x1 = caixa_x2 - 20
                    texto_x2 = caixa_x1 - 8
                    grupo["_regiao_sel"] = (texto_x2 - largura_texto - 6, 9,
                                            caixa_x2 + 6, 39)
                    cor_texto = (tema.TEXTO if ativo else tema.TEXTO_FRACO)
                    if grupo.get("_hover_sel") and ativo:
                        cor_texto = tema.AMBAR_CLARO
                    c.create_text(texto_x2, 24, text=texto_sel, font=f_sel,
                                  fill=cor_texto, anchor="e")
                    if tudo:
                        face = tema.AMBAR if ativo else "#8a6a2a"
                        borda = tema.AMBAR_ESCURO if ativo else "#6e5622"
                    elif parcial:
                        face = tema.PAINEL_2
                        borda = tema.AMBAR
                    else:
                        face = tema.FUNDO_2
                        borda = (tema.AMBAR if grupo.get("_hover_sel")
                                 and ativo else tema.BORDA_CLARA)
                    tema.ret_arredondado(c, caixa_x1, 14, caixa_x2, 34, 6,
                                         fill=face, outline=borda, width=1)
                    cx, cy = (caixa_x1 + caixa_x2) / 2, 24
                    if tudo:
                        c.create_line(cx - 5, cy, cx - 1, cy + 4,
                                      cx + 5, cy - 5,
                                      fill=(tema.SOBRE_AMBAR if ativo
                                            else "#e8dcc0"),
                                      width=2, capstyle="round",
                                      joinstyle="round")
                    elif parcial:
                        c.create_line(cx - 5, cy, cx + 5, cy,
                                      fill=tema.AMBAR, width=2,
                                      capstyle="round")

            def alternar_grupo():
                """Marca/desmarca todos os selecionaveis DESTA aba.

                Vale para a aba inteira mesmo com busca ativa (mesmo
                criterio do botao global). Possui continua travado.
                """
                if estado["save"] is None:
                    return
                selecionaveis = [i for i in grupo.get("ids", [])
                                 if i not in estado["possui"]]
                if not selecionaveis:
                    return
                tudo = all(estado["vars"][i].get() for i in selecionaveis)
                for iid in selecionaveis:
                    estado["vars"][iid].set(not tudo)

            def clicar_cabecalho(evento):
                regiao = grupo.get("_regiao_sel")
                if regiao and regiao[0] <= evento.x <= regiao[2] \
                        and regiao[1] <= evento.y <= regiao[3]:
                    alternar_grupo()
                else:
                    alternar_aba(grupo)

            grupo["desenhar_cabecalho"] = desenhar
            cab_canvas.bind("<Configure>", desenhar)
            cab_canvas.bind("<Button-1>", clicar_cabecalho)
            cab_canvas.bind("<Return>", lambda e: alternar_aba(grupo))
            cab_canvas.bind("<space>", lambda e: alternar_aba(grupo))

            def hover(valor):
                grupo["_hover_cab"] = valor
                if not valor:
                    grupo["_hover_sel"] = False
                desenhar()

            def movimento(evento):
                regiao = grupo.get("_regiao_sel")
                dentro = bool(regiao and regiao[0] <= evento.x <= regiao[2]
                              and regiao[1] <= evento.y <= regiao[3])
                if dentro != grupo.get("_hover_sel", False):
                    grupo["_hover_sel"] = dentro
                    desenhar()
            cab_canvas.bind("<Enter>", lambda e: hover(True))
            cab_canvas.bind("<Leave>", lambda e: hover(False))
            cab_canvas.bind("<Motion>", movimento)
            return cab_canvas

        def linha_item(corpo, var, nome, meta, rotulo, cor, cor_fundo,
                       travado=False):
            linha = tk.Frame(corpo, bg=tema.PAINEL)
            linha.pack(fill="x", padx=10)
            chk = tema.Checkbox(linha, var, fundo_pai=tema.PAINEL,
                                travado=travado)
            chk.pack(side="left", padx=(8, 10), pady=9)
            textos = tk.Frame(linha, bg=tema.PAINEL)
            textos.pack(side="left", fill="x", expand=True, pady=6)
            nome_lbl = tk.Label(textos, text=nome, bg=tema.PAINEL,
                                fg=tema.TEXTO if not travado else tema.TEXTO_MUTED,
                                font=tema.fonte(tk, 11, "bold"), anchor="w")
            nome_lbl.pack(anchor="w")
            meta_lbl = None
            if meta:
                meta_lbl = tk.Label(textos, text=meta, bg=tema.PAINEL,
                                    fg=tema.TEXTO_FRACO,
                                    font=tema.fonte(tk, 9), anchor="w")
                meta_lbl.pack(anchor="w")
            selo = tema.pill(linha, rotulo, cor, cor_fundo, fundo_pai=tema.PAINEL)
            selo.pack(side="right", padx=(8, 10))
            # clicar no nome/meta tambem alterna (alvo generoso)
            if not travado:
                for w in (linha, textos, nome_lbl, meta_lbl):
                    if w is not None:
                        w.bind("<Button-1>", lambda e: chk.alternar())
                        w.config(cursor="hand2")
            # hover suave da linha inteira
            pecas = [linha, textos, nome_lbl] + ([meta_lbl] if meta_lbl else [])

            def hover(valor):
                fundo = tema.PAINEL_2 if valor else tema.PAINEL
                for w in pecas:
                    w.config(bg=fundo)
                chk.canvas.config(bg=fundo)
                chk.fundo_pai = fundo
                selo.config(bg=fundo)
            for w in pecas:
                w.bind("<Enter>", lambda e: hover(True))
                w.bind("<Leave>", lambda e: hover(False))
            # divisor fino entre linhas
            tk.Frame(corpo, bg=tema.BORDA, height=1).pack(fill="x", padx=18)
            return linha

        def cores_status(tipo):
            return {
                "possui": (tema.VERDE, tema.VERDE_FUNDO),
                "parcial": (tema.LARANJA, tema.LARANJA_FUNDO),
                "nao": (tema.VERMELHO, tema.VERMELHO_FUNDO),
                "neutro": (tema.TEXTO_MUTED, tema.CINZA_FUNDO),
            }[tipo]

        def montar_lista():
            """Cartoes expansíveis: um por evento, clique para abrir/fechar."""
            for filho in lista.winfo_children():
                filho.destroy()
            estado["vars"] = {}
            estado["possui"] = set()
            estado["grupos"] = []
            estado["temp_vars"] = {}
            estado["scrip_vars"] = {}
            estado["recurso_vars"] = {}
            estados = (estado_itens(estado["save"], catalogo)
                       if estado["save"] else {})
            montar_aba_recursos()
            for ev in catalogo["eventos"]:
                if ev.get("selo") == "todas as pinturas de armadura":
                    selo = t("selo_all_paintjobs")
                elif ev.get("selo"):
                    selo = t("selo_all_armors")
                else:
                    selo = ""  # sem selo volta/nao volta: lista limpa
                grupo = {"evento": ev["evento"], "linhas": [], "ids": [],
                         "selecionar_todos": True,
                         "aberta": ev["evento"] in estado["abertas"],
                         "titulo": nome_grupo(t, ev["evento"]), "selo": selo,
                         "resumo": ""}
                caixa = tk.Frame(lista, bg=tema.FUNDO)
                caixa.pack(fill="x", pady=(10, 0))
                grupo["caixa"] = caixa
                cabecalho_grupo(caixa, grupo)
                corpo = tk.Frame(caixa, bg=tema.PAINEL)
                grupo["corpo"] = corpo
                possui_no_evento = 0
                for item in ev["itens"]:
                    iid = id_item(ev["evento"], item)
                    ja = bool(estados.get(iid, {}).get("liberado", False))
                    if ja:
                        possui_no_evento += 1
                        estado["possui"].add(iid)
                    var = tk.BooleanVar(value=ja or iid in estado["marcados"])
                    estado["vars"][iid] = var
                    grupo["ids"].append(iid)
                    # caixinha do cabecalho reflete qualquer mudanca na aba
                    var.trace_add(
                        "write",
                        lambda *_a, g=grupo: g.get("desenhar_cabecalho")
                        and g["desenhar_cabecalho"]())
                    meta = nome_tipo(t, item["tipo"])
                    if item.get("ano"):
                        meta += f" · {item['ano']}"
                    origem = texto_origem(t, item.get("origem"))
                    if origem:
                        meta += f"  —  {origem}"
                    if estado["save"] is None:
                        rotulo, tipo_status = t("open_save_to_see"), "neutro"
                    elif ja:
                        rotulo, tipo_status = t("owned"), "possui"
                    elif estados.get(iid, {}).get("parcial"):
                        e = estados[iid]
                        rotulo = t("partial",
                                   x=e["total"] - len(e["faltando"]),
                                   y=e["total"])
                        tipo_status = "parcial"
                    else:
                        rotulo, tipo_status = t("not_owned"), "nao"
                    cor, cor_fundo = cores_status(tipo_status)
                    linha = linha_item(corpo, var, item["nome"], meta, rotulo,
                                       cor, cor_fundo, travado=ja)
                    grupo["linhas"].append(
                        (linha, f"{ev['evento']} {item['nome']} {item['tipo']} "
                                f"{item.get('origem', '')}".lower()))
                total = len(ev["itens"])
                if estado["save"] is None:
                    grupo["resumo"] = (t("items_one", n=total) if total == 1
                                       else t("items_many", n=total))
                else:
                    grupo["resumo"] = t("owns_x_of_y", x=possui_no_evento,
                                        y=total)
                estado["grupos"].append(grupo)
                desenhar_aba(grupo)
            montar_aba_temporadas()
            tk.Frame(lista, bg=tema.FUNDO, height=14).pack(fill="x")

        def montar_aba_recursos():
            """Primeira aba: creditos, minerais e ingredientes editaveis."""
            grupo = {"evento": "__recursos__", "linhas": [],
                     "aberta": "__recursos__" in estado["abertas"],
                     "titulo": t("group_resources"), "selo": "",
                     "resumo": t("resources_summary", n=len(RECURSOS))}
            caixa = tk.Frame(lista, bg=tema.FUNDO)
            caixa.pack(fill="x", pady=(10, 0))
            grupo["caixa"] = caixa
            cabecalho_grupo(caixa, grupo)
            corpo = tk.Frame(caixa, bg=tema.PAINEL)
            grupo["corpo"] = corpo
            ajuda = tk.Label(corpo, wraplength=720, justify="left",
                             text=t("resources_help"),
                             bg=tema.PAINEL, fg=tema.TEXTO_MUTED,
                             font=tema.fonte(tk, 9))
            ajuda.pack(fill="x", padx=18, pady=(10, 6))
            grupo["linhas"].append(
                (ajuda, "recursos creditos minerais gold nitra morkite"))
            nomes_trad = {"creditos": t("res_credits"),
                          "perk_points": t("res_perk"),
                          "phazyonite": t("res_phazyonite"),
                          "error_cubes": t("res_error"),
                          "blank_cores": t("res_blank_cores"),
                          "data_cells": t("res_data")}
            save = estado["save"]
            # "Adicione minerais com: [200] [Adicionar]" — cada clique soma
            # o valor da caixinha a TODOS os campos abaixo, menos Creditos
            # (inclui Perk Points, ingredientes, cores e Data Cells).
            # So muda a tela; gravar continua sendo o SALVAR com backup.
            linha_add = tk.Frame(corpo, bg=tema.PAINEL)
            linha_add.pack(fill="x", padx=18, pady=(2, 8))
            tk.Label(linha_add, text=t("resources_add"), bg=tema.PAINEL,
                     fg=tema.TEXTO_MUTED,
                     font=tema.fonte(tk, 10)).pack(side="left")
            add_var = tk.StringVar(value=estado.get("recurso_adicionar",
                                                    "200"))
            add_var.trace_add(
                "write",
                lambda *_a: estado.__setitem__("recurso_adicionar",
                                               add_var.get()))
            tk.Entry(linha_add, textvariable=add_var, width=9,
                     bg=tema.FUNDO_2, fg=tema.TEXTO,
                     insertbackground=tema.AMBAR, relief="flat",
                     font=tema.fonte(tk, 10), justify="center",
                     highlightthickness=1, highlightbackground=tema.BORDA,
                     highlightcolor=tema.AMBAR).pack(side="left", padx=8,
                                                     ipady=4)

            def adicionar():
                if estado["save"] is None:
                    return
                bruto = add_var.get().strip()
                try:
                    soma = int(bruto)
                except ValueError:
                    soma = -1
                if not 0 <= soma <= 999999:
                    messagebox.showerror(
                        t("resources_invalid_title"),
                        t("resources_invalid_body",
                          nome=t("resources_add").rstrip(":："), teto=999999))
                    return
                for chave, _nome, _guid, teto in RECURSOS:
                    if chave == "creditos":
                        continue
                    var = estado["recurso_vars"].get(chave)
                    if var is None:
                        continue
                    try:
                        base = int(var.get().strip())
                    except ValueError:
                        # campo vazio/invalido: base e o valor atual
                        base = estado["save"].recursos.get(
                            chave, {}).get("valor", 0)
                    var.set(str(min(teto, base + soma)))
            botao_add = tema.Botao(linha_add, t("resources_add_button"),
                                   comando=adicionar, altura=32,
                                   fundo_pai=tema.PAINEL)
            botao_add.pack(side="left")
            if save is None:
                botao_add.ativar(False)
            grade = tk.Frame(corpo, bg=tema.PAINEL)
            grade.pack(fill="x", padx=18, pady=(0, 10))
            grade.columnconfigure(0, weight=1)
            grade.columnconfigure(1, weight=1)
            for i, (chave, nome, _guid, _teto) in enumerate(RECURSOS):
                celula = tk.Frame(grade, bg=tema.PAINEL)
                celula.grid(row=i // 2, column=i % 2, sticky="ew",
                            padx=(0, 18) if i % 2 == 0 else (0, 0),
                            pady=3)
                linha_rec = tk.Frame(celula, bg=tema.PAINEL)
                linha_rec.pack(fill="x")
                tk.Label(linha_rec, text=nomes_trad.get(chave, nome),
                         bg=tema.PAINEL, fg=tema.TEXTO,
                         font=tema.fonte(tk, 10, "bold"),
                         anchor="w").pack(side="left", fill="x", expand=True)
                atual = (save.recursos.get(chave, {}).get("valor")
                         if save else None)
                # Valor atual do save e a base: so um valor digitado e
                # nao-vazio (preservado ao trocar de idioma) tem prioridade.
                # Campo vazio capturado antes de abrir o save NUNCA pode
                # esconder o valor atual (bug dos campos em branco).
                digitado = estado["recurso_valores"].get(chave, "")
                if save is not None and atual is not None:
                    inicial = digitado if str(digitado).strip() else str(atual)
                else:
                    inicial = digitado
                var = tk.StringVar(value=inicial)
                estado["recurso_vars"][chave] = var
                tk.Entry(linha_rec, textvariable=var, width=11,
                         bg=tema.FUNDO_2, fg=tema.TEXTO,
                         insertbackground=tema.AMBAR, relief="flat",
                         font=tema.fonte(tk, 11), justify="right",
                         highlightthickness=1,
                         highlightbackground=tema.BORDA,
                         highlightcolor=tema.AMBAR).pack(side="right",
                                                         ipady=5)
                # "atual: X" discreto sob o campo quando ele e alterado,
                # para nao perder a base. Altura reservada: sem pulo.
                rotulo_atual = tk.Label(celula, text="", bg=tema.PAINEL,
                                        fg=tema.AMBAR_CLARO,
                                        font=tema.fonte(tk, 8), anchor="e",
                                        height=1)
                rotulo_atual.pack(fill="x")

                def mostrar_atual(*_a, var=var, atual=atual,
                                  rotulo=rotulo_atual):
                    if atual is None or var.get().strip() == str(atual):
                        rotulo.config(text="")
                    else:
                        rotulo.config(
                            text=t("resources_current", valor=atual))
                var.trace_add("write", mostrar_atual)
                mostrar_atual()
                grupo["linhas"].append(
                    (celula, f"recursos {chave} {nome}".lower()))
            estado["grupos"].append(grupo)
            desenhar_aba(grupo)

        def montar_aba_temporadas():
            """Cartao Passe de Temporada: completar XP (nivel 100) + Scrip."""
            nome_aba = t("season_tab")
            grupo = {"evento": "__passe__", "linhas": [],
                     "aberta": "__passe__" in estado["abertas"],
                     "titulo": nome_aba, "selo": "Performance Pass · Scrip",
                     "resumo": ""}
            caixa = tk.Frame(lista, bg=tema.FUNDO)
            caixa.pack(fill="x", pady=(10, 0))
            grupo["caixa"] = caixa
            cabecalho_grupo(caixa, grupo)
            corpo = tk.Frame(caixa, bg=tema.PAINEL)
            grupo["corpo"] = corpo
            save = estado["save"]
            ajuda = tk.Label(corpo, wraplength=720, justify="left",
                             text=t("season_help"), bg=tema.PAINEL,
                             fg=tema.TEXTO_MUTED, font=tema.fonte(tk, 9))
            ajuda.pack(fill="x", padx=18, pady=(10, 4))
            grupo["linhas"].append(
                (ajuda, "passe de temporada performance pass scrip"))
            completas = 0
            for num, nome, _guid in TEMPORADAS:
                info = save.temporadas.get(num) if save else None
                atual = bool(save and save.temporada_ativa == num)
                var = tk.BooleanVar(value=num in estado["temp_marcados"])
                travado = False
                if save is None:
                    texto = t("season_plain", num=num, nome=nome)
                    meta = ""
                    rotulo, tipo_status = t("open_save_to_see"), "neutro"
                    travado = True
                elif info is None:
                    texto = t("season_plain", num=num, nome=nome)
                    meta = ""
                    rotulo = t("season_activate_first")
                    tipo_status = "nao"
                    travado = True
                else:
                    nivel = info["xp"] // XP_POR_NIVEL
                    completa = nivel >= 100 and info["resgatados"] == 100
                    if completa:
                        completas += 1
                        var.set(True)
                        travado = True
                    texto = t("season_line", num=num, nome=nome, nivel=nivel,
                              scrip=info["tokens"])
                    meta = ""
                    if info["resgatados"] is not None:
                        meta = t("season_claimed", n=info["resgatados"]).strip()
                    if atual:
                        meta = (meta + " " if meta else "") + \
                            t("season_current").strip()
                    if completa:
                        rotulo, tipo_status = t("season_complete"), "possui"
                    elif nivel:
                        rotulo, tipo_status = t("partial_plain"), "parcial"
                    else:
                        rotulo, tipo_status = t("not_owned"), "nao"
                cor, cor_fundo = cores_status(tipo_status)
                linha = linha_item(corpo, var, texto, meta, rotulo, cor,
                                   cor_fundo, travado=travado)
                if save is not None and info is not None and not travado:
                    tk.Label(linha, text=t("scrip_target_label"),
                             bg=tema.PAINEL, fg=tema.TEXTO_MUTED,
                             font=tema.fonte(tk, 9)).pack(side="right",
                                                          padx=(4, 4))
                    scrip_var = tk.StringVar(value=estado["scrip_valores"].get(num, "100"))
                    estado["scrip_vars"][num] = scrip_var
                    tk.Entry(linha, textvariable=scrip_var, width=5,
                             bg=tema.FUNDO_2, fg=tema.TEXTO,
                             insertbackground=tema.AMBAR, relief="flat",
                             font=tema.fonte(tk, 10), justify="center",
                             highlightthickness=1,
                             highlightbackground=tema.BORDA,
                             highlightcolor=tema.AMBAR).pack(
                                 side="right", ipady=3)
                estado["temp_vars"][num] = var
                grupo["linhas"].append(
                    (linha, f"passe temporada {num} {nome} scrip".lower()))
            if save is None:
                grupo["resumo"] = t("seasons_count", n=len(TEMPORADAS))
            else:
                grupo["resumo"] = t("seasons_complete_summary", x=completas,
                                    y=len(TEMPORADAS))
            estado["grupos"].append(grupo)
            desenhar_aba(grupo)

        def desenhar_aba(grupo):
            grupo["desenhar_cabecalho"]()
            if grupo["aberta"]:
                grupo["corpo"].pack(fill="x", padx=1)
            else:
                grupo["corpo"].pack_forget()

        def alternar_aba(grupo):
            grupo["aberta"] = not grupo["aberta"]
            if grupo["aberta"]:
                estado["abertas"].add(grupo["evento"])
            else:
                estado["abertas"].discard(grupo["evento"])
            desenhar_aba(grupo)

        def expandir_todas(abrir):
            for grupo in estado["grupos"]:
                grupo["aberta"] = abrir
                if abrir:
                    estado["abertas"].add(grupo["evento"])
                else:
                    estado["abertas"].discard(grupo["evento"])
                desenhar_aba(grupo)

        def filtrar(*_):
            termo = busca_var.get().strip().lower()
            for grupo in estado["grupos"]:
                if not termo:
                    grupo["caixa"].pack(fill="x", pady=(10, 0))
                    for linha, _texto in grupo["linhas"]:
                        linha.pack(fill="x", padx=10)
                    desenhar_aba(grupo)
                    continue
                visiveis = 0
                for linha, texto in grupo["linhas"]:
                    if termo in texto:
                        linha.pack(fill="x", padx=10)
                        visiveis += 1
                    else:
                        linha.pack_forget()
                if visiveis:
                    grupo["caixa"].pack(fill="x", pady=(10, 0))
                    grupo["corpo"].pack(fill="x", padx=1)
                    grupo["desenhar_cabecalho"]()
                else:
                    grupo["caixa"].pack_forget()

        busca_var.trace_add("write", filtrar)
        if estado["busca"]:
            filtrar()

        def marcar(valor):
            for iid, var in estado["vars"].items():
                if iid not in estado["possui"]:
                    var.set(valor)

        def abrir():
            caminho = filedialog.askopenfilename(
                title=t("file_dialog_title"),
                initialdir=ler_pasta_save() or detectar_pasta_savegames(),
                filetypes=[(t("file_filter_save"), "*.sav"),
                           (t("file_filter_all"), "*.*")])
            if not caminho:
                return
            try:
                with open(caminho, "rb") as f:
                    save = validar(f.read())
            except Exception as e:  # noqa: BLE001
                messagebox.showerror(t("invalid_save_title"), str(e))
                return
            estado["caminho"] = caminho
            estado["save"] = save
            # save novo = base nova: campos de recursos mostram os valores
            # atuais dele, sem herdar digitacao/captura anterior
            estado["recurso_valores"] = {}
            gravar_pasta_save(os.path.dirname(caminho))
            rotulo_arquivo.config(text=caminho)
            montar_lista()
            total = sum(len(ev["itens"]) for ev in catalogo["eventos"])
            status.config(text=t("status_owns", x=len(estado["possui"]),
                                 y=total))

        def aplicar_gui():
            if not estado["save"]:
                messagebox.showinfo(t("nothing_open_title"), t("nothing_open_body"))
                return
            selecionados = {iid for iid, v in estado["vars"].items()
                            if v.get() and iid not in estado["possui"]}
            selecao_temp = {}
            for num, var in estado["temp_vars"].items():
                if not var.get():
                    continue
                info = estado["save"].temporadas.get(num)
                if info is None:
                    continue
                if (info["xp"] // XP_POR_NIVEL >= 100
                        and info["resgatados"] == 100):
                    continue  # ja completa, checkbox travado
                bruto = estado["scrip_vars"].get(num)
                try:
                    alvo = int(bruto.get()) if bruto else 100
                except ValueError:
                    messagebox.showerror(t("scrip_invalid_title"),
                                         t("scrip_invalid_body", num=num))
                    return
                if not 0 <= alvo <= 999:
                    messagebox.showerror(t("scrip_invalid_title"),
                                         t("scrip_invalid_body", num=num))
                    return
                selecao_temp[num] = alvo
            # recursos: valor final digitado (vale p/ cima e p/ baixo)
            valores_recursos = {}
            nomes_rec = {c: n for c, n, _g, _t in RECURSOS}
            tetos_rec = {c: teto for c, _n, _g, teto in RECURSOS}
            for chave, var in estado["recurso_vars"].items():
                bruto = var.get().strip()
                if not bruto:
                    continue
                try:
                    valor = int(bruto)
                except ValueError:
                    valor = -1
                if not 0 <= valor <= tetos_rec[chave]:
                    messagebox.showerror(
                        t("resources_invalid_title"),
                        t("resources_invalid_body", nome=nomes_rec[chave],
                          teto=tetos_rec[chave]))
                    return
                valores_recursos[chave] = valor
            if not selecionados and not selecao_temp \
                    and not valores_recursos:
                messagebox.showinfo(t("nothing_marked_title"),
                                    t("nothing_marked_body"))
                return
            novos, adicionados = aplicar(estado["save"], catalogo, selecionados)
            mudancas = []
            if selecao_temp:
                save_novo = validar(novos)
                novos, mudancas = aplicar_temporadas(novos, save_novo,
                                                     selecao_temp)
            try:
                validar(novos)
            except Exception as e:  # noqa: BLE001
                messagebox.showerror(t("validation_failed_title"), str(e))
                return
            mudancas_recursos = []
            if valores_recursos:
                novos, mudancas_recursos = aplicar_recursos(
                    novos, valores_recursos)
            if not adicionados and not mudancas and not mudancas_recursos:
                messagebox.showinfo(t("all_unlocked_title"),
                                    t("all_unlocked_body"))
                return
            backup = gravar_com_backup(estado["caminho"], novos)
            estado["save"] = validar(novos)
            estado["recurso_valores"] = {}  # campos voltam ao valor gravado
            montar_lista()
            total = sum(len(ev["itens"]) for ev in catalogo["eventos"])
            status.config(text=t("status_owns", x=len(estado["possui"]),
                                 y=total))
            partes = []
            if adicionados:
                partes.append(t("unlocks_added", n=len(adicionados)))
            for m in mudancas_recursos:
                partes.append(t("resource_change", nome=m["nome"],
                                antes=m["antes"], depois=m["depois"]))
            for m in mudancas:
                partes.append(t("season_change", num=m["numero"],
                                nome=m["nome"],
                                antes=m["xp_antes"] // XP_POR_NIVEL,
                                scrip_antes=m["scrip_antes"],
                                scrip_depois=m["scrip_depois"]))
            extra = ""
            if mudancas:
                extra = "\n\n" + t("season_terminal_instructions")
            messagebox.showinfo(
                t("done_title"),
                "\n".join(partes) + "\n" +
                t("backup_line", backup=backup) + "\n\n" +
                t("check_wardrobe") + extra)

        montar_lista()
        if estado["save"]:
            total = sum(len(ev["itens"]) for ev in catalogo["eventos"])
            status.config(text=t("status_owns", x=len(estado["possui"]),
                                 y=total))
        if primeira["valor"]:
            primeira["valor"] = False
            _centralizar(janela)

    def capturar_e_reconstruir():
        """Remonta a interface sem perder save/marcacoes/busca/passe."""
        estado["marcados"] = {iid for iid, v in estado["vars"].items()
                              if v.get() and iid not in estado["possui"]}
        estado["temp_marcados"] = {num for num, v
                                   in estado["temp_vars"].items() if v.get()}
        estado["scrip_valores"] = {num: v.get() for num, v
                                   in estado["scrip_vars"].items()}
        # so valores digitados nao-vazios sobrevivem a reconstrucao;
        # vazio volta a mostrar o valor atual do save
        estado["recurso_valores"] = {c: v.get() for c, v
                                     in estado["recurso_vars"].items()
                                     if v.get().strip()}
        if estado["busca_var"] is not None:
            estado["busca"] = estado["busca_var"].get()
        janela.title(t("window_title"))
        for filho in janela.winfo_children():
            filho.destroy()
        construir()

    def trocar_idioma(novo):
        """Troca a lingua na hora, preservando save/marcacoes/busca."""
        if novo == estado["idioma"]:
            return
        estado["idioma"] = novo
        gravar_preferencia_idioma(novo)
        capturar_e_reconstruir()

    def focar_busca():
        if estado.get("focar_busca"):
            estado["focar_busca"]()

    def alternar_verificacao():
        estado["verificar_ao_abrir"] = not estado["verificar_ao_abrir"]
        gravar_verificar_ao_abrir(estado["verificar_ao_abrir"])

    def fechar_banner():
        estado["banner_fechado"] = True
        capturar_e_reconstruir()

    def _abrir_url(url):
        import webbrowser
        webbrowser.open(url)

    def verificar_atualizacoes(manual=False):
        """Consulta em thread separada; automatica falha em silencio."""
        if "SEU-USUARIO" in REPO_GITHUB:
            if manual:
                messagebox.showinfo(t("menu_check_updates"),
                                    t("update_unconfigured"))
            return
        import threading

        def trabalho():
            resultado = consultar_ultima_release()

            def concluir():
                if resultado and _tupla_versao(resultado[0]) \
                        > _tupla_versao(VERSAO):
                    estado["atualizacao"] = resultado
                    estado["banner_fechado"] = False
                    capturar_e_reconstruir()
                    if manual:
                        messagebox.showinfo(
                            t("menu_check_updates"),
                            t("update_banner", versao=resultado[0]))
                elif manual:
                    if resultado:
                        messagebox.showinfo(
                            t("menu_check_updates"),
                            t("update_latest", versao="v" + VERSAO))
                    else:
                        messagebox.showinfo(t("menu_check_updates"),
                                            t("update_failed"))
            try:
                janela.after(0, concluir)
            except tk.TclError:
                pass
        threading.Thread(target=trabalho, daemon=True).start()

    construir()
    if estado["verificar_ao_abrir"]:
        verificar_atualizacoes(manual=False)
    janela.mainloop()



# ------------------------------------------------------------------ CLI ---
def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Libera cosméticos de evento do Deep Rock Galactic.")
    ap.add_argument("--save", help="caminho do _Player.sav")
    ap.add_argument("--list", action="store_true", help="lista o catálogo")
    ap.add_argument("--check", action="store_true",
                    help="mostra resumo do save e o que já está liberado")
    ap.add_argument("--apply", nargs="*", metavar="NOME",
                    help="nomes dos itens a liberar (um por um)")
    ap.add_argument("--season", metavar="N,N",
                    help="temporadas do Performance Pass a completar "
                         "(ex.: 1,2,3,4,6)")
    ap.add_argument("--creditos", type=int,
                    help="valor final de créditos (ex.: 999999)")
    ap.add_argument("--perk-points", type=int,
                    help="valor final de Perk Points")
    ap.add_argument("--minerais", type=int,
                    help="valor final para todos os minerais "
                         "(Croppa/Umanite/Jadiz/Magnite/Bismor/"
                         "Enor Pearl/Phazyonite)")
    ap.add_argument("--recurso", action="append", default=[],
                    metavar="CHAVE=VALOR",
                    help="recurso individual: croppa, umanite, jadiz, "
                         "magnite, bismor, enor_pearl, phazyonite, "
                         "barley_bulb, malt_star, starch_nut, yeast_cone, "
                         "error_cubes, blank_cores, data_cells")
    ap.add_argument("--scrip", type=int, default=100,
                    help="Scrip-alvo por temporada (padrão 100)")
    ap.add_argument("--lang", choices=CODIGOS, metavar="CODIGO",
                    help="idioma da janela (pt, en, ru, zh-CN, ko, es, "
                         "hi, ar, fr, de, ja, id, bn); pula a tela de "
                         "seleção de idioma")
    ap.add_argument("--out", help="grava em outro arquivo (sem backup; "
                                  "para testes). Sem --out, grava no "
                                  "próprio save com backup automático.")
    args = ap.parse_args(argv)
    if args.lang and not (args.save or args.list):
        abrir_gui(args.lang)
        return 0
    catalogo = carregar_catalogo()

    if args.list or not args.save:
        for ev in catalogo["eventos"]:
            selo = ev.get("selo") or ("volta" if ev["volta"] else "não volta")
            print(f"\n== {ev['evento']} ({selo}) ==")
            for item in ev["itens"]:
                print(f"  {item['nome']} [{item['tipo']}] {item.get('ano','')}")
        if not args.save:
            print("\nUse --save <arquivo> ou rode sem argumentos para a janela.")
            return 0

    with open(args.save, "rb") as f:
        dados = f.read()
    save = validar(dados)
    print(json.dumps(save.resumo(), ensure_ascii=False, indent=1))
    estados = estado_itens(save, catalogo)
    liberados = [iid for iid, e in estados.items() if e["liberado"]]
    print(f"Itens do catálogo já liberados: {len(liberados)}/"
          f"{len(estados)}")
    for iid in sorted(liberados):
        print("  já liberado:", iid.split("|")[1])

    valores_recursos = {}
    if args.creditos is not None:
        valores_recursos["creditos"] = args.creditos
    if args.perk_points is not None:
        valores_recursos["perk_points"] = args.perk_points
    if args.minerais is not None:
        for chave in MINERAIS:
            valores_recursos[chave] = args.minerais
    for par in args.recurso:
        chave, _, valor = par.partition("=")
        try:
            valores_recursos[chave.strip()] = int(valor)
        except ValueError:
            print(f"--recurso inválido: {par} (use chave=numero)",
                  file=sys.stderr)
            return 2
    if valores_recursos:
        try:
            novos, mudancas = aplicar_recursos(dados, valores_recursos)
        except ValueError as e:
            print(str(e), file=sys.stderr)
            return 2
        validar(novos)
        for m in mudancas:
            print(f"{m['nome']}: {m['antes']} -> {m['depois']}")
        if args.out:
            with open(args.out, "wb") as f:
                f.write(novos)
            print("Gravado em", args.out)
        elif mudancas:
            backup = gravar_com_backup(args.save, novos)
            print("Backup:", backup)
            print("Save atualizado:", args.save)
        else:
            print("Valores iguais aos atuais; arquivo não foi tocado.")
        return 0

    if args.season:
        try:
            selecao = {int(n): args.scrip
                       for n in args.season.split(",") if n.strip()}
        except ValueError:
            print("--season precisa ser números separados por vírgula.",
                  file=sys.stderr)
            return 2
        try:
            novos, mudancas = aplicar_temporadas(dados, save, selecao)
        except ValueError as e:
            print(str(e), file=sys.stderr)
            return 2
        validar(novos)
        for m in mudancas:
            print(f"Temporada {m['numero']} ({m['nome']}): XP "
                  f"{m['xp_antes']} -> {m['xp_depois']}, Scrip "
                  f"{m['scrip_antes']} -> {m['scrip_depois']}")
        if args.out:
            with open(args.out, "wb") as f:
                f.write(novos)
            print("Gravado em", args.out)
        elif mudancas:
            backup = gravar_com_backup(args.save, novos)
            print("Backup:", backup)
            print("Save atualizado:", args.save)
        else:
            print("Nada a completar; arquivo não foi tocado.")
        return 0

    if args.apply is not None:
        nomes = set(args.apply)
        selecionados = set()
        for ev in catalogo["eventos"]:
            for item in ev["itens"]:
                if item["nome"] in nomes:
                    selecionados.add(id_item(ev["evento"], item))
        nao_achados = nomes - {i["nome"] for ev in catalogo["eventos"]
                               for i in ev["itens"]}
        if nao_achados:
            print("Nomes não encontrados no catálogo:", sorted(nao_achados),
                  file=sys.stderr)
            return 2
        novos, adicionados = aplicar(save, catalogo, selecionados)
        validar(novos)
        print(f"Desbloqueios adicionados: {len(adicionados)}")
        for nome, destino, guid in adicionados:
            print(f"  + {nome} -> {destino} ({guid})")
        if args.out:
            with open(args.out, "wb") as f:
                f.write(novos)
            print("Gravado em", args.out)
        elif adicionados:
            backup = gravar_com_backup(args.save, novos)
            print("Backup:", backup)
            print("Save atualizado:", args.save)
        else:
            print("Nada a adicionar; arquivo não foi tocado.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(main())
    abrir_gui()
