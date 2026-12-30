# -*- coding: utf-8 -*-
"""Sistema de design do DRG Eventos Editor (tkinter puro, sem deps).

Tema escuro de mineracao: fundo carvao, paineis grafite, acento ambar.
Botoes e cartoes sao desenhados em Canvas para ter cantos arredondados,
sombra projetada suave, hover e estado pressionado — coisa que o
tk.Button classico nao entrega de forma consistente no Windows.
"""

# ------------------------------------------------------------------ cores
FUNDO = "#17191d"          # carvao
FUNDO_2 = "#1d2026"        # faixa de cabecalho/rodape
PAINEL = "#23262e"         # cartao / grupo
PAINEL_2 = "#2a2e38"       # cartao em hover / linha alternada
BORDA = "#343945"
BORDA_CLARA = "#454c5c"
TEXTO = "#f2f0ea"
TEXTO_MUTED = "#a7adb9"
TEXTO_FRACO = "#7d8494"
AMBAR = "#f5a623"
AMBAR_CLARO = "#ffb84d"
AMBAR_ESCURO = "#d98a0e"
SOBRE_AMBAR = "#241a05"
VERDE = "#3ecf6e"
VERDE_FUNDO = "#17351f"
VERMELHO = "#f26d6d"
VERMELHO_FUNDO = "#3a1d1d"
LARANJA = "#f5a623"
LARANJA_FUNDO = "#3a2a10"
CINZA_FUNDO = "#2c303a"
SOMBRA = "#0c0d10"


def fonte(tk, tamanho=10, peso="normal"):
    """Segoe UI no Windows; fallback limpo nos outros sistemas."""
    import tkinter.font as tkfont
    familias = set(tkfont.families())
    for nome in ("Segoe UI", "Noto Sans", "DejaVu Sans", "Liberation Sans"):
        if nome in familias:
            return (nome, tamanho, peso) if peso != "normal" else (nome, tamanho)
    return ("", tamanho, peso) if peso != "normal" else ("", tamanho)


def ret_arredondado(canvas, x1, y1, x2, y2, r, **kw):
    """Retangulo de cantos arredondados via poligono suavizado."""
    pontos = [
        x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
        x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
        x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
    ]
    return canvas.create_polygon(pontos, smooth=True, **kw)


