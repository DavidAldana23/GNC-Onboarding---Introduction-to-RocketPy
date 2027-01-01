import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from rocketpy.stochastic import (
    StochasticEnvironment,
    StochasticSolidMotor,
    StochasticRocket,
    StochasticFlight,
)

from Onboarding_Task_1.simParamData import env, Pro75M1670, calisto, test_flight

stochastic_env = StochasticEnvironment(
    environment=env,
    # TODO: Add realistic uncertainties (e.g., ensemble_member list if using ensemble weather,
    # or wind/pressure/temperature distributions supported by your RocketPy version).
)

stochastic_motor = StochasticSolidMotor(
    solid_motor=Pro75M1670,
    # TODO: Add uncertainties for total impulse / burn time / dry mass / grain dimensions.
)

stochastic_rocket = StochasticRocket(
    rocket=calisto,
    # TODO: Add uncertainties for mass, inertias, drag scaling, CG offset, parachute cd_s, etc.
)

stochastic_flight = StochasticFlight(
    flight=test_flight,
    inclination=(85.0, 1.0, "normal"),  # TODO: verify/adjust mean, std, and heading uncertainty
    heading=(0.0, 2.0, "normal"),
)

stochastic_rocket.visualize_attributes()