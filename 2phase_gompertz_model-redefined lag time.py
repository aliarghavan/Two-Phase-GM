

# Load the dataset
file_path = "/content/Project 3.TWO phase Gompertz-Biogas per VS.xlsx"
df = pd.read_excel(file_path, header=None)

# Extract time points from the first row
time_points = df.iloc[0, 1:].values.astype(float)

# Extract scenario names and data
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz Model function
def two_phase_AD(t, P1max, P2max, k, Rm, e, lam):
    return (P1max * (1 - np.exp(-k * t)) +
            P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam - t) + 1, -500, 500))))

# Initialize storage for results
results = []

# Set up the plot
plt.figure(figsize=(10, 6))

# Iterate over each scenario
for i, scenario in enumerate(scenarios):
    methane_yield = data[i]

    # Initial parameter guesses
    initial_guesses = [50, 50, 0.1, 5, np.e, 10]

    try:
        # Fit the model to the data
        params, _ = curve_fit(two_phase_AD, time_points, methane_yield, p0=initial_guesses, maxfev=10000)

        # Generate fitted values
        fitted_methane = two_phase_AD(time_points, *params)

        # Calculate evaluation metrics
        r2 = r2_score(methane_yield, fitted_methane)
        rmse = np.sqrt(mean_squared_error(methane_yield, fitted_methane))
        mae = mean_absolute_error(methane_yield, fitted_methane)

        # Avoid division by zero in MAPE calculation
        nonzero_mask = methane_yield != 0
        if np.any(nonzero_mask):
            mape = np.mean(np.abs((methane_yield[nonzero_mask] - fitted_methane[nonzero_mask]) / methane_yield[nonzero_mask])) * 100
        else:
            mape = np.nan  # Assign NaN if all values are zero

        # Store results
        results.append([scenario, *params, r2, rmse, mae, mape])

        # Plot observed and fitted data
        plt.scatter(time_points, methane_yield, label=f"{scenario} (Observed)", alpha=0.6)
        plt.plot(time_points, fitted_methane, linestyle="--", label=f"{scenario} (Fitted)")

        # Annotate R² beside the plot
        #plt.text(time_points[-1], fitted_methane[-1], f"R²: {r2:.3f}", fontsize=10)

    except (RuntimeError, OverflowError):
        results.append([scenario] + [np.nan] * 10)

# Finalize the plot
plt.xlabel("Time (days)")
plt.ylabel("Methane Yield")
plt.title("Two-Phase Gompertz Model Fit for All Scenarios")
plt.legend()
plt.show()

# Create a dataframe for the results
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam", "R-squared (R²)", "RMSE", "MAE", "MAPE (%)"]
results_df = pd.DataFrame(results, columns=columns)

# Display the results
print(results_df.to_string(index=False))  # Prints the results in a readable format
# OR
results_df.to_csv("gompertz_model_results.csv", index=False)  # Saves to CSV file
# OR
results_df.to_excel("gompertz_model_results.xlsx", index=False)  # Saves to Excel file

"""# Better plot of the above"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Load the dataset
file_path = "/content/Project 3.TWO phase Gompertz-Biogas per VS.xlsx"
df = pd.read_excel(file_path, header=None)

# Extract time points from the first row
time_points = df.iloc[0, 1:].values.astype(float)

# Extract scenario names and data
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz Model function
def two_phase_AD(t, P1max, P2max, k, Rm, e, lam):
    return (P1max * (1 - np.exp(-k * t)) +
            P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam - t) + 1, -500, 500))))

# Initialize storage for results
results = []

# Set up the plot
plt.figure(figsize=(12, 8))

# Iterate over each scenario
for i, scenario in enumerate(scenarios):
    methane_yield = data[i]

    # Initial parameter guesses
    initial_guesses = [50, 50, 0.1, 5, np.e, 10]

    try:
        # Fit the model to the data
        params, _ = curve_fit(two_phase_AD, time_points, methane_yield, p0=initial_guesses, maxfev=10000)

        # Generate fitted values
        fitted_methane = two_phase_AD(time_points, *params)

        # Calculate evaluation metrics
        r2 = r2_score(methane_yield, fitted_methane)
        rmse = np.sqrt(mean_squared_error(methane_yield, fitted_methane))
        mae = mean_absolute_error(methane_yield, fitted_methane)

        # Avoid division by zero in MAPE calculation
        nonzero_mask = methane_yield != 0
        if np.any(nonzero_mask):
            mape = np.mean(np.abs((methane_yield[nonzero_mask] - fitted_methane[nonzero_mask]) / methane_yield[nonzero_mask])) * 100
        else:
            mape = np.nan  # Assign NaN if all values are zero

        # Store results
        results.append([scenario, *params, r2, rmse, mae, mape])

        # Plot observed and fitted data
        plt.scatter(time_points, methane_yield, label=f"{scenario} (Observed)", alpha=0.6, s=10)
        plt.plot(time_points, fitted_methane, linestyle="--", label=f"{scenario} (Fitted)")

        # Annotate R² beside the plot with adjusted position
        #plt.text(time_points[-1] + 1, fitted_methane[-1], f"R²: {r2:.3f}", fontsize=9, bbox=dict(facecolor='white', alpha=0.5))

    except (RuntimeError, OverflowError):
        results.append([scenario] + [np.nan] * 10)

# Finalize the plot
plt.xlabel("Time (days)")
plt.ylabel("Methane Yield")
plt.title("Two-Phase Gompertz Model Fit for All Scenarios")
plt.legend(fontsize=8, loc='upper left', bbox_to_anchor=(1, 1))
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# Create a dataframe for the results
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam", "R-squared (R²)", "RMSE", "MAE", "MAPE (%)"]
results_df = pd.DataFrame(results, columns=columns)

# Display the results
print(results_df.to_string(index=False))  # Prints the results in a readable format
# OR
results_df.to_csv("gompertz_model_results.csv", index=False)  # Saves to CSV file
# OR
results_df.to_excel("gompertz_model_results.xlsx", index=False)  # Saves to Excel file

"""# 2Phase Gompertz model for LMH"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Load the dataset
file_path = "/content/LMH.xlsx"
df = pd.read_excel(file_path, header=None)

