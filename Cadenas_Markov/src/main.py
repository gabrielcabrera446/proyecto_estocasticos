"""
main.py — Orquestador del módulo de Cadenas de Markov.

Ejecutar desde la raíz del repositorio:
    python3 Cadenas_Markov/src/main.py

  1. Carga y valida las 4 matrices (estocásticas, rho(Q) < 1, P_erg regular).
  2. Análisis exacto: P^n, pi^(n), pi*, N, t, B, tiempos condicionales.
  3. Monte Carlo (50 000 cuentas) y contraste con lo exacto (asserts).
  4. Sensibilidad: estrés de liquidez (M3) y adopción parcial (M4).
  5. Exporta tablas y figuras en Cadenas_Markov/results/.
"""
import json

import numpy as np
import pandas as pd

import analytics as an
import plotting as pl
import simulation as sim
from model import (DELTA_GRID, HORIZONS, INITIAL_DISTRIBUTIONS, LAMBDA_GRID, N_SIM, SEED,
                   STATES, TAB_DIR, blend, load_matrices, stress_matrix)

PRODUCTS = ("trad", "prog")
N_PORTFOLIO_MONTHS = 120


def absorbing_block(P):
    """Análisis absorbente exacto + Monte Carlo desde E1..E4 (régimen A)."""
    rows, absorb, cum, mc_points = [], {}, {}, {}
    for prod in PRODUCTS:
        a = an.absorbing_analysis(P["abs"][prod])
        absorb[prod] = a
        cum[prod] = an.cumulative_absorption(P["abs"][prod], 60)
        for i, s in enumerate(STATES[:4]):
            mc = sim.simulate_absorption(P["abs"][prod], i, N_SIM, seed=SEED + i)
            pA1 = (mc["dest"] == 4).mean()
            tmean = mc["tau"].mean()
            # Criterios de aceptación del research/03 §4
            assert abs(pA1 - a["B"][i, 0]) < 0.006, f"{prod} {s}: B fuera de tolerancia"
            assert abs(tmean - a["t"][i]) / a["t"][i] < 0.015, f"{prod} {s}: t fuera de tolerancia"
            if i == 1:   # curvas acumuladas MC desde E2 para la figura
                ns = np.array([1, 3, 6, 12, 18, 24, 36, 48, 60])
                mc_points[prod] = {
                    "n": ns,
                    "A1": [((mc["dest"] == 4) & (mc["tau"] <= n)).mean() for n in ns],
                    "A2": [((mc["dest"] == 5) & (mc["tau"] <= n)).mean() for n in ns],
                }
            rows.append({
                "producto": prod, "estado_inicial": s,
                "B_DPF_exacta": a["B"][i, 0], "B_DPF_MC": pA1,
                "B_cierre_exacta": a["B"][i, 1],
                "E_tau_meses": a["t"][i], "E_tau_MC": tmean, "SD_tau": a["sd"][i],
                "E_tau_si_DPF": a["t_cond"][i, 0], "E_tau_si_cierre": a["t_cond"][i, 1],
                **{f"N_{s}_{STATES[j]}": a["N"][i, j] for j in range(4)},
                **{f"N_MC_{STATES[j]}": mc["visits"][:, j].mean() for j in range(4)},
                **{f"P{n}_DPF": cum[prod][n, i, 0] for n in HORIZONS},
                **{f"P{n}_cierre": cum[prod][n, i, 1] for n in HORIZONS},
                "rho_Q": a["rhoQ"],
            })
    df = pd.DataFrame(rows).round(6)
    df.to_csv(TAB_DIR / "tabla_mc1_metricas_absorbentes.csv", index=False)
    df.to_json(TAB_DIR / "tabla_mc1_metricas_absorbentes.json", orient="records", indent=2)
    return df, absorb, cum, mc_points


