"""
Ultra-High-RPM Solid Nano/Micro-Nano Granular Bearing Physics Simulation Suite
Regimes: R1 (15k-60k RPM), R2 (60k-250k RPM), R3a (250k-500k RPM), R3b (500k-1,000k RPM)
Author: Abhishek Singh | Copyright (c) 2026 Abhishek Singh
Note: Physics-based simulation and sensitivity analysis only; not physical test data.
"""

import numpy as np
import pandas as pd

REGIMES = [
    {
        "regime": "R1_15k_60k",
        "rpm_lo": 15000.0,
        "rpm_hi": 60000.0,
        "dm_mm": 31.0,
        "ball_d_mm": 5.5,
        "n_balls": 12,
        "c0_um": 34.0,
        "fit_um": 6.0,
        "c_min_um": 4.0,
        "c_max_um": 38.0,
        "temp_cap_c": 160.0,
        "unbal_mean": 0.70,
        "unbal_std": 0.09,
        "fill_frac": 0.18,
        "ball_rho": 3.18,
        "ring_rho": 4.60,
        "cage_rho": 1.38,
        "cage_cte": 22.0,
        "ring_cte": 7.4,
    },
    {
        "regime": "R2_60k_250k",
        "rpm_lo": 60000.0,
        "rpm_hi": 250000.0,
        "dm_mm": 18.0,
        "ball_d_mm": 3.2,
        "n_balls": 12,
        "c0_um": 24.0,
        "fit_um": 1.5,
        "c_min_um": 3.5,
        "c_max_um": 30.0,
        "temp_cap_c": 185.0,
        "unbal_mean": 0.35,
        "unbal_std": 0.05,
        "fill_frac": 0.19,
        "ball_rho": 3.18,
        "ring_rho": 4.60,
        "cage_rho": 1.38,
        "cage_cte": 22.0,
        "ring_cte": 7.4,
    },
    {
        "regime": "R3a_250k_500k",
        "rpm_lo": 250000.0,
        "rpm_hi": 500000.0,
        "dm_mm": 9.5,
        "ball_d_mm": 1.8,
        "n_balls": 11,
        "c0_um": 19.0,
        "fit_um": 1.2,
        "c_min_um": 3.0,
        "c_max_um": 24.0,
        "temp_cap_c": 210.0,
        "unbal_mean": 0.30,
        "unbal_std": 0.04,
        "fill_frac": 0.19,
        "ball_rho": 3.18,
        "ring_rho": 4.60,
        "cage_rho": 1.38,
        "cage_cte": 22.0,
        "ring_cte": 7.4,
    },
    {
        "regime": "R3b_500k_1M",
        "rpm_lo": 500000.0,
        "rpm_hi": 1000000.0,
        "dm_mm": 5.5,
        "ball_d_mm": 1.1,
        "n_balls": 10,
        "c0_um": 16.0,
        "fit_um": 1.2,
        "c_min_um": 2.0,
        "c_max_um": 18.0,
        "temp_cap_c": 240.0,
        "unbal_mean": 0.30,
        "unbal_std": 0.04,
        "fill_frac": 0.19,
        "ball_rho": 2.95,
        "ring_rho": 4.50,
        "cage_rho": 1.15,
        "cage_cte": 14.0,
        "ring_cte": 5.5,
    },
]