# Extract time points from the first row
time_points = df.iloc[0, 1:].values.astype(float)

# Extract scenario names and data
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz Model function
def two_phase_AD(t, P1max, P2max, k, Rm, e, lam):
    return (P1max * (1 - np.exp(-k * t)) +
            P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam - t) + 1, -500, 500))))

# Initialize storage for results
results = []

# Set up the plot
plt.figure(figsize=(12, 8))

# Iterate over each scenario
for i, scenario in enumerate(scenarios):
    methane_yield = data[i]

    # Initial parameter guesses
    initial_guesses = [50, 50, 0.1, 5, np.e, 10]

    try:
        # Fit the model to the data
        params, _ = curve_fit(two_phase_AD, time_points, methane_yield, p0=initial_guesses, maxfev=10000)

        # Generate fitted values
        fitted_methane = two_phase_AD(time_points, *params)

        # Calculate evaluation metrics
        r2 = r2_score(methane_yield, fitted_methane)
        rmse = np.sqrt(mean_squared_error(methane_yield, fitted_methane))
        mae = mean_absolute_error(methane_yield, fitted_methane)

        # Avoid division by zero in MAPE calculation
        nonzero_mask = methane_yield != 0
        if np.any(nonzero_mask):
            mape = np.mean(np.abs((methane_yield[nonzero_mask] - fitted_methane[nonzero_mask]) / methane_yield[nonzero_mask])) * 100
        else:
            mape = np.nan  # Assign NaN if all values are zero

        # Store results
        results.append([scenario, *params, r2, rmse, mae, mape])

        # Plot observed and fitted data
        plt.scatter(time_points, methane_yield, label=f"{scenario} (Observed)", alpha=0.6, s=10)
        plt.plot(time_points, fitted_methane, linestyle="--", label=f"{scenario} (Fitted)")

        # Annotate R² beside the plot with adjusted position
        #plt.text(time_points[-1] + 1, fitted_methane[-1], f"R²: {r2:.3f}", fontsize=9, bbox=dict(facecolor='white', alpha=0.5))

    except (RuntimeError, OverflowError):
        results.append([scenario] + [np.nan] * 10)

# Finalize the plot
plt.xlabel("Time (days)")
plt.ylabel("Methane Yield")
plt.title("Two-Phase Gompertz Model Fit for L, M, H Scenarios")
plt.legend(fontsize=8, loc='upper left', bbox_to_anchor=(1, 1))
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# Create a dataframe for the results
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam", "R-squared (R²)", "RMSE", "MAE", "MAPE (%)"]
results_df = pd.DataFrame(results, columns=columns)

# Display the results
print(results_df.to_string(index=False))  # Prints the results in a readable format
# OR
#results_df.to_csv("gompertz_model_results.csv", index=False)  # Saves to CSV file
# OR
#results_df.to_excel("gompertz_model_results.xlsx", index=False)  # Saves to Excel file

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Load the dataset
file_path = "/content/LMH.xlsx"
df = pd.read_excel(file_path, header=None)

# Extract time points from the first row
time_points = df.iloc[0, 1:].values.astype(float)

# Extract scenario names and data
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz Model function
def two_phase_AD(t, P1max, P2max, k, Rm, e, lam):
    return (P1max * (1 - np.exp(-k * t)) +
            P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam - t) + 1, -500, 500))))

# Initialize storage for results
results = []

# Set up the plot
plt.figure(figsize=(12, 8))

# Select scenarios to annotate
annotate_scenarios = {"L", "M", "H"}  # Adjust this set based on the exact scenario names