def ergodic_block(P):
    """pi*, evolución de cohortes, convergencia y Monte Carlo de cartera (régimen B)."""
    rows, pi_star, evol, tv, mc_hist, mc_final, spec = [], {}, {}, {}, {}, {}, {}
    for prod in PRODUCTS:
        Pe = P["erg"][prod]
        assert an.is_regular(Pe) > 0                       # irreducible y aperiódica
        assert an.coupling_check(Pe) < 1e-12               # Proposición 1 (research/02)
        pi_star[prod] = an.stationary(Pe)
        spec[prod] = an.spectral_gap(Pe)
        for name, pi0 in INITIAL_DISTRIBUTIONS.items():
            ev = an.evolve(pi0, Pe, max(HORIZONS))
            for n in [0] + HORIZONS:
                rows.append({"producto": prod, "cohorte": name, "mes": n,
                             **dict(zip(STATES, ev[n])),
                             "TV_a_pi_star": an.total_variation(ev[n], pi_star[prod])})
            rows.append({"producto": prod, "cohorte": name, "mes": "inf",
                         **dict(zip(STATES, pi_star[prod])), "TV_a_pi_star": 0.0})
        evol[prod] = an.evolve(INITIAL_DISTRIBUTIONS["mixta"], Pe, 48)
        tv[prod] = an.total_variation(evol[prod], pi_star[prod])
        mc_hist[prod] = sim.simulate_portfolio(Pe, INITIAL_DISTRIBUTIONS["mixta"],
                                               N_SIM, N_PORTFOLIO_MONTHS, seed=SEED)
        mc_final[prod] = mc_hist[prod][-1]
        tv_mc = an.total_variation(mc_final[prod], pi_star[prod])
        assert tv_mc < 0.008, f"{prod}: MC no converge a pi*"
        rows.append({"producto": prod, "cohorte": "mixta (MC)", "mes": N_PORTFOLIO_MONTHS,
                     **dict(zip(STATES, mc_final[prod])), "TV_a_pi_star": tv_mc})
    df = pd.DataFrame(rows)
    df.round(6).to_csv(TAB_DIR / "tabla_mc2_evolucion_y_estacionaria.csv", index=False)

    summary = {prod: {
        "pi_star": dict(zip(STATES, np.round(pi_star[prod], 6))),
        "tiempo_retorno_meses": dict(zip(STATES, np.round(1 / pi_star[prod], 3))),
        "fondeo_estable_E1_A1": round(float(pi_star[prod][0] + pi_star[prod][4]), 6),
        "improductivo_E3_A2": round(float(pi_star[prod][2] + pi_star[prod][5]), 6),
        "lambda2": round(float(spec[prod]["lambda2"]), 6),
        "brecha_espectral": round(float(spec[prod]["gap"]), 6),
        "t_relajacion_meses": round(float(spec[prod]["t_relax"]), 3),
        "TV_MC_mes120": round(float(an.total_variation(mc_final[prod], pi_star[prod])), 6),
    } for prod in PRODUCTS}
    for prod in PRODUCTS:   # numpy -> float para JSON
        for k in ("pi_star", "tiempo_retorno_meses"):
            summary[prod][k] = {s: float(v) for s, v in summary[prod][k].items()}
    with open(TAB_DIR / "tabla_mc2_estacionaria_resumen.json", "w") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    return pi_star, evol, tv, mc_hist, mc_final, summary


