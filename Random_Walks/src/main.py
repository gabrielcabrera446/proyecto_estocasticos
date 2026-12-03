"""
main.py — Orquestador del módulo Random Walk.

Ejecutar desde la raíz del repositorio:
    python3 Random_Walks/src/main.py

Hace, en orden:
  1. Validaciones exactas (conservación, ruina del jugador, Wald, espectral).
  2. Simulación Monte Carlo con N_SIM = 50 000 trayectorias por escenario (CRN).
  3. Contraste exacto vs. simulado (asserts automáticos).
  4. Barridos de sensibilidad (p x B, X0, T, r).
  5. Exporta tablas (results/tables) y figuras (results/figures).
"""
import json
from dataclasses import replace

import numpy as np
import pandas as pd

import analytics as an
import plotting as pl
import simulation as sim
from config import (DT_SECONDS, E1, E2, E3, GRID_B, GRID_P, GRID_R, GRID_T, GRID_X0,
                    MAIN_SCENARIOS, N_GRID, N_SIM, SEED, TAB_DIR)


def run_main_scenarios():
    """Pasos 1-3: exacto + Monte Carlo para E1, E2, E3, E3a, E3b."""
    U = sim.common_uniforms(N_SIM, E1.T, SEED)        # misma U para todos (CRN)
    exact, inf, mc, sims = {}, {}, {}, {}
    for sc in MAIN_SCENARIOS:
        an.validate_exact(sc)
        exact[sc.code] = an.finite_horizon(sc)
        inf[sc.code] = an.infinite_horizon(sc)
        sims[sc.code] = sim.simulate(sc, U)
        mc[sc.code] = sim.summarize(sims[sc.code])

        # Criterio de aceptación: |MC - exacto| < 3.5 errores estándar
        for k in ("up", "down", "inc"):
            p_ex = exact[sc.code][f"P_{k}"]
            tol = 3.5 * np.sqrt(max(p_ex * (1 - p_ex), 1e-6) / N_SIM)
            assert abs(mc[sc.code][f"P_{k}"] - p_ex) < tol, f"{sc.code} {k} fuera de tolerancia"
    return U, exact, inf, mc, sims


def table_summary(exact, inf, mc, sims):
    """Tab. RW-1 y RW-2: resumen por escenario."""
    rows = []
    base_up = sims["E1"]["outcome"] == 1
    for sc in MAIN_SCENARIOS:
        e, i, m = exact[sc.code], inf[sc.code], mc[sc.code]
        # Diferencia pareada vs E1 gracias a CRN (mismas U -> varianza menor)
        d = (sims[sc.code]["outcome"] == 1).astype(float) - base_up.astype(float)
        rows.append({
            "escenario": sc.code, "nombre": sc.name, "A": sc.A, "B": sc.B, "X0": sc.x0,
            "p": sc.p, "q": sc.q, "r": sc.r, "mu": round(sc.mu, 4), "T": sc.T,
            "P_compra_exacta": e["P_up"], "P_compra_MC": m["P_up"],
            "IC95_compra_inf": m["CI_up"][0], "IC95_compra_sup": m["CI_up"][1],
            "P_abandono_exacta": e["P_down"], "P_abandono_MC": m["P_down"],
            "P_inconclusa_exacta": e["P_inc"], "P_inconclusa_MC": m["P_inc"],
            "error_abs_compra": abs(m["P_up"] - e["P_up"]),
            "dif_compra_vs_E1_pp": 100 * d.mean(),
            "SE_dif_CRN_pp": 100 * d.std(ddof=1) / np.sqrt(len(d)),
            "no_compra_exacta": 1 - e["P_up"],
            "E_tau_compra_en_sesion": e["E_tau_up_in_session"],
            "E_tau_compra_en_sesion_MC": m["E_tau_up"],
            "E_tau_abandono_en_sesion": e["E_tau_down_in_session"],
            "E_tau_truncado": e["E_tau_trunc"],
            "seg_compra_en_sesion": DT_SECONDS * e["E_tau_up_in_session"],
            "E_X_cierre": e["mean_stopped"][-1], "deriva_libre_T": sc.x0 + sc.mu * sc.T,
            "u_compra_T_inf": i["u"], "v_abandono_T_inf": i["v"],
            "E_tau_T_inf": i["E_tau"], "SD_tau_T_inf": i["SD_tau"],
            "E_tau_compra_T_inf": i["E_tau_up"], "E_tau_abandono_T_inf": i["E_tau_down"],
            "lambda_1_Q": an.dominant_eigenvalue(sc),
        })
    df = pd.DataFrame(rows)
    cols1 = ["escenario", "nombre", "A", "B", "X0", "p", "q", "r", "mu", "T",
             "P_compra_exacta", "P_compra_MC", "IC95_compra_inf", "IC95_compra_sup",
             "P_abandono_exacta", "P_abandono_MC", "P_inconclusa_exacta", "P_inconclusa_MC",
             "error_abs_compra", "dif_compra_vs_E1_pp", "SE_dif_CRN_pp", "no_compra_exacta"]
    df[cols1].round(6).to_csv(TAB_DIR / "tabla_rw1_resumen_escenarios.csv", index=False)
    df[cols1].round(6).to_json(TAB_DIR / "tabla_rw1_resumen_escenarios.json",
                               orient="records", indent=2, force_ascii=False)
    cols2 = ["escenario"] + [c for c in df.columns if c not in cols1]
    df[cols2].round(4).to_csv(TAB_DIR / "tabla_rw2_tiempos_y_asintoticos.csv", index=False)
    return df