class Botao:
    """Botao Canvas com sombra, cantos arredondados, hover e pressed.

    estilo: "primario" (ambar), "secundario" (grafite) ou "fantasma".
    Largura automatica pelo texto, ou fixa com largura=.
    """

    ESTILOS = {
        "primario": dict(face=AMBAR, hover=AMBAR_CLARO, texto=SOBRE_AMBAR,
                         borda=AMBAR_ESCURO),
        "secundario": dict(face=PAINEL_2, hover="#333947", texto=TEXTO,
                           borda=BORDA_CLARA),
        "fantasma": dict(face=FUNDO_2, hover=PAINEL_2, texto=TEXTO_MUTED,
                         borda=BORDA),
    }

    def __init__(self, pai, texto, comando=None, estilo="secundario",
                 largura=None, altura=36, fonte_tam=10, peso="bold",
                 fundo_pai=FUNDO):
        import tkinter as tk
        import tkinter.font as tkfont
        self.comando = comando
        self.estilo = self.ESTILOS[estilo]
        self.altura = altura
        self.fundo_pai = fundo_pai
        self._fonte = fonte(tk, fonte_tam, peso)
        self._texto = texto
        if largura is None:
            largura = tkfont.Font(font=self._fonte).measure(texto) + 34
        self.largura = largura
        self.canvas = tk.Canvas(pai, width=largura, height=altura + 4,
                                bg=fundo_pai, highlightthickness=0,
                                cursor="hand2", takefocus=1)
        self._hover = False
        self._pressed = False
        self._ativo = True
        self._desenhar()
        c = self.canvas
        c.bind("<Enter>", lambda e: self._estado(hover=True))
        c.bind("<Leave>", lambda e: self._estado(hover=False, pressed=False))
        c.bind("<ButtonPress-1>", lambda e: self._estado(pressed=True))
        c.bind("<ButtonRelease-1>", self._soltar)
        c.bind("<Return>", lambda e: self._acionar())
        c.bind("<space>", lambda e: self._acionar())
        c.bind("<FocusIn>", lambda e: self._desenhar())
        c.bind("<FocusOut>", lambda e: self._desenhar())

    def pack(self, **kw):
        self.canvas.pack(**kw)
        return self

    def grid(self, **kw):
        self.canvas.grid(**kw)
        return self

    def config_texto(self, texto):
        self._texto = texto
        self._desenhar()

    def ativar(self, ativo=True):
        self._ativo = ativo
        self.canvas.config(cursor="hand2" if ativo else "")
        self._desenhar()

    def _estado(self, hover=None, pressed=None):
        if hover is not None:
            self._hover = hover
        if pressed is not None:
            self._pressed = pressed
        self._desenhar()

    def _soltar(self, evento):
        dentro = (0 <= evento.x <= self.largura
                  and 0 <= evento.y <= self.altura + 4)
        self._estado(pressed=False)
        if dentro:
            self._acionar()

    def _acionar(self):
        if self._ativo and self.comando:
            self.comando()

    def _desenhar(self):
        c = self.canvas
        c.delete("all")
        w, h = self.largura, self.altura
        dy = 2 if self._pressed and self._ativo else 0
        # sombra projetada (duas camadas suaves)
        if self._ativo:
            ret_arredondado(c, 2, 4, w - 1, h + 3, 9, fill=SOMBRA, outline="")
            ret_arredondado(c, 1, 3, w - 2, h + 2, 9, fill="#101216",
                            outline="")
        face = self.estilo["hover"] if (self._hover and self._ativo) \
            else self.estilo["face"]
        if not self._ativo:
            face = CINZA_FUNDO
        borda = AMBAR if c.focus_get() == c else self.estilo["borda"]
        ret_arredondado(c, 1, 1 + dy, w - 2, h - 1 + dy, 9, fill=face,
                        outline=borda, width=1)
        cor_texto = self.estilo["texto"] if self._ativo else TEXTO_FRACO
        c.create_text(w / 2, h / 2 + dy, text=self._texto,
                      font=self._fonte, fill=cor_texto)