def sensitivity_block(P):
    """M3 (estrés delta) y M4 (adopción lambda)."""
    rows, stress = [], {}
    for prod in PRODUCTS:
        d = {"delta": [], "B_E2_A1": [], "stable": [], "t_E2": []}
        for delta in DELTA_GRID:
            Pa = stress_matrix(P["abs"][prod], delta)
            Pe = stress_matrix(P["erg"][prod], delta)
            a = an.absorbing_analysis(Pa)
            pi = an.stationary(Pe)
            d["delta"].append(delta)
            d["B_E2_A1"].append(a["B"][1, 0])
            d["stable"].append(pi[0] + pi[4])
            d["t_E2"].append(a["t"][1])
            rows.append({"experimento": "M3 estres", "producto": prod, "delta": delta,
                         "lambda": np.nan, "B_E2_DPF": a["B"][1, 0],
                         "E_tau_E2": a["t"][1], "pi_E1_mas_A1": pi[0] + pi[4],
                         "pi_E3_mas_A2": pi[2] + pi[5]})
        stress[prod] = d

    adoption = {"lambda": [], "B_E2_A1": [], "stable": []}
    for lam in LAMBDA_GRID:
        a = an.absorbing_analysis(blend(P["abs"]["trad"], P["abs"]["prog"], lam))
        pi = an.stationary(blend(P["erg"]["trad"], P["erg"]["prog"], lam))
        adoption["lambda"].append(lam)
        adoption["B_E2_A1"].append(a["B"][1, 0])
        adoption["stable"].append(pi[0] + pi[4])
        rows.append({"experimento": "M4 adopcion", "producto": "mezcla", "delta": 0.0,
                     "lambda": lam, "B_E2_DPF": a["B"][1, 0], "E_tau_E2": a["t"][1],
                     "pi_E1_mas_A1": pi[0] + pi[4], "pi_E3_mas_A2": pi[2] + pi[5]})

    # lambda*: adopción mínima para que P(DPF | E2) supere 50 % (bisección)
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        b = an.absorbing_analysis(blend(P["abs"]["trad"], P["abs"]["prog"], mid))["B"][1, 0]
        lo, hi = (mid, hi) if b < 0.5 else (lo, mid)
    lam_star = (lo + hi) / 2
    dpi = an.stationary_sensitivity(P["erg"]["trad"], P["erg"]["prog"])
    pd.DataFrame(rows).round(6).to_csv(TAB_DIR / "tabla_mc3_sensibilidad_estres_adopcion.csv",
                                       index=False)
    with open(TAB_DIR / "tabla_mc3_umbral_adopcion.json", "w") as f:
        json.dump({"lambda_star_B_E2_DPF_50pct": round(lam_star, 6),
                   "dpi_dlambda_en_0": dict(zip(STATES, np.round(dpi, 6).tolist()))}, f, indent=2)
    return stress, adoption, lam_star


def main():
    TAB_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[MC] Semilla {SEED}, N = {N_SIM:,} cuentas simuladas por experimento")
    P = load_matrices()
    df_abs, absorb, cum, mc_points = absorbing_block(P)
    pi_star, evol, tv, mc_hist, mc_final, summary = ergodic_block(P)
    stress, adoption, lam_star = sensitivity_block(P)

    pl.fig_absorption(cum, mc_points, absorb)
    pl.fig_evolution(evol, pi_star, tv, mc_hist)
    pl.fig_stationary(pi_star, mc_final)
    pl.fig_sensitivity(stress, adoption, lam_star)

    print("\nRégimen A (cuenta individual):")
    print(df_abs[["producto", "estado_inicial", "B_DPF_exacta", "B_DPF_MC",
                  "E_tau_meses", "E_tau_MC", "E_tau_si_DPF", "E_tau_si_cierre"]]
          .round(4).to_string(index=False))
    print("\nRégimen B (cartera): ")
    for prod in PRODUCTS:
        s = summary[prod]
        print(f"  {prod}: pi* = {s['pi_star']}  E1+A1 = {s['fondeo_estable_E1_A1']:.4f}  "
              f"|lambda2| = {s['lambda2']:.4f}  TV(MC,120) = {s['TV_MC_mes120']:.4f}")
    print(f"\nlambda* (P(DPF|E2) = 50 %) = {lam_star:.4f}")
    print("\nTodas las validaciones pasaron. Resultados en Cadenas_Markov/results/")


if __name__ == "__main__":
    main()