def simulate_granular_bearing(
    dp_um: float = 4.0,
    gap_um: float = 1.15,
    cv_p: float = 0.10,
    cv_g: float = 0.10,
    mu_base: float = 0.028,
    k_chan: float = 98.0,
    restit: float = 0.91,
    slip_limit: float = 0.10,
    n_samples: int = 4000,
    seed: int = 2026,
) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []

    for reg in REGIMES:
        rpm = np.exp(rng.uniform(np.log(reg["rpm_lo"]), np.log(reg["rpm_hi"]), n_samples))
        omega = 2.0 * np.pi * rpm / 60.0
        ndm = rpm * reg["dm_mm"]
        unbal = np.clip(rng.normal(reg["unbal_mean"], reg["unbal_std"], n_samples), 0.05, 1.50)

        dp = np.clip(rng.normal(dp_um, dp_um * cv_p, n_samples), 0.1, None)
        gap = np.clip(rng.normal(gap_um, gap_um * cv_g, n_samples), 0.08, None)

        breakage = np.clip(
            0.02 + 0.10 * ((ndm / 1.5e6) ** 0.75) * (1.10 - 0.30 * restit),
            0.015,
            0.30,
        )
        ratio = (dp * (1.0 - 0.45 * breakage)) / gap

        burst = 1.0 + 0.18 * rng.exponential(scale=0.35, size=n_samples) * ((ndm / 1.0e6) ** 0.45)
        mu_inter = mu_base * burst

        slip_loss = np.clip(
            0.012
            + 0.18 * np.exp(-2.2 * np.maximum(ratio - 1.5, 0.0))
            + 0.14 * breakage * np.exp(-1.1 * np.maximum(ratio - 2.0, 0.0))
            + 0.015 * ((ndm / 1.0e6) ** 0.7) * (unbal / 0.35),
            0.0,
            0.85,
        )
        leak_idx = slip_loss / slip_limit

        fluid_f = np.clip(
            ((rpm / 22000.0) ** 0.42) * restit * ((0.19 / max(reg["fill_frac"], 0.08)) ** 0.35),
            0.25,
            1.35,
        )
        jam_idx = np.clip(
            (0.58 / np.clip(fluid_f, 0.25, 1.35))
            * ((reg["fill_frac"] / 0.19) ** 0.70)
            * (1.0 + 0.12 * np.maximum(0.0, 1.6 - ratio)),
            0.10,
            3.00,
        )
        starv_idx = (
            0.36
            * ((ndm / 8.0e5) ** 0.25)
            * (mu_inter / 0.032)
            * (0.88 / np.clip(fluid_f, 0.35, 1.35))
            * (1.0 + 0.35 * np.maximum(0.0, jam_idx - 1.0) + 1.5 * np.maximum(0.0, slip_loss - 0.08))
        )

        omega_c = 0.45 * omega
        r_orbit_m = 0.5 * reg["dm_mm"] * 1e-3
        mass_ball_kg = ((np.pi / 6.0) * ((reg["ball_d_mm"] * 1e-3) ** 3)) * (reg["ball_rho"] * 1000.0)
        f_cent_n = mass_ball_kg * r_orbit_m * (omega_c ** 2) * (0.65 + 0.35 * unbal)

        q_fric_w = 0.08 * reg["n_balls"] * f_cent_n * (r_orbit_m * omega_c) * mu_inter
        q_wind_w = 1.8e-10 * ((reg["dm_mm"] / 10.0) ** 3.2) * (rpm ** 1.85) * (0.7 + 0.3 * unbal)
        r_th = (4.2 / max(reg["dm_mm"], 4.0)) * (85.0 / max(k_chan, 20.0))
        temp_c = 40.0 + 1.15 * (q_fric_w + q_wind_w) * r_th + 5.0 + 25.0 * np.maximum(0.0, slip_loss - slip_limit)

        delta_th = np.clip(rng.normal(0.18 * (temp_c - 40.0) * (reg["ring_cte"] / 7.4), 0.7, n_samples), 0.3, None)
        delta_cent = 0.015 * ((ndm / 1.0e6) ** 1.4) * (reg["ring_rho"] / 4.5)
        c_hot = (reg["c0_um"] - reg["fit_um"]) - delta_th - delta_cent
        whirl = np.minimum(
            3.5 * (reg["cage_rho"] / 1.38) * (reg["cage_cte"] / 22.0) * ((ndm / 8.0e5) ** 0.85) * unbal,
            np.maximum(c_hot, 0.0) + 4.0,
        )

        passed = (
            (c_hot >= reg["c_min_um"])
            & (c_hot <= reg["c_max_um"])
            & (whirl <= reg["c_max_um"])
            & (jam_idx <= 1.0)
            & (leak_idx <= 1.0)
            & (starv_idx <= 1.0)
            & (temp_c <= reg["temp_cap_c"])
        )

        rows.append(
            {
                "regime": reg["regime"],
                "yield_pct": round(float(100.0 * np.mean(passed)), 2),
                "slip_p95_pct": round(float(100.0 * np.percentile(slip_loss, 95)), 1),
                "jam_p95": round(float(np.percentile(jam_idx, 95)), 3),
                "starv_p95": round(float(np.percentile(starv_idx, 95)), 3),
                "temp_p95_c": round(float(np.percentile(temp_c, 95)), 1),
            }
        )

    return pd.DataFrame(rows)


if __name__ == "__main__":
    df_out = simulate_granular_bearing(dp_um=4.0, gap_um=1.15)
    print(df_out.to_string(index=False))