# Iterate over each scenario
for i, scenario in enumerate(scenarios):
    methane_yield = data[i]

    # Initial parameter guesses
    initial_guesses = [50, 50, 0.1, 5, np.e, 10]

    try:
        # Fit the model to the data
        params, _ = curve_fit(two_phase_AD, time_points, methane_yield, p0=initial_guesses, maxfev=10000)

        # Generate fitted values
        fitted_methane = two_phase_AD(time_points, *params)

        # Calculate evaluation metrics
        r2 = r2_score(methane_yield, fitted_methane)
        rmse = np.sqrt(mean_squared_error(methane_yield, fitted_methane))
        mae = mean_absolute_error(methane_yield, fitted_methane)

        # Avoid division by zero in MAPE calculation
        nonzero_mask = methane_yield != 0
        if np.any(nonzero_mask):
            mape = np.mean(np.abs((methane_yield[nonzero_mask] - fitted_methane[nonzero_mask]) / methane_yield[nonzero_mask])) * 100
        else:
            mape = np.nan  # Assign NaN if all values are zero

        # Store results
        results.append([scenario, *params, r2, rmse, mae, mape])

        # Plot observed and fitted data
        plt.scatter(time_points, methane_yield, label=f"{scenario} (Observed)", alpha=0.6, s=10)
        plt.plot(time_points, fitted_methane, linestyle="--", label=f"{scenario} (Fitted)")

        # Annotate R² beside the plot only for selected scenarios
        #if scenario in annotate_scenarios:
            #plt.text(time_points[-1] + 1, fitted_methane[-1], f"R²: {r2:.3f}", fontsize=9, bbox=dict(facecolor='white', alpha=0.5))

    except (RuntimeError, OverflowError):
       results.append([scenario] + [np.nan] * 10)

# Finalize the plot
plt.xlabel("Time (days)")
plt.ylabel("Methane Yield (mL/gTCOD)")
plt.title("Two-Phase Gompertz Model Fit for L, M, H Scenarios")
plt.legend(fontsize=8, loc='upper left', bbox_to_anchor=(1, 1))
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# Create a dataframe for the results
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam", "R-squared (R²)", "RMSE", "MAE", "MAPE (%)"]
results_df = pd.DataFrame(results, columns=columns)

# Print results
print(results_df.to_string(index=False))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Load the dataset
file_path = "/content/LMH.xlsx"
df = pd.read_excel(file_path, header=None)

# Extract time points from the first row
time_points = df.iloc[0, 1:].values.astype(float)

# Extract scenario names and data
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz Model function
def two_phase_AD(t, P1max, P2max, k, Rm, e, lam):
    return (P1max * (1 - np.exp(-k * t)) +
            P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam - t) + 1, -500, 500))))

# Initialize storage for results
results = []

# Set up the plot
plt.figure(figsize=(12, 8))

# Select scenarios to annotate
annotate_scenarios = {"L", "M", "H"}  # Adjust this set based on the exact scenario names

# Iterate over each scenario
for i, scenario in enumerate(scenarios):
    methane_yield = data[i]

    # Initial parameter guesses
    initial_guesses = [50, 50, 0.1, 5, np.e, 10]

    try:
        # Fit the model to the data
        params, _ = curve_fit(two_phase_AD, time_points, methane_yield, p0=initial_guesses, maxfev=10000)

        # Generate fitted values
        fitted_methane = two_phase_AD(time_points, *params)

        # Calculate evaluation metrics
        r2 = r2_score(methane_yield, fitted_methane)
        rmse = np.sqrt(mean_squared_error(methane_yield, fitted_methane))
        mae = mean_absolute_error(methane_yield, fitted_methane)

        # Avoid division by zero in MAPE calculation
        nonzero_mask = methane_yield != 0
        if np.any(nonzero_mask):
            mape = np.mean(np.abs((methane_yield[nonzero_mask] - fitted_methane[nonzero_mask]) / methane_yield[nonzero_mask])) * 100
        else:
            mape = np.nan  # Assign NaN if all values are zero

        # Store results
        results.append([scenario, *params, r2, rmse, mae, mape])

        # Plot observed and fitted data
        plt.scatter(time_points, methane_yield, label=f"{scenario} (Observed)", alpha=0.6, s=10)
        plt.plot(time_points, fitted_methane, linestyle="--", label=f"{scenario} (Fitted)")

        # Annotate R² and labels beside the plot only for selected scenarios
        if scenario in annotate_scenarios:
            x_pos = time_points[-1] + 1
            y_pos = fitted_methane[-1]
            plt.text(x_pos, y_pos, f"{scenario}\nR²: {r2:.3f}", fontsize=9,
                     bbox=dict(facecolor='white', alpha=0.5), ha='left')

    except (RuntimeError, OverflowError):
        results.append([scenario] + [np.nan] * 10)

# Finalize the plot
plt.xlabel("Time (days)")
plt.ylabel("Methane Yield")
plt.title("Two-Phase Gompertz Model Fit for L, M, H Scenarios")
plt.legend(fontsize=8, loc='upper left', bbox_to_anchor=(1, 1))
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# Create a dataframe for the results
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam", "R-squared (R²)", "RMSE", "MAE", "MAPE (%)"]
results_df = pd.DataFrame(results, columns=columns)

# Print results
print(results_df.to_string(index=False))

