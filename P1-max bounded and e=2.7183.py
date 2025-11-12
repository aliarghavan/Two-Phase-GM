# ✅ Two-Phase Anaerobic Digestion Model
# Phase 1: First-order kinetics
# Phase 2: Gompertz model (with lag)
# Plateau = lambda2 - t_saturation (transition gap)
# Fixed e = 2.7183

import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import warnings, time, os

warnings.filterwarnings("ignore", category=RuntimeWarning)

# --- 1. Load dataset ---
file_path = "2Phase GM-Biogas per VS.xlsx"  # Ensure file in same folder as this script
if not os.path.exists(file_path):
    raise FileNotFoundError(f"❌ File not found: {file_path}")

df = pd.read_excel(file_path, header=None)

# --- 2. Extract data ---
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# --- 3. Define model (Phase1 + Phase2) ---
def two_phase_model(t, P1max, P2max, k, Rm, lam2):
    e = 2.7183  # fixed constant
    # Phase 1: first-order
    phase1 = P1max * (1 - np.exp(-k * t))
    # Phase 2: Gompertz with lag
    phase2 = P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam2 - t) + 1, -300, 200)))
    return phase1 + phase2

# --- 4. Parameter bounds (limit P1max ≤ 200) ---
lower_bounds = [10, 10, 0.01, 0.1, 0]
upper_bounds = [200, 1000, 1.5, 50, 100]

results = []

# --- 5. Fit each scenario ---
for i, scenario in enumerate(scenarios):
    print(f"⏳ Fitting {i+1}/{len(scenarios)}: {scenario} ...")
    start = time.time()

    y = data[i]
    initial_guess = [150, 150, 0.2, 5, 30]

    try:
        popt, _ = curve_fit(
            two_phase_model,
            time_points,
            y,
            p0=initial_guess,
            bounds=(lower_bounds, upper_bounds),
            maxfev=8000
        )

        P1max, P2max, k, Rm, lam2 = popt

        # (1) Compute saturation time (~99% of P1max)
        t_saturation = np.log(100) / k

        # (2) Plateau = lam2 - t_saturation
        plateau_duration = max(lam2 - t_saturation, 0)

        # (3) Model predictions
        y_pred = two_phase_model(time_points, *popt)
        r2 = r2_score(y, y_pred)
        rmse = np.sqrt(mean_squared_error(y, y_pred))
        mae = mean_absolute_error(y, y_pred)
        mape = np.mean(np.abs((y - y_pred) / np.maximum(y, 1e-6))) * 100

        results.append([
            scenario, P1max, P2max, k, Rm, lam2,
            t_saturation, plateau_duration, r2, rmse, mae, mape
        ])

        print(f"✅ Done: {scenario} | P1max={P1max:.1f}, P2max={P2max:.1f} | Plateau={plateau_duration:.2f} | R²={r2:.3f}")

    except Exception as ex:
        print(f"⚠️ Skipped {scenario} due to fitting error: {ex}")
        results.append([scenario] + [np.nan]*10)
        continue

# --- 6. Save results ---
columns = [
    "Scenario", "P1max", "P2max", "k", "Rm", "lambda2",
    "t_saturation (phase1)", "Plateau (λ2 - tsat)",
    "R²", "RMSE", "MAE", "MAPE (%)"
]

df_results = pd.DataFrame(results, columns=columns)
output_file = "TwoPhase_Plateau_FixedE.xlsx"
df_results.to_excel(output_file, index=False)
print(f"\n✅ Results saved to: {output_file}")

# --- 7. Show summary ---
df_sorted = df_results.sort_values(by="Plateau (λ2 - tsat)", ascending=True)
print("\n=== Plateau Duration Summary (shorter = better methane process) ===")
print(df_sorted[["Scenario", "Plateau (λ2 - tsat)", "R²"]].to_string(index=False))
