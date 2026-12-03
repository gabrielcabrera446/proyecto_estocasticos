"""
plotting.py — Figuras IEEE del módulo de Cadenas de Markov (pdf + png 300 dpi).
Tradicional siempre en azul y línea continua; Programado en naranja y discontinua.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from model import FIG_DIR, LABELS, STATES

C_TRAD, C_PROG = "#257de0", "#f47230"
STATE_COLORS = ["#00b894", "#f2a600", "#8a8a8a", "#ec4647", "#6a4ce2", "#3b3b3b"]
PROD = {"trad": ("Tradicional", C_TRAD, "-", "o"), "prog": ("Programado", C_PROG, "--", "s")}

plt.rcParams.update({
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
    "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.5,
    "lines.linewidth": 1.4, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def _save(fig, name):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.pdf")
    fig.savefig(FIG_DIR / f"{name}.png", dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. MC-1: absorción acumulada en n meses + composición de N (PQ-MC1, PQ-MC2)
# ---------------------------------------------------------------------------
def fig_absorption(cum, mc_points, absorb):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.16, 2.6),
                                   gridspec_kw={"width_ratios": [1.25, 1]})
    n = np.arange(cum["trad"].shape[0])
    for prod, (name, c, ls, mk) in PROD.items():
        ax1.plot(n, cum[prod][:, 1, 0], color=c, ls=ls, label=f"{name}: → DPF")
        ax1.plot(n, cum[prod][:, 1, 1], color=c, ls=ls, lw=0.8, alpha=0.6,
                 label=f"{name}: → cierre")
        pts = mc_points[prod]
        ax1.plot(pts["n"], pts["A1"], mk, color=c, ms=3, mfc="white", mew=0.8)
        ax1.plot(pts["n"], pts["A2"], mk, color=c, ms=3, mfc="white", mew=0.5, alpha=0.6)
        ax1.axhline(absorb[prod]["B"][1, 0], color=c, lw=0.5, ls=":")
    ax1.set_xlabel("Meses desde la apertura (estado inicial E2)")
    ax1.set_ylabel("Probabilidad acumulada")
    ax1.set_title("(a) Absorción acumulada en $n$ meses (··· = límite $B=NR$)")
    ax1.plot([], [], "o", color="k", ms=3, mfc="white", label="Monte Carlo")
    ax1.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.30), fontsize=6.5)
    ax1.set_ylim(0, 0.85)

    # Panel B: meses esperados en cada estado antes de absorberse (fila E2 de N)
    y = np.arange(2)
    left = np.zeros(2)
    for j in range(4):
        vals = np.array([absorb["trad"]["N"][1, j], absorb["prog"]["N"][1, j]])
        ax2.barh(y, vals, left=left, color=STATE_COLORS[j], edgecolor="white", lw=1,
                 label=f"{STATES[j]} {LABELS[STATES[j]]}")
        for yi, v, l in zip(y, vals, left):
            if v > 1.2:
                ax2.text(l + v / 2, yi, f"{v:.1f}", ha="center", va="center", fontsize=6.5)
        left += vals
    ax2.set_yticks(y, ["Tradicional", "Programado"])
    ax2.set_xlabel("Meses esperados en cada estado (fila $E_2$ de $N$)")
    ax2.set_title("(b) Matriz fundamental $N=(I-Q)^{-1}$")
    ax2.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.32))
    ax2.grid(axis="y", visible=False)
    fig.tight_layout()
    _save(fig, "fig_mc1_absorcion_y_tiempos")


# ---------------------------------------------------------------------------
# Fig. MC-2: evolución de la cartera mixta hacia pi* (PQ-MC3)
# ---------------------------------------------------------------------------
def fig_evolution(evol, pi_star, tv, mc_hist):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.16, 2.4))
    n = np.arange(evol["trad"].shape[0])
    for prod, (name, c, ls, mk) in PROD.items():
        stable = evol[prod][:, 0] + evol[prod][:, 4]
        ax1.plot(n, stable, color=c, ls=ls, label=f"{name}")
        ax1.axhline(pi_star[prod][0] + pi_star[prod][4], color=c, lw=0.6, ls=":")
        mcs = mc_hist[prod][:, 0] + mc_hist[prod][:, 4]
        ax1.plot(n[::4], mcs[: len(n)][::4], mk, color=c, ms=3, mfc="white", mew=0.8)
        ax2.semilogy(n[1:], tv[prod][1:], color=c, ls=ls, label=name)
    ax1.set_xlabel("Mes n")
    ax1.set_ylabel(r"$\pi^{(n)}_{E_1}+\pi^{(n)}_{A_1}$")
    ax1.set_title("(a) Fondeo estable de la cartera mixta (··· = $\\pi^*$)")
    ax1.legend(frameon=False)
    ax2.set_xlabel("Mes n")
    ax2.set_ylabel(r"$\|\pi^{(n)}-\pi^*\|_{TV}$")
    ax2.set_title("(b) Convergencia geométrica a la estacionaria")
    ax2.legend(frameon=False)
    fig.tight_layout()
    _save(fig, "fig_mc2_evolucion_cohortes_ergodica")


# ---------------------------------------------------------------------------
# Fig. MC-3: composición estacionaria (PQ-MC3)
# ---------------------------------------------------------------------------
def fig_stationary(pi_star, mc_final):
    fig, ax = plt.subplots(figsize=(3.45, 2.3))
    x = np.arange(6)
    w = 0.38
    for k, (prod, (name, c, ls, mk)) in enumerate(PROD.items()):
        pos = x + (k - 0.5) * w
        ax.bar(pos, pi_star[prod], width=w - 0.04, color=c, label=f"{name} $\\pi^*$")
        ax.plot(pos, mc_final[prod], "_", color="k", ms=6, mew=1)
        for xi, v in zip(pos, pi_star[prod]):
            ax.text(xi, v + 0.008, f"{100*v:.0f}", ha="center", fontsize=6)
    ax.plot([], [], "_", color="k", ms=6, mew=1, label="MC, mes 120")
    short = ["Activo", "Esporád.", "Dormante", "Choque", "DPF", "Cierre"]
    ax.set_xticks(x, [f"{s}\n{t}" for s, t in zip(STATES, short)], fontsize=6.5)
    ax.set_ylabel("Fracción de la cartera")
    ax.set_ylim(0, 0.42)
    ax.legend(frameon=False, loc="upper right")
    fig.tight_layout()
    _save(fig, "fig_mc3_composicion_estacionaria")


# ---------------------------------------------------------------------------
# Fig. MC-4: sensibilidad a estrés y adopción (PQ-MC4)
# ---------------------------------------------------------------------------
def fig_sensitivity(stress, adoption, lam_star):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.16, 2.4))
    for prod, (name, c, ls, mk) in PROD.items():
        d = stress[prod]
        ax1.plot(d["delta"], d["B_E2_A1"], color=c, ls=ls, marker=mk, ms=3, label=f"{name}: P(DPF)")
        ax1.plot(d["delta"], d["stable"], color=c, ls=ls, lw=0.8, marker=mk, ms=2.5,
                 mfc="white", alpha=0.7, label=f"{name}: $\\pi^*_{{E1}}+\\pi^*_{{A1}}$")
    ax1.set_xlabel(r"Aumento mensual de choques $\delta$ hacia $E_4$")
    ax1.set_ylabel("Probabilidad / fracción")
    ax1.set_title("(a) Estrés de liquidez (M3)")
    ax1.legend(frameon=False, fontsize=6, ncol=2, loc="upper center")
    ax1.set_ylim(0, 0.8)

    ax2.plot(adoption["lambda"], adoption["B_E2_A1"], color="k", label="P(DPF | inicia en E2)")
    ax2.plot(adoption["lambda"], adoption["stable"], color="#00b894", ls="--",
             label=r"$\pi^*_{E1}+\pi^*_{A1}$")
    ax2.axhline(0.5, color="#8a8a8a", lw=0.6, ls=":")
    ax2.axvline(lam_star, color="#8a8a8a", lw=0.6, ls=":")
    ax2.annotate(f"$\\lambda^*$ = {lam_star:.2f}", (lam_star, 0.5), xytext=(6, -14),
                 textcoords="offset points", fontsize=7)
    ax2.set_xlabel(r"Adopción del ahorro programado $\lambda$")
    ax2.set_ylabel("Probabilidad / fracción")
    ax2.set_title("(b) Adopción parcial (M4)")
    ax2.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    _save(fig, "fig_mc4_sensibilidad_choques_y_adopcion")