"""# 2Phase Gompertz model for 15L15M15H"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Load the dataset
file_path = "/content/15L15M15H.xlsx"
df = pd.read_excel(file_path, header=None)

# Extract time points from the first row
time_points = df.iloc[0, 1:].values.astype(float)

# Extract scenario names and data
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz Model function
def two_phase_AD(t, P1max, P2max, k, Rm, e, lam):
    return (P1max * (1 - np.exp(-k * t)) +
            P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam - t) + 1, -500, 500))))

# Initialize storage for results
results = []

# Set up the plot
plt.figure(figsize=(12, 8))

# Select scenarios to annotate
annotate_scenarios = {"15L", "15M", "15H"}  # Adjust this set based on the exact scenario names

# Iterate over each scenario
for i, scenario in enumerate(scenarios):
    methane_yield = data[i]

    # Initial parameter guesses
    initial_guesses = [50, 50, 0.1, 5, np.e, 10]

    try:
        # Fit the model to the data
        params, _ = curve_fit(two_phase_AD, time_points, methane_yield, p0=initial_guesses, maxfev=10000)

        # Generate fitted values
        fitted_methane = two_phase_AD(time_points, *params)

        # Calculate evaluation metrics
        r2 = r2_score(methane_yield, fitted_methane)
        rmse = np.sqrt(mean_squared_error(methane_yield, fitted_methane))
        mae = mean_absolute_error(methane_yield, fitted_methane)

        # Avoid division by zero in MAPE calculation
        nonzero_mask = methane_yield != 0
        if np.any(nonzero_mask):
            mape = np.mean(np.abs((methane_yield[nonzero_mask] - fitted_methane[nonzero_mask]) / methane_yield[nonzero_mask])) * 100
        else:
            mape = np.nan  # Assign NaN if all values are zero

        # Store results
        results.append([scenario, *params, r2, rmse, mae, mape])

        # Plot observed and fitted data
        plt.scatter(time_points, methane_yield, label=f"{scenario} (Observed)", alpha=0.6, s=10)
        plt.plot(time_points, fitted_methane, linestyle="--", label=f"{scenario} (Fitted)")

        # Annotate R² beside the plot only for selected scenarios
        #if scenario in annotate_scenarios:
            #plt.text(time_points[-1] + 1, fitted_methane[-1], f"R²: {r2:.3f}", fontsize=9, bbox=dict(facecolor='white', alpha=0.5))

    except (RuntimeError, OverflowError):
       results.append([scenario] + [np.nan] * 10)

# Finalize the plot
plt.xlabel("Time (days)")
plt.ylabel("Methane Yield (mL/gTCOD)")
plt.title("Two-Phase Gompertz Model Fit for 15L, 15M, 15H Scenarios")
plt.legend(fontsize=8, loc='upper left', bbox_to_anchor=(1, 1))
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# Create a dataframe for the results
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam", "R-squared (R²)", "RMSE", "MAE", "MAPE (%)"]
results_df = pd.DataFrame(results, columns=columns)

# Print results
print(results_df.to_string(index=False))

"""# Redefined 2Phase GM: per VS with iteration

here again the first phase is a first-order kinetic model, yet we define a lambda1 as the midpoint (time to reach 50% of P1max) for the first-phase exponential rise. So, we can define plateau as well which is equal to the difference between lambda2 and the saturation time of the first phase
"""

import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# Load your Excel file
file_path = "/content/2Phase GM-Biogas per VS.xlsx"  # Update this if needed
df = pd.read_excel(file_path, header=None)

# Time and data extraction
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define 2-phase model (excluding λ1 from fitting)
def two_phase_modified(t, P1max, P2max, k, Rm, e, lam2):
    phase1 = P1max * (1 - np.exp(-k * t))
    phase2 = P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam2 - t) + 1, -500, 500)))
    return phase1 + phase2

# Results storage
results = []

for i, scenario in enumerate(scenarios):
    y = data[i]
    initial_guess = [150, 150, 0.2, 5, np.e, 30]  # Guess for [P1max, P2max, k, Rm, e, lam2]

    try:
        popt, _ = curve_fit(two_phase_modified, time_points, y, p0=initial_guess, maxfev=10000)
        P1max, P2max, k, Rm, e, lam2 = popt

        # Compute fixed λ1 and plateau duration
        lam1 = np.log(2) / k
        t_fine = np.linspace(min(time_points), max(time_points), 500)
        phase1 = P1max * (1 - np.exp(-k * t_fine))
        sat_threshold = 0.99 * P1max
        t_plateau_start = t_fine[np.argmax(phase1 >= sat_threshold)]
        plateau = lam2 - t_plateau_start

        results.append([scenario, P1max, P2max, k, Rm, e, lam2, lam1, plateau])

    except Exception as err:
        results.append([scenario] + [np.nan] * 8)

# Make DataFrame
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam2", "lam1", "Plateau"]
results_df = pd.DataFrame(results, columns=columns)

# Show result
print(results_df.to_string(index=False))

"""# Fixing negative values for lam1 and plateau"""

import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# Load the dataset
file_path = "/content/2Phase GM-Biogas per VS.xlsx"  # Update path if needed
df = pd.read_excel(file_path, header=None)

# Extract time and data
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define Two-Phase Gompertz function (λ₁ derived)
def two_phase_modified(t, P1max, P2max, k, Rm, e, lam2):
    phase1 = P1max * (1 - np.exp(-k * t))
    phase2 = P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam2 - t) + 1, -500, 500)))
    return phase1 + phase2

# Results container
results = []

