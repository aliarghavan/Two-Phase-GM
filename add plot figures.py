# ✅ Two-Phase Anaerobic Digestion Model
# Phase 1: First-order kinetics
# Phase 2: Gompertz model (with lag)
# Plateau = lambda2 - t_saturation (transition gap)
# Fixed e = 2.7183

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import warnings, time, os

warnings.filterwarnings("ignore", category=RuntimeWarning)

# --- 1. Load dataset ---
file_path = "2Phase GM-Biogas per VS.xlsx"  # Ensure file is in same folder as this script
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
predicted_rows = []
actual_rows = []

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

        # Save as row (Scenario + all time point values)
        predicted_rows.append([scenario] + list(y_pred))
        actual_rows.append([scenario] + list(y))

        print(f"✅ Done: {scenario} | P1max={P1max:.1f}, P2max={P2max:.1f} | Plateau={plateau_duration:.2f} | R²={r2:.3f}")

    except Exception as ex:
        print(f"⚠️ Skipped {scenario} due to fitting error: {ex}")
        results.append([scenario] + [np.nan]*10)
        predicted_rows.append([scenario] + [np.nan]*len(time_points))
        actual_rows.append([scenario] + [np.nan]*len(time_points))
        continue

# --- 6. Save results summary ---
columns = [
    "Scenario", "P1max", "P2max", "k", "Rm", "lambda2",
    "t_saturation (phase1)", "Plateau (λ2 - tsat)",
    "R²", "RMSE", "MAE", "MAPE (%)"
]
df_results = pd.DataFrame(results, columns=columns)
df_results.to_excel("TwoPhase_Plateau_FixedE.xlsx", index=False)
print("\n✅ Summary results saved to: TwoPhase_Plateau_FixedE.xlsx")

# --- 7. Save actual & predicted (rows = scenarios, cols = time points) ---
time_headers = [f"t={t}" for t in time_points]
df_actual = pd.DataFrame(actual_rows, columns=["Scenario"] + time_headers)
df_predicted = pd.DataFrame(predicted_rows, columns=["Scenario"] + time_headers)

df_actual.to_excel("Actual_All_Scenarios_byRow.xlsx", index=False)
df_predicted.to_excel("Predicted_All_Scenarios_byRow.xlsx", index=False)

print("✅ Saved actual and predicted values (scenarios by rows).")

# --- 8. Plot all scenarios (actual only) ---
plt.figure(figsize=(20, 12))
for i, scenario in enumerate(scenarios):
    plt.plot(time_points, data[i], label=scenario)
plt.title("Actual Methane Yield - All Scenarios")
plt.xlabel("Time")
plt.ylabel("Methane Yield (mL/g VS)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("Actual_All_Scenarios.png", dpi=300)
plt.show()

# --- 9. Plot all scenarios (predicted only) ---
plt.figure(figsize=(20, 12))
for i, scenario in enumerate(scenarios):
    plt.plot(time_points, two_phase_model(time_points, *curve_fit(
        two_phase_model, time_points, data[i], p0=[150, 150, 0.2, 5, 30],
        bounds=(lower_bounds, upper_bounds), maxfev=8000
    )[0]), label=scenario)
plt.title("Predicted Methane Yield - All Scenarios")
plt.xlabel("Time")
plt.ylabel("Methane Yield (mL/g VS)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("Predicted_All_Scenarios.png", dpi=300)
plt.show()

print("\n✅ Plots for actual and predicted values saved successfully.")
