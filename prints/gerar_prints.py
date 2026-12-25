"""Dashboards 1080x1350 do portfólio de ciência de dados.
Números idênticos aos conferidos nas demos (logica.js); só apresentação.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import os

OUT = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": "#12261e",
                     "axes.edgecolor": "#c9d8cf", "axes.labelcolor": "#335144",
                     "xtick.color": "#335144", "ytick.color": "#335144"})
AZUL, VERDE, VERDE2 = "#146c8a", "#0b6e4f", "#1a9e75"
FUNDO, CARTAO, LINHA = "#eef4f1", "#ffffff", "#d3e0d8"
TEXTO, SUAVE, AMBAR, VERM = "#12261e", "#4c6357", "#d98a1f", "#b83a2e"
M = 0.065  # margem lateral (fração)

def card(fig, x, y, w, h, face=CARTAO, edge=LINHA, lw=1.2):
    fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.018",
        transform=fig.transFigure, facecolor=face, edgecolor=edge, linewidth=lw, zorder=1))

def base(eyebrow, titulo, sub):
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100)
    fig.patch.set_facecolor(FUNDO)
    # faixa superior azul-verde
    fig.patches.append(plt.Rectangle((0, 0.988), 1, 0.012, transform=fig.transFigure,
                                     facecolor=VERDE, edgecolor="none", zorder=3))
    fig.patches.append(plt.Rectangle((0.5, 0.988), 0.5, 0.012, transform=fig.transFigure,
                                     facecolor=AZUL, edgecolor="none", zorder=3))
    fig.text(M, 0.955, eyebrow, fontsize=15, weight="bold", color=VERDE)
    fig.text(M, 0.905, titulo, fontsize=40, weight="bold", color=TEXTO, va="top")
    fig.text(M, 0.858, sub, fontsize=17.5, color=SUAVE, va="top", linespacing=1.45)
    fig.text(M, 0.032, "Glaube Carneiro · físico e cientista de dados", fontsize=15,
             weight="bold", color=TEXTO)
    fig.text(1 - M, 0.032, "github.com/Gneimarc/Portfolio-dados", fontsize=14.5,
             color=SUAVE, ha="right")
    return fig

def kpis(fig, itens, y=0.712, h=0.088):
    """3 cartões KPI alinhados na grade."""
    gap, w = 0.022, (1 - 2 * M - 2 * 0.022) / 3
    for i, (valor, rotulo) in enumerate(itens):
        x = M + i * (w + gap)
        card(fig, x, y, w, h)
        fig.text(x + 0.02, y + h - 0.016, valor, fontsize=25 if len(valor)>11 else 28, weight="bold",
                 color=TEXTO, va="top", zorder=3)
        fig.text(x + 0.02, y + 0.013, rotulo, fontsize=13, color=SUAVE,
                 va="bottom", zorder=3, linespacing=1.3)

def chart_card(fig, titulo_grafico, y=0.222, h=0.462, left=0.075):
    card(fig, M, y, 1 - 2 * M, h)
    fig.text(M + 0.028, y + h - 0.026, titulo_grafico, fontsize=19, weight="bold",
             color=TEXTO, va="top", zorder=3)
    ax = fig.add_axes([M + left, y + 0.062, 1 - 2 * M - left - 0.05, h - 0.145])
    ax.set_facecolor("white"); ax.set_zorder(2)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(LINHA)
    ax.grid(axis="y", color="#e3ede7", linewidth=1.1)
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=15, length=0)
    return ax

def insight(fig, texto, y=0.118, h=0.080):
    card(fig, M, y, 1 - 2 * M, h, face="#e2f0e8", edge="#bcd8c8")
    fig.patches.append(plt.Rectangle((M + 0.004, y + 0.012), 0.007, h - 0.024, transform=fig.transFigure,
                                     facecolor=VERDE, edgecolor="none", zorder=2))
    fig.text(M + 0.03, y + h / 2, texto, fontsize=17.5, color=TEXTO, va="center",
             zorder=3, linespacing=1.5)

def fonte(fig, texto, y=0.096):
    fig.text(M, y, texto, fontsize=14, color=SUAVE, va="top", linespacing=1.45)

def salvar(fig, nome):
    fig.savefig(os.path.join(OUT, nome), facecolor=FUNDO)
    plt.close(fig); print(nome)

# ---------- 1 · Crédito: tradeoff aprovação x inadimplência ----------
fig = base("BANCOS · RISCO DE CRÉDITO", "Score de crédito e cutoff",
           "German Credit (UCI), 1.000 clientes. Probabilidade fora da amostra\nconferida contra a inadimplência real de cada faixa.")
kpis(fig, [("0,803", "AUC-ROC no teste"), ("0,40", "cutoff ótimo (custo 5:1)"),
           ("6,1% → 52,1%", "inadimplência\nda faixa A à D")])
ax = chart_card(fig, "Aprovar mais custa inadimplência: onde cortar?")
aprov = [21.4, 39.5, 59.3, 100.0]; inad = [6.1, 9.6, 14.8, 30.0]
rot = ["Só A\n214 clientes", "A+B\n395 clientes", "A–C\n593 clientes", "A–D\n1.000 clientes"]
ax.fill_between(aprov, inad, color=VERDE, alpha=0.10, zorder=1)
ax.plot(aprov, inad, color=VERDE, linewidth=3.4, marker="o", markersize=11,
        markerfacecolor="white", markeredgewidth=3, zorder=3)
desloc = [(6, 14), (-4, 16), (-6, 16), (-58, 10)]
for x, yv, r, (dx, dy) in zip(aprov, inad, rot, desloc):
    ax.annotate(f"{yv:.1f}%".replace(".", ","), (x, yv), xytext=(dx, dy),
                textcoords="offset points", fontsize=19, weight="bold", color=TEXTO)
ax.set_xticks(aprov); ax.set_xticklabels(rot, fontsize=14.5)
ax.set_xlim(8, 108); ax.set_ylim(0, 36)
ax.set_ylabel("Inadimplência real dos aprovados (%)", fontsize=15.5)
ax.set_xlabel("% dos 1.000 clientes aprovados", fontsize=15.5, labelpad=8)
insight(fig, "Aprovar A+B: 395 de 1.000 clientes (39,5%), com inadimplência\nreal de 9,6%. Incluir a faixa C eleva para 14,8%.")
fonte(fig, "Fonte: German Credit (UCI), projeto publicado. Base histórica alemã:\nprova de método, não política de crédito pronta.")
salvar(fig, "dashboard-credito.png")

# ---------- 2 · Fraude: curva de captura ----------
fig = base("BANCOS · FRAUDE", "Triagem de alertas de fraude",
           "ULB/Worldline: fila de 2.662 alertas, 94 fraudes no teste.\nMesma equipe, mesma capacidade — muda a ordem da fila.")
kpis(fig, [("27 alertas", "para capturar\n80% do valor"),
           ("1.552 alertas", "na fila cronológica,\np/ os mesmos 80%"),
           ("90,8%", "do valor com 50\nrevisões priorizadas")])
ax = chart_card(fig, "Valor fraudado capturado conforme a capacidade de revisão")
cap = [50, 100, 200, 500]
pri = [90.8, 95.9, 98.8, 99.5]; fifo = [11.0, 12.1, 23.3, 41.7]
x = range(4)
ax.fill_between(x, pri, fifo, color=VERDE, alpha=0.10, zorder=1)
ax.plot(x, pri, color=VERDE, linewidth=3.6, marker="o", markersize=11,
        markerfacecolor="white", markeredgewidth=3, label="Fila priorizada (perda esperada)", zorder=3)
ax.plot(x, fifo, color="#8aa79a", linewidth=3, marker="o", markersize=9,
        markerfacecolor="white", markeredgewidth=2.6, label="Fila cronológica", zorder=3)
for i, v in enumerate(pri):
    ax.annotate(f"{v:.1f}%".replace(".", ","), (i, v), xytext=(0, 13),
                textcoords="offset points", ha="center", fontsize=18, weight="bold", color=VERDE)
for i, v in enumerate(fifo):
    ax.annotate(f"{v:.1f}%".replace(".", ","), (i, v), xytext=(0, -26),
                textcoords="offset points", ha="center", fontsize=15.5, weight="bold", color=SUAVE)
ax.set_xticks(list(x)); ax.set_xticklabels([f"{c} alertas\nrevisados" for c in cap], fontsize=14.5)
ax.set_xlim(-0.35, 3.35); ax.set_ylim(0, 112)
ax.set_ylabel("% do valor fraudado capturado", fontsize=15.5)
ax.legend(fontsize=14.5, loc="center", bbox_to_anchor=(0.5, 0.42), frameon=False)
insight(fig, "Com 50 revisões, a fila priorizada encontra 26 fraudes e 90,8%\ndo valor; a cronológica, 11,0%. Priorizar é a alavanca.")
fonte(fig, "Pontos medidos no teste, sem interpolação. Base pública:\nnenhuma economia comprovada em cliente.")
salvar(fig, "dashboard-fraude.png")

# ---------- 3 · Hospital: barras por cenário ----------
fig = base("HOSPITAL · GESTÃO DE LEITOS", "Previsão de alta e leitos",
           "Paciente fictício do exemplo: Ortopedia, 4 dias, 68 anos.\nHospital simulado — simulação rotulada ao lado de cada número.")
kpis(fig, [("101.766", "internações reais\n(UCI)"),
           ("11,39%", "reinternação em\n30 dias (real)"),
           ("0,718 · 0,609", "AUC simulado ·\nAUC em base real")])
ax = chart_card(fig, "Chance de alta hoje por cenário (simulação)", left=0.20)
cen = ["Sem pendências", "Parecer pendente\n(exemplo)"]
val = [48.4, 32.9]
bars = ax.barh(cen, val, height=0.52, color=[VERDE, AMBAR], zorder=3)
for b, v in zip(bars, val):
    ax.text(v + 1.4, b.get_y() + b.get_height() / 2, f"{v:.1f}%".replace(".", ","),
            va="center", fontsize=24, weight="bold", color=TEXTO)
ax.set_xlim(0, 62); ax.set_ylim(-0.85, 1.85)
ax.set_xlabel("Chance de alta hoje (%) — saída do modelo sobre simulação", fontsize=15.5, labelpad=8)
ax.tick_params(labelsize=16)
ax.grid(axis="x", color="#e3ede7", linewidth=1.1); ax.grid(axis="y", visible=False)
# delta entre cenários
ax.annotate("", xy=(48.4, 0.42), xytext=(32.9, 0.42),
            arrowprops=dict(arrowstyle="<->", color=AZUL, linewidth=2.2))
ax.text(40.65, 0.55, "+15,5 p.p.", ha="center", fontsize=17, weight="bold", color=AZUL)
insight(fig, "O que trava a alta aparece no painel: destravar exame e parecer\nde manhã é a ação que a previsão sinaliza para a equipe.")
fonte(fig, "Indicadores reais (UCI): permanência 4,4 dias, mortalidade 1,62%.\nProbabilidade de simulação não é previsão clínica.")
salvar(fig, "dashboard-hospital.png")
print("prints ok")