# Loop through each scenario
for i, scenario in enumerate(scenarios):
    y = data[i]
    initial_guess = [150, 150, 0.2, 5, np.e, 30]  # [P1max, P2max, k, Rm, e, lam2]
    bounds = ([0, 0, 0.0001, 0, 0.1, 0], [np.inf]*6)  # enforce positivity

    try:
        popt, _ = curve_fit(two_phase_modified, time_points, y, p0=initial_guess, bounds=bounds, maxfev=10000)
        P1max, P2max, k, Rm, e, lam2 = popt

        # Compute λ1 and plateau
        lam1 = np.log(2) / k
        t_fine = np.linspace(min(time_points), max(time_points), 500)
        phase1 = P1max * (1 - np.exp(-k * t_fine))
        sat_threshold = 0.99 * P1max
        t_plateau_start = t_fine[np.argmax(phase1 >= sat_threshold)]
        plateau = lam2 - t_plateau_start

        # Force cleanup to prevent negative time outputs
        lam1 = max(lam1, 0)
        plateau = max(plateau, 0)

        results.append([scenario, P1max, P2max, k, Rm, e, lam2, lam1, plateau])

    except Exception as e:
        print(f"Fit failed for {scenario}: {e}")
        results.append([scenario] + [np.nan]*8)

# Build DataFrame
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam2", "lam1", "Plateau"]
results_df = pd.DataFrame(results, columns=columns)

# Display
print(results_df.to_string(index=False))

"""# Fixing bad values for P1max and P2max for some scenarios"""

import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# Load your dataset
file_path = "/content/2Phase GM-Biogas per VS.xlsx"  # Update path if needed
df = pd.read_excel(file_path, header=None)

# Extract time points and data
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz Model (λ₁ computed, not fitted)
def two_phase_modified(t, P1max, P2max, k, Rm, e, lam2):
    phase1 = P1max * (1 - np.exp(-k * t))
    phase2 = P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam2 - t) + 1, -500, 500)))
    return phase1 + phase2

# Results container
results = []

# Realistic biological bounds
lower_bounds = [10, 10, 0.01, 0.1, 0.1, 0]
upper_bounds = [1000, 1000, 1.5, 50, 20, 50]

# Fit each scenario
for i, scenario in enumerate(scenarios):
    y = data[i]
    initial_guess = [150, 150, 0.2, 5, np.e, 30]

    try:
        popt, _ = curve_fit(
            two_phase_modified,
            time_points,
            y,
            p0=initial_guess,
            bounds=(lower_bounds, upper_bounds),
            maxfev=10000
        )
        P1max, P2max, k, Rm, e, lam2 = popt

        # Calculate λ1 and plateau
        lam1 = np.log(2) / k
        t_fine = np.linspace(min(time_points), max(time_points), 500)
        phase1 = P1max * (1 - np.exp(-k * t_fine))
        sat_threshold = 0.99 * P1max
        t_plateau_start = t_fine[np.argmax(phase1 >= sat_threshold)]
        plateau = lam2 - t_plateau_start

        # Sanitize outputs
        lam1 = max(lam1, 0)
        plateau = max(plateau, 0)

        # Basic validation: flag suspicious ratios
        if P1max > 3 * P2max or P2max > 3 * P1max:
            print(f"⚠️ Warning: Imbalanced phases for {scenario}: P1max={P1max:.1f}, P2max={P2max:.1f}")

        results.append([scenario, P1max, P2max, k, Rm, e, lam2, lam1, plateau])

    except Exception as e:
        print(f"❌ Fit failed for {scenario}: {e}")
        results.append([scenario] + [np.nan]*8)

# Create and display results
columns = ["Scenario", "P1max", "P2max", "k", "Rm", "e", "lam2", "lam1", "Plateau"]
results_df = pd.DataFrame(results, columns=columns)
print(results_df.to_string(index=False))

"""# Adding evaluation metrics to the output table"""

import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Load your dataset
file_path = "/content/2Phase GM-Biogas per VS.xlsx"  # Update this if needed
df = pd.read_excel(file_path, header=None)

# Extract time and data
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz model (with λ₁ computed)
def two_phase_modified(t, P1max, P2max, k, Rm, e, lam2):
    phase1 = P1max * (1 - np.exp(-k * t))
    phase2 = P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam2 - t) + 1, -500, 500)))
    return phase1 + phase2

# Bounds for biologically realistic fitting
lower_bounds = [10, 10, 0.01, 0.1, 0.1, 0]
upper_bounds = [1000, 1000, 1.5, 50, 20, 50]

# Results container
results = []

# Loop through scenarios
for i, scenario in enumerate(scenarios):
    y = data[i]
    initial_guess = [150, 150, 0.2, 5, np.e, 30]

    try:
        popt, _ = curve_fit(
            two_phase_modified,
            time_points,
            y,
            p0=initial_guess,
            bounds=(lower_bounds, upper_bounds),
            maxfev=10000
        )
        P1max, P2max, k, Rm, e, lam2 = popt

        # Derived values
        lam1 = max(np.log(2) / k, 0)

        t_fine = np.linspace(min(time_points), max(time_points), 500)
        phase1 = P1max * (1 - np.exp(-k * t_fine))
        sat_threshold = 0.99 * P1max
        t_plateau_start = t_fine[np.argmax(phase1 >= sat_threshold)]
        plateau = max(lam2 - t_plateau_start, 0)

        # Predictions
        y_pred = two_phase_modified(time_points, *popt)

        # Evaluation metrics
        r2 = r2_score(y, y_pred)
        rmse = np.sqrt(mean_squared_error(y, y_pred))
        mae = mean_absolute_error(y, y_pred)
        mape = np.mean(np.abs((y - y_pred) / np.maximum(y, 1e-6))) * 100  # avoid divide-by-zero

        # Store results
        results.append([
            scenario, P1max, P2max, k, Rm, e, lam2, lam1, plateau,
            r2, rmse, mae, mape
        ])

    except Exception as e:
        print(f"❌ Fit failed for {scenario}: {e}")
        results.append([scenario] + [np.nan] * 12)