def run_sensitivity(U):
    """Paso 4: barridos E4.1 (p x B), E4.2 (X0), E4.3 (T y r)."""
    rows = []
    # E4.1: malla p x B, exacto + MC con N_GRID trayectorias (sub-bloque de U)
    U_grid = U[:N_GRID]
    Zp = np.zeros((len(GRID_B), len(GRID_P)))
    for i, B in enumerate(GRID_B):
        for j, p in enumerate(GRID_P):
            sc = replace(E1, code="E4.1", B=B, p=p, q=round(0.80 - p, 10))
            ex = an.finite_horizon(sc)["P_up"]
            mc = (sim.simulate(sc, U_grid)["outcome"] == 1).mean()
            Zp[i, j] = ex
            rows.append({"malla": "E4.1 p x B", "p": p, "q": sc.q, "r": sc.r, "B": B,
                         "X0": 0, "T": 60, "P_compra_exacta": ex, "P_compra_MC": mc})
    PP, BB = np.meshgrid(GRID_P, GRID_B)
    grid_pB = {"p": PP, "B": BB, "P_up": Zp}

    # E4.2: anclaje X0 bajo E1 y E3
    grid_x0 = {"x0": GRID_X0, "E1": [], "E3": []}
    for x0 in GRID_X0:
        for base in (E1, E3):
            sc = replace(base, x0=x0)
            ex = an.finite_horizon(sc)["P_up"]
            grid_x0[base.code].append(ex)
            rows.append({"malla": f"E4.2 X0 ({base.code})", "p": sc.p, "q": sc.q, "r": sc.r,
                         "B": sc.B, "X0": x0, "T": 60, "P_compra_exacta": ex})

    # E4.3a: horizonte T para E1, E2, E3 (+ límite T = infinito)
    grid_T = {"T": GRID_T}
    for base in (E1, E2, E3):
        vals = []
        for T in GRID_T:
            ex = an.finite_horizon(base, T)["P_up"]
            vals.append(ex)
            rows.append({"malla": f"E4.3 T ({base.code})", "p": base.p, "q": base.q,
                         "r": base.r, "B": base.B, "X0": base.x0, "T": T, "P_compra_exacta": ex})
        grid_T[base.code] = vals
        grid_T[f"{base.code}_inf"] = an.infinite_horizon(base)["u"]

    # E4.3b: inercia r con p* = p/(p+q) fijo = 0.5375 -> u(T=inf) no cambia
    for r in GRID_R:
        p = round(0.5375 * (1 - r), 10)
        sc = replace(E1, p=p, q=round(1 - r - p, 10), r=r)
        rows.append({"malla": "E4.3 r (p* fijo)", "p": sc.p, "q": sc.q, "r": r, "B": 10,
                     "X0": 0, "T": 60, "P_compra_exacta": an.finite_horizon(sc)["P_up"],
                     "u_T_inf": an.infinite_horizon(sc)["u"]})

    # Elasticidades locales alrededor de E1 (diferencias centradas)
    def P_up(**kw):
        return an.finite_horizon(replace(E1, **kw))["P_up"]
    base = P_up()
    h = 0.005
    elast = {
        "dP/dp (q ajusta, r fijo)": (P_up(p=E1.p + h, q=E1.q - h) - P_up(p=E1.p - h, q=E1.q + h)) / (2 * h),
        "dP/dX0 (por unidad)": (P_up(x0=1) - P_up(x0=-1)) / 2,
        "dP/dB (por unidad)": (P_up(B=11) - P_up(B=9)) / 2,
        "dP/dT (por paso)": (an.finite_horizon(E1, 61)["P_up"] - an.finite_horizon(E1, 59)["P_up"]) / 2,
    }
    df = pd.DataFrame(rows)
    df.round(6).to_csv(TAB_DIR / "tabla_rw3_sensibilidad_e4.csv", index=False)
    with open(TAB_DIR / "tabla_rw3_derivadas_locales_E1.json", "w") as f:
        json.dump({"P_compra_E1": float(base), **{k: float(v) for k, v in elast.items()}}, f, indent=2, ensure_ascii=False)
    return grid_pB, grid_x0, grid_T, elast


def main():
    TAB_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[RW] Semilla {SEED}, N = {N_SIM:,} trayectorias por escenario")
    U, exact, inf, mc, sims = run_main_scenarios()
    df = table_summary(exact, inf, mc, sims)
    grid_pB, grid_x0, grid_T, elast = run_sensitivity(U)

    focus = [s for s in MAIN_SCENARIOS if s.code in ("E1", "E2", "E3")]
    pl.fig_trajectories(E1, sims["E1"], exact, mc, focus)
    pl.fig_outcome_probabilities(MAIN_SCENARIOS, exact, mc)
    pl.fig_absorption_times(focus, exact, sims)
    pl.fig_sensitivity(grid_pB, grid_x0, grid_T)

    print("\nResumen (T = 60 pasos = 3 min):")
    print(df[["escenario", "P_compra_exacta", "P_compra_MC", "P_abandono_exacta",
              "P_inconclusa_exacta", "dif_compra_vs_E1_pp", "u_compra_T_inf"]]
          .round(4).to_string(index=False))
    print("\nDerivadas locales en E1:", {k: round(float(v), 4) for k, v in elast.items()})
    print("\nTodas las validaciones pasaron. Resultados en Random_Walks/results/")


if __name__ == "__main__":
    main()