class CartaoIdioma:
    """Cartao de idioma: bandeirinha + nome nativo, sombra e hover."""

    LARGURA = 216
    ALTURA = 56

    def __init__(self, pai, nome, bandeira, comando, preferido=False,
                 fundo_pai=FUNDO):
        import tkinter as tk
        self.comando = comando
        self.nome = nome
        self.bandeira = bandeira
        self.preferido = preferido
        self._hover = False
        self._pressed = False
        self._fonte = fonte(tk, 12, "bold" if preferido else "normal")
        self.canvas = tk.Canvas(pai, width=self.LARGURA,
                                height=self.ALTURA + 5, bg=fundo_pai,
                                highlightthickness=0, cursor="hand2",
                                takefocus=1)
        self._desenhar()
        c = self.canvas
        c.bind("<Enter>", lambda e: self._estado(hover=True))
        c.bind("<Leave>", lambda e: self._estado(hover=False, pressed=False))
        c.bind("<ButtonPress-1>", lambda e: self._estado(pressed=True))
        c.bind("<ButtonRelease-1>", self._soltar)
        c.bind("<Return>", lambda e: self.comando())
        c.bind("<space>", lambda e: self.comando())
        c.bind("<FocusIn>", lambda e: self._desenhar())
        c.bind("<FocusOut>", lambda e: self._desenhar())

    def grid(self, **kw):
        self.canvas.grid(**kw)
        return self

    def _estado(self, hover=None, pressed=None):
        if hover is not None:
            self._hover = hover
        if pressed is not None:
            self._pressed = pressed
        self._desenhar()

    def _soltar(self, evento):
        dentro = (0 <= evento.x <= self.LARGURA
                  and 0 <= evento.y <= self.ALTURA + 5)
        self._estado(pressed=False)
        if dentro:
            self.comando()

    def _desenhar(self):
        c = self.canvas
        c.delete("all")
        w, h = self.LARGURA, self.ALTURA
        dy = 2 if self._pressed else 0
        ret_arredondado(c, 3, 5, w - 1, h + 4, 12, fill=SOMBRA, outline="")
        ret_arredondado(c, 2, 4, w - 2, h + 3, 12, fill="#101216",
                        outline="")
        face = PAINEL_2 if self._hover else PAINEL
        if self.preferido:
            borda, largura_borda = AMBAR, 2
        elif c.focus_get() == c:
            borda, largura_borda = BORDA_CLARA, 2
        else:
            borda, largura_borda = BORDA, 1
        ret_arredondado(c, 1, 1 + dy, w - 3, h - 1 + dy, 12, fill=face,
                        outline=borda, width=largura_borda)
        if self.bandeira is not None:
            c.create_image(16, h / 2 + dy, image=self.bandeira, anchor="w")
            # moldura fina ao redor da bandeira
            ret_arredondado(c, 15, h / 2 - 11 + dy, 47, h / 2 + 11 + dy, 4,
                            fill="", outline="#000000", width=1)
        c.create_text(58, h / 2 + dy, text=self.nome, font=self._fonte,
                      fill=TEXTO, anchor="w")
        if self.preferido:
            # selo de "ultima escolha": circulo ambar com check
            cx, cy = w - 22, h / 2 + dy
            c.create_oval(cx - 10, cy - 10, cx + 10, cy + 10,
                          fill=AMBAR, outline="")
            c.create_line(cx - 5, cy, cx - 1, cy + 4, cx + 5, cy - 4,
                          fill=SOBRE_AMBAR, width=2, capstyle="round",
                          joinstyle="round")


def pill(pai, texto, cor_texto, cor_fundo, fundo_pai=PAINEL, fonte_tam=9):
    """Selo arredondado (status/contagem) dimensionado pelo texto."""
    import tkinter as tk
    import tkinter.font as tkfont
    f = fonte(tk, fonte_tam, "bold")
    largura = tkfont.Font(font=f).measure(texto) + 20
    altura = 22
    c = tk.Canvas(pai, width=largura, height=altura, bg=fundo_pai,
                  highlightthickness=0)
    ret_arredondado(c, 1, 1, largura - 1, altura - 1, 10, fill=cor_fundo,
                    outline="")
    c.create_text(largura / 2, altura / 2, text=texto, font=f,
                  fill=cor_texto)
    return c