# Create and show DataFrame
columns = [
    "Scenario", "P1max", "P2max", "k", "Rm", "e", "lam2", "lam1", "Plateau",
    "R-squared", "RMSE", "MAE", "MAPE (%)"
]
results_df = pd.DataFrame(results, columns=columns)
print(results_df.to_string(index=False))

"""# Exporting the output"""

import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Load the dataset
file_path = "/content/2Phase GM-Biogas per VS.xlsx"  # Update path if needed
df = pd.read_excel(file_path, header=None)

# Extract time and data
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase Gompertz model
def two_phase_modified(t, P1max, P2max, k, Rm, e, lam2):
    phase1 = P1max * (1 - np.exp(-k * t))
    phase2 = P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam2 - t) + 1, -500, 500)))
    return phase1 + phase2

# Define parameter bounds
lower_bounds = [10, 10, 0.01, 0.1, 0.1, 0]
upper_bounds = [1000, 1000, 1.5, 50, 20, 50]

# Results list
results = []

# Fit model and calculate metrics
for i, scenario in enumerate(scenarios):
    y = data[i]
    initial_guess = [150, 150, 0.2, 5, np.e, 30]

    try:
        popt, _ = curve_fit(
            two_phase_modified,
            time_points,
            y,
            p0=initial_guess,
            bounds=(lower_bounds, upper_bounds),
            maxfev=10000
        )
        P1max, P2max, k, Rm, e, lam2 = popt

        # Derived parameters
        lam1 = max(np.log(2) / k, 0)
        t_fine = np.linspace(min(time_points), max(time_points), 500)
        phase1 = P1max * (1 - np.exp(-k * t_fine))
        sat_threshold = 0.99 * P1max
        t_plateau_start = t_fine[np.argmax(phase1 >= sat_threshold)]
        plateau = max(lam2 - t_plateau_start, 0)

        # Model evaluation
        y_pred = two_phase_modified(time_points, *popt)
        r2 = r2_score(y, y_pred)
        rmse = np.sqrt(mean_squared_error(y, y_pred))
        mae = mean_absolute_error(y, y_pred)
        mape = np.mean(np.abs((y - y_pred) / np.maximum(y, 1e-6))) * 100

        results.append([
            scenario, P1max, P2max, k, Rm, e, lam2, lam1, plateau,
            r2, rmse, mae, mape
        ])

    except Exception as e:
        print(f"❌ Fit failed for {scenario}: {e}")
        results.append([scenario] + [np.nan] * 12)

# Create DataFrame
columns = [
    "Scenario", "P1max", "P2max", "k", "Rm", "e", "lam2", "lam1", "Plateau",
    "R-squared", "RMSE", "MAE", "MAPE (%)"
]
results_df = pd.DataFrame(results, columns=columns)

# Export to Excel
output_path = "/content/TwoPhaseGompertz_FitResults.xlsx"
results_df.to_excel(output_path, index=False)

print(f"\n✅ Results saved to: {output_path}")

"""# 2Phase GM with redefined plateau as you wanted. the result has been saved as "plateau_redefined_by_user_logic.xlsx".

the beginning point of plateau is the replacing λ1 with 𝑡=0
and still connecting to the inflection point. but, as the first phase is not a Gompertz function it does not have any inflation point and it is redefined with the point that figure becomes close to its maximum as previous code Abji jan. It should also be mentioned azizam that there is an Issue: The line from (0,0) to the inflection point is not **biologically** meaningful

write here.....
"""

import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# Load the dataset
file_path = "/content/2Phase GM-Biogas per VS.xlsx"
df = pd.read_excel(file_path, header=None)

# Extract time and data
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# Define the Two-Phase model: first-order + Gompertz
def two_phase_model(t, P1max, P2max, k, Rm, e, lam2):
    phase1 = P1max * (1 - np.exp(-k * t))
    phase2 = P2max * np.exp(-np.exp(np.clip((Rm * e / P2max) * (lam2 - t) + 1, -500, 500)))
    return phase1 + phase2

# Set bounds
lower_bounds = [10, 10, 0.01, 0.1, 0.1, 0]
upper_bounds = [1000, 1000, 1.5, 50, 20, 50]
results_custom_fixed = []

# Process each scenario
for i, scenario in enumerate(scenarios):
    y = data[i]
    initial_guess = [150, 150, 0.2, 5, np.e, 30]

    try:
        popt, _ = curve_fit(
            two_phase_model,
            time_points,
            y,
            p0=initial_guess,
            bounds=(lower_bounds, upper_bounds),
            maxfev=10000
        )

        P1max, P2max, k, Rm, e, lam2 = popt

        # Redefine lam1 = 0 (first-order kinetics has no lag)
        lam1 = 0

        # Inflection point for first-order: t = ln(2)/k
        t_inflect = np.log(2) / k
        y_inflect = P1max * (1 - np.exp(-k * t_inflect))

        # Line from (0,0) to (t_inflect, y_inflect)
        slope = y_inflect / t_inflect
        LamP = P1max / slope  # Intersection with y = P1max

        # Plateau = lam2 - LamP
        plateau_duration = max(lam2 - LamP, 0)

        # Model predictions
        y_pred = two_phase_model(time_points, *popt)

        # Evaluation metrics
        r2 = r2_score(y, y_pred)
        rmse = np.sqrt(mean_squared_error(y, y_pred))
        mae = mean_absolute_error(y, y_pred)
        mape = np.mean(np.abs((y - y_pred) / np.maximum(y, 1e-6))) * 100

        # Store results
        results_custom_fixed.append([
            scenario, P1max, P2max, k, Rm, e, lam2, lam1, LamP, plateau_duration,
            r2, rmse, mae, mape
        ])

    except Exception as ex:
        results_custom_fixed.append([scenario] + [np.nan] * 13)

