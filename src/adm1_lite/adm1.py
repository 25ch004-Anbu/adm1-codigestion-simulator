"""4-state ADM1-lite CSTR ODE model showing stable vs OLR-shock souring."""
from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def simulate_adm1_lite(t_days: np.ndarray, s_in_g_l: float = 25.0, hrt_d: float = 20.0) -> dict[str, np.ndarray]:
    def rhs(_t: float, y: np.ndarray) -> np.ndarray:
        s, vfa, x1, x2 = [max(float(v), 0.0) for v in y]
        d = 1.0 / hrt_d
        mu1 = 0.8 * s / (1.5 + s)
        mu2 = 0.35 * vfa / (0.6 + vfa + (vfa**2) / 3.5)  # Haldane VFA inhibition
        ds = d * (s_in_g_l - s) - (mu1 / 0.12) * x1
        dvfa = -d * vfa + 0.72 * (mu1 / 0.12) * x1 - (mu2 / 0.08) * x2
        dx1 = (mu1 - 0.02 - d) * x1
        dx2 = (mu2 - 0.01 - d) * x2
        return np.array([ds, dvfa, dx1, dx2])
    sol = solve_ivp(rhs, (float(t_days[0]), float(t_days[-1])), [2.0, 0.4, 2.0, 1.2], t_eval=t_days, method="Radau")
    vfa = np.maximum(sol.y[1], 0.0)
    x2 = np.maximum(sol.y[3], 0.0)
    mu2_arr = 0.35 * vfa / (0.6 + vfa + (vfa**2) / 3.5)
    ch4_rate = 0.35 * (mu2_arr / 0.08) * x2  # L CH4/(L*d) approx
    return {"t_d": t_days, "S": sol.y[0], "VFA": vfa, "X_meth": x2, "CH4_L_Ld": ch4_rate}