class Checkbox:
    """Caixinha de selecao desenhada: quadrado arredondado + check ambar."""

    TAM = 22

    def __init__(self, pai, variavel, fundo_pai=PAINEL, travado=False):
        import tkinter as tk
        self.var = variavel
        self.travado = travado
        self.fundo_pai = fundo_pai
        self._hover = False
        self.canvas = tk.Canvas(pai, width=self.TAM + 2, height=self.TAM + 2,
                                bg=fundo_pai, highlightthickness=0,
                                cursor="" if travado else "hand2",
                                takefocus=0 if travado else 1)
        self._desenhar()
        self.var.trace_add("write", lambda *_: self._desenhar())
        if not travado:
            self.canvas.bind("<Button-1>", lambda e: self.alternar())
            self.canvas.bind("<Enter>", lambda e: self._hover_estado(True))
            self.canvas.bind("<Leave>", lambda e: self._hover_estado(False))
            self.canvas.bind("<space>", lambda e: self.alternar())
            self.canvas.bind("<Return>", lambda e: self.alternar())
            self.canvas.bind("<FocusIn>", lambda e: self._desenhar())
            self.canvas.bind("<FocusOut>", lambda e: self._desenhar())

    def pack(self, **kw):
        self.canvas.pack(**kw)
        return self

    def alternar(self):
        if not self.travado:
            self.var.set(not self.var.get())

    def _hover_estado(self, valor):
        self._hover = valor
        self._desenhar()

    def _desenhar(self):
        c = self.canvas
        c.delete("all")
        marcado = bool(self.var.get())
        x1, y1, x2, y2 = 2, 2, self.TAM, self.TAM
        if marcado:
            face = AMBAR if not self.travado else "#8a6a2a"
            borda = AMBAR_ESCURO if not self.travado else "#6e5622"
        else:
            face = PAINEL_2 if self._hover else FUNDO_2
            borda = BORDA_CLARA if self._hover else BORDA
        if c.focus_get() == c:
            borda = AMBAR
        ret_arredondado(c, x1, y1, x2, y2, 6, fill=face, outline=borda,
                        width=1)
        if marcado:
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
            c.create_line(cx - 5, cy, cx - 1, cy + 4, cx + 5, cy - 5,
                          fill=SOBRE_AMBAR if not self.travado else "#e8dcc0",
                          width=2, capstyle="round", joinstyle="round")


def logo(pai, tamanho=40, fundo_pai=FUNDO_2):
    """Marca do editor: o icone da picareta (PNG embutido, subsample)."""
    import tkinter as tk
    try:
        import icone
        base = tk.PhotoImage(data=icone.ICONE_PNG_B64)  # 256x256
        fator = max(1, round(256 / tamanho))
        imagem = base.subsample(fator, fator)
        rotulo = tk.Label(pai, image=imagem, bg=fundo_pai, bd=0)
        rotulo._icone_ref = imagem  # segura a referencia
        rotulo._icone_base = base
        return rotulo
    except Exception:  # noqa: BLE001 - logo e cosmetico; fallback simples
        c = tk.Canvas(pai, width=tamanho, height=tamanho, bg=fundo_pai,
                      highlightthickness=0)
        s = tamanho
        c.create_polygon(s/2, 2, s-5, s/2, s/2, s-5, 5, s/2,
                         fill=AMBAR, outline=AMBAR_ESCURO, width=1)
        return c


class Dica:
    """Tooltip discreta no tema: aparece apos uma pausa sobre o widget."""

    def __init__(self, tk, widget, texto):
        self.tk = tk
        self.widget = getattr(widget, "canvas", widget)
        self.texto = texto
        self.janela = None
        self._timer = None
        self.widget.bind("<Enter>", self._agendar, add="+")
        self.widget.bind("<Leave>", self._esconder, add="+")
        self.widget.bind("<Button-1>", self._esconder, add="+")

    def _agendar(self, _evento=None):
        self._cancelar()
        self._timer = self.widget.after(650, self._mostrar)

    def _cancelar(self):
        if self._timer:
            try:
                self.widget.after_cancel(self._timer)
            except Exception:  # noqa: BLE001
                pass
            self._timer = None

    def _mostrar(self):
        self._timer = None
        if self.janela is not None:
            return
        tk = self.tk
        janela = tk.Toplevel(self.widget)
        janela.overrideredirect(True)
        janela.attributes("-topmost", True)
        janela.configure(bg=BORDA)
        tk.Label(janela, text=self.texto, bg=FUNDO_2, fg=TEXTO,
                 font=fonte(tk, 9), padx=9, pady=5).pack(padx=1, pady=1)
        x = self.widget.winfo_rootx() + 8
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 6
        janela.geometry(f"+{x}+{y}")
        self.janela = janela

    def _esconder(self, _evento=None):
        self._cancelar()
        if self.janela is not None:
            self.janela.destroy()
            self.janela = None
