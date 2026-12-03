"""Regenera las figuras con la paleta y tipografía del estilo Canva (solo para las diapositivas)."""
import runpy, sys
from pathlib import Path

which = sys.argv[1]  # rw | mc
root = Path("/home/claude/repo_src/proyecto_estocasticos")
src = root / ("Random_Walks/src" if which == "rw" else "Cadenas_Markov/src")
sys.path.insert(0, str(src))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotting as pl

BLUE, GREEN, PURPLE, GOLD, SALMON, GRAY, INK = "#5B87B5", "#2FA67A", "#9A8BD8", "#D3A55A", "#E8846A", "#A3A8B8", "#1F2340"
out = Path(f"/home/claude/slidefigs/{which}")
out.mkdir(parents=True, exist_ok=True)
pl.FIG_DIR = out

def _save(fig, name):
    fig.savefig(out / f"{name}.png", dpi=250, facecolor="white")
    plt.close(fig)
pl._save = _save

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8,
    "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.edgecolor": "#C9CCDA", "grid.color": "#C9CCDA", "grid.alpha": 0.6,
    "lines.linewidth": 1.8,
})

if which == "rw":
    pl.C_BLUE, pl.C_ORANGE, pl.C_AQUA, pl.C_VIOLET, pl.C_GRAY = BLUE, SALMON, GREEN, PURPLE, GRAY
    pl.SC_STYLE["E1"]["color"] = BLUE
    pl.SC_STYLE["E2"]["color"] = PURPLE
    pl.SC_STYLE["E3"]["color"] = GREEN
    pl.SC_STYLE["E3a"]["color"] = SALMON
    pl.SC_STYLE["E3b"]["color"] = GOLD
    pl.OUTCOME_COLOR.update({"Compra (+B)": SALMON, "Abandono (−A)": BLUE, "Inconclusa": GRAY})
else:
    pl.C_TRAD, pl.C_PROG = BLUE, GREEN
    pl.PROD["trad"] = ("Tradicional", BLUE, "-", "o")
    pl.PROD["prog"] = ("Programado", GREEN, "--", "s")
    pl.STATE_COLORS[:] = [GREEN, GOLD, GRAY, SALMON, PURPLE, INK]

# Evita reescribir tablas del repo: se ejecuta main con la misma semilla (resultados idénticos).
sys.argv = [str(src / "main.py")]
runpy.run_path(str(src / "main.py"), run_name="__main__")