# Save to DataFrame and Excel
columns_fixed = [
    "Scenario", "P1max", "P2max", "k", "Rm", "e", "lam2", "lam1", "LamP",
    "Plateau Duration", "R-squared", "RMSE", "MAE", "MAPE (%)"
]
df_results_custom_fixed = pd.DataFrame(results_custom_fixed, columns=columns_fixed)
output_path = "plateau_redefined_by_user_logic.xlsx"
df_results_custom_fixed.to_excel(output_path, index=False)

output_path

"""# One-Stage Gompertz Model for all L scenarios

All scenarios with labels like L1, L2, L3, 5L1, 5L2, ..., 15L3 likely belong to the same group (let’s call it “Low loading” (Ls)), and they seem to follow a single-phase Gompertz model rather than a two-phase model.

Low loading → no accumulation of intermediates
In low loading rate systems, the substrate is digested smoothly without bottlenecks.

There’s often no need for a “second phase” because:

Hydrolysis, acidogenesis, acetogenesis, and methanogenesis all proceed continuously and synchronously.

VFAs do not accumulate → no delayed methanogenesis.

So the biogas production curve is just a clean Gompertz:
➡️ slow start (lag) → fast increase (log) → saturation (plateau)

2. Two-phase behavior only emerges at higher loading
At medium or high organic loading (e.g., 20L, 25L...), you start to see:

Lag between acidogenic and methanogenic stages

Accumulation of VFAs

Extended methane production phase

That’s where two-phase modeling becomes both necessary and meaningful.

In this analysis, we identified that the "L scenarios" (e.g., L1–L3, 5L1–5L3, 10L1–10L3, 15L1–15L3) represent conditions with relatively low organic loading rates, where biogas production tends to follow a smooth and continuous trend without distinct multi-phase behavior. Recognizing this, we intentionally avoided applying a two-phase model, which could unnecessarily complicate the interpretation and introduce overfitting. Instead, we adopted a biologically and mathematically appropriate approach by fitting a single-phase Gompertz model to each scenario. The Gompertz function is well-suited to describe the sigmoidal shape of cumulative biogas production curves, effectively capturing the lag phase, the exponential growth region, and the saturation phase in a single compact expression. By doing so, we not only simplified the model structure but also improved the reliability and interpretability of the fitted parameters.

This logic is grounded in the understanding that, under low-load conditions, the biochemical processes within anaerobic digestion systems—such as hydrolysis, acidogenesis, and methanogenesis—occur in a more synchronized and non-limiting manner. There is minimal accumulation of volatile fatty acids (VFAs) or inhibition, leading to a single dominant growth phase instead of two distinct ones. Therefore, forcing a two-phase model on such datasets would lead to misleading conclusions, as evidenced by the previously observed artifacts like `P1max > P2max` and near-zero plateau durations. By tailoring the model choice to the nature of the data, we ensured more accurate parameter estimation, cleaner residuals, and a better overall understanding of system dynamics in these low-loading scenarios.
"""

import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# 📌 Step 1: Upload your Excel file (you'll be prompted to upload)
from google.colab import files
uploaded = files.upload()

# Replace this with the exact name of your uploaded file
file_name = list(uploaded.keys())[0]

# 📌 Step 2: Load the dataset
df = pd.read_excel(file_name, header=None)

# Extract time points and dataset values
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# 📌 Step 3: Define the Gompertz model
def gompertz_model(t, Pmax, Rm, e, lam):
    return Pmax * np.exp(-np.exp(np.clip((Rm * e / Pmax) * (lam - t) + 1, -500, 500)))

# Bounds for parameter fitting
lower_bounds = [10, 0.1, 0.1, 0]
upper_bounds = [1000, 50, 20, 50]

# 📌 Step 4: Fit the model and collect results
results = []
for i, scenario in enumerate(scenarios):
    y = data[i]
    initial_guess = [300, 5, np.e, 5]

    try:
        popt, _ = curve_fit(
            gompertz_model,
            time_points,
            y,
            p0=initial_guess,
            bounds=(lower_bounds, upper_bounds),
            maxfev=10000
        )
        Pmax, Rm, e, lam = popt
        y_pred = gompertz_model(time_points, *popt)

        r2 = r2_score(y, y_pred)
        rmse = np.sqrt(mean_squared_error(y, y_pred))
        mae = mean_absolute_error(y, y_pred)
        mape = np.mean(np.abs((y - y_pred) / np.maximum(y, 1e-6))) * 100

        results.append([
            scenario, Pmax, Rm, e, lam, r2, rmse, mae, mape
        ])

    except Exception as ex:
        results.append([scenario] + [np.nan] * 8)

