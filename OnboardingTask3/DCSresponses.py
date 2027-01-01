import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from OnboardingTask2.SJSPcresponses import stochastic_env, stochastic_rocket, stochastic_flight

from rocketpy import MonteCarlo

import os
os.makedirs("onboarding_part3_outputs", exist_ok=True)

sim_count = 100
trajectory_samples = [] # Hint: append sampled (x, y, z)


def get_max_dynamic_pressure(flight):
    # TODO: Compute max 0.5 * rho * v^2
    return float("nan")

def get_rail_exit_stability(flight):
    # TODO: Return static margin at rail departure time
    return float("nan")

def get_post_apogee_drift_m(flight):
    # TODO: Return horizontal distance (m) between apogee (x, y) and impact (x, y)
    return float("nan")

data_collector = {
    "max_q_pa": get_max_dynamic_pressure,
    "rail_exit_stability_cal": get_rail_exit_stability,
    "drift_m": get_post_apogee_drift_m,
}

dispersion = MonteCarlo(
    filename="onboarding_part3_outputs/part3_results",
    environment=stochastic_env,
    rocket=stochastic_rocket,
    flight=stochastic_flight,
    data_collector=data_collector,
)

dispersion.simulate(number_of_simulations=100, append=False)

# TODO: Load exported outputs into a pandas DataFrame, plot apogee/velocity distributions,
# and plot a seaborn heatmap of correlations with apogee.