# 📌 Step 5: Save results to Excel
df_results = pd.DataFrame(results, columns=[
    "Scenario", "Pmax", "Rm", "e", "lambda", "R-squared", "RMSE", "MAE", "MAPE (%)"
])

output_file = "gompertz_fit_L_scenarios.xlsx"
df_results.to_excel(output_file, index=False)

# 📌 Step 6: Download the output
files.download(output_file)

"""# PLotted Version of the above"""

# 📌 STEP 1: Install and import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
from google.colab import files
import io
import os

# 📌 STEP 2: Upload the Excel dataset
uploaded = files.upload()
file_name = list(uploaded.keys())[0]
df = pd.read_excel(io.BytesIO(uploaded[file_name]), header=None)

# 📌 STEP 3: Extract data
time_points = df.iloc[0, 1:].values.astype(float)
data = df.iloc[1:, 1:].astype(float).values
scenarios = df.iloc[1:, 0].values

# 📌 STEP 4: Gompertz model definition
def gompertz_model(t, Pmax, Rm, e, lam):
    return Pmax * np.exp(-np.exp(np.clip((Rm * e / Pmax) * (lam - t) + 1, -500, 500)))

# 📌 STEP 5: Bounds and container
lower_bounds = [10, 0.1, 0.1, 0]
upper_bounds = [1000, 50, 20, 50]
results = []

# Create a directory to store plots
os.makedirs("plots", exist_ok=True)

# 📌 STEP 6: Fit and plot for each scenario
for i, scenario in enumerate(scenarios):
    y = data[i]
    initial_guess = [300, 5, np.e, 5]

    try:
        popt, _ = curve_fit(
            gompertz_model,
            time_points,
            y,
            p0=initial_guess,
            bounds=(lower_bounds, upper_bounds),
            maxfev=10000
        )

        Pmax, Rm, e, lam = popt
        y_pred = gompertz_model(time_points, *popt)

        # Metrics
        r2 = r2_score(y, y_pred)
        rmse = np.sqrt(mean_squared_error(y, y_pred))
        mae = mean_absolute_error(y, y_pred)
        mape = np.mean(np.abs((y - y_pred) / np.maximum(y, 1e-6))) * 100

        results.append([
            scenario, Pmax, Rm, e, lam, r2, rmse, mae, mape
        ])

        # Plotting
        t_fine = np.linspace(min(time_points), max(time_points), 300)
        y_fit = gompertz_model(t_fine, *popt)

        plt.figure(figsize=(6, 4))
        plt.plot(time_points, y, 'o', label='Data')
        plt.plot(t_fine, y_fit, '-', label='Gompertz Fit')
        plt.title(f"Scenario: {scenario}")
        plt.xlabel("Time")
        plt.ylabel("Biogas Yield")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(f"plots/{scenario}_fit.png")
        plt.close()

    except Exception as ex:
        results.append([scenario] + [np.nan] * 8)

# 📌 STEP 7: Save results to Excel
df_results = pd.DataFrame(results, columns=[
    "Scenario", "Pmax", "Rm", "e", "lambda", "R-squared", "RMSE", "MAE", "MAPE (%)"
])
df_results.to_excel("gompertz_fit_L_scenarios.xlsx", index=False)
files.download("gompertz_fit_L_scenarios.xlsx")

# 📌 STEP 8: Zip all plots for download
import shutil
shutil.make_archive("gompertz_fit_plots", 'zip', "plots")
files.download("gompertz_fit_plots.zip")

# Plot all scenarios in one figure
plt.figure(figsize=(12, 8))

for i, scenario in enumerate(scenarios):
    try:
        y = data[i]
        popt = results[i][1:5]  # [Pmax, Rm, e, lambda]
        y_pred = gompertz_model(time_points, *popt)

        # Plot measured data as dots
        plt.plot(time_points, y, 'o', markersize=4, alpha=0.4)

        # Plot Gompertz fit as line
        t_fine = np.linspace(min(time_points), max(time_points), 300)
        y_fit = gompertz_model(t_fine, *popt)
        plt.plot(t_fine, y_fit, '-', label=f"{scenario}")

    except:
        continue  # skip failed fits

plt.xlabel("Time")
plt.ylabel("Biogas Yield")
plt.title("Gompertz Fits Across All L Scenarios")
plt.grid(True)
plt.legend(fontsize=8, loc='center left', bbox_to_anchor=(1, 0.5))
plt.tight_layout()
plt.show()

"""# Residuals = Errors"""

# Plot residuals for all scenarios
plt.figure(figsize=(12, 8))

for i, scenario in enumerate(scenarios):
    try:
        y = data[i]
        popt = results[i][1:5]  # [Pmax, Rm, e, lambda]
        y_pred = gompertz_model(time_points, *popt)

        residuals = y - y_pred
        plt.plot(time_points, residuals, marker='o', linestyle='-', label=f"{scenario}")

    except:
        continue  # skip scenarios that failed

plt.axhline(0, color='black', linestyle='--', linewidth=1)
plt.xlabel("Time")
plt.ylabel("Residuals (Observed - Predicted)")
plt.title("Residuals of Gompertz Fits Across L Scenarios")
plt.grid(True)
plt.legend(fontsize=8, loc='center left', bbox_to_anchor=(1, 0.5))
plt.tight_layout()
plt.show()