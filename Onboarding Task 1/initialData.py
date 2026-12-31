import datetime
from pathlib import Path
from urllib.request import urlopen

from rocketpy import Environment, Flight, Rocket, SolidMotor

DATA_DIRECTORY = Path(__file__).resolve().parent
DATA_URLS = {
    "NACA0012-radians.txt": "https://raw.githubusercontent.com/RocketPy-Team/RocketPy/master/data/airfoils/NACA0012-radians.txt",
    "Cesaroni_M1670.eng": "https://raw.githubusercontent.com/RocketPy-Team/RocketPy/master/data/motors/cesaroni/Cesaroni_M1670.eng",
    "powerOffDragCurve.csv": "https://raw.githubusercontent.com/RocketPy-Team/RocketPy/master/data/rockets/calisto/powerOffDragCurve.csv",
    "powerOnDragCurve.csv": "https://raw.githubusercontent.com/RocketPy-Team/RocketPy/master/data/rockets/calisto/powerOnDragCurve.csv",
}

for filename, url in DATA_URLS.items():
    data_file = DATA_DIRECTORY / filename
    if not data_file.exists():
        with urlopen(url) as response:
            data_file.write_bytes(response.read())

# 1. Environment
env = Environment(
    latitude=35.3472,
    longitude=-117.8101,
    elevation=2067,
)
tomorrow = datetime.date.today() + datetime.timedelta(days=1)
env.set_date((tomorrow.year, tomorrow.month, tomorrow.day, 12))  # UTC
env.set_atmospheric_model(type="Forecast", file="GFS")

# 2. SolidMotor
Pro75M1670 = SolidMotor(
    thrust_source=str(DATA_DIRECTORY / "Cesaroni_M1670.eng"),
    dry_mass=1.815,
    dry_inertia=(0.125, 0.125, 0.002),
    nozzle_radius=33 / 1000,
    grain_number=5,
    grain_density=1815,
    grain_outer_radius=33 / 1000,
    grain_initial_inner_radius=15 / 1000,
    grain_initial_height=120 / 1000,
    grain_separation=5 / 1000,
    grains_center_of_mass_position=0.397,
    center_of_dry_mass_position=0.317,
    nozzle_position=0,
    burn_time=3.9,
    throat_radius=11 / 1000,
    coordinate_system_orientation="nozzle_to_combustion_chamber",
)

# 3. Rocket
# 3.a Main Rocket Geometry
calisto = Rocket(
    radius=127 / 2000,
    mass=14.426,
    inertia=(6.321, 6.321, 0.034),
    power_off_drag=str(DATA_DIRECTORY / "powerOffDragCurve.csv"),
    power_on_drag=str(DATA_DIRECTORY / "powerOnDragCurve.csv"),
    center_of_mass_without_motor=0,
    coordinate_system_orientation="tail_to_nose",
)

rail_buttons = calisto.set_rail_buttons(
    upper_button_position=0.0818,
    lower_button_position=-0.618,
    angular_position=45,
)

# 3.b Adding the Motor
calisto.add_motor(Pro75M1670, position=-1.255)

# 3.c Nose Cone
nose_cone = calisto.add_nose(length=0.55829, kind="vonKarman", position=1.278)

# 3.d Fins
fin_set = calisto.add_trapezoidal_fins(
    n=4,
    root_chord=0.120,
    tip_chord=0.060,
    span=0.110,
    position=-1.04956,
    cant_angle=0.5,
    airfoil=(str(DATA_DIRECTORY / "NACA0012-radians.txt"), "radians"),
)

# 3.e Tail
tail = calisto.add_tail(
    top_radius=0.0635, bottom_radius=0.0435, length=0.060, position=-1.194656
)

# 3.f Parachutes
Main = calisto.add_parachute(
    "Main",
    cd_s=10.0,
    trigger=800,
    sampling_rate=105,
    lag=1.5,
    noise=(0, 8.3, 0.5),
)

# 4. Flight Setup
test_flight = Flight(
    rocket=calisto,
    environment=env,
    rail_length=5.2,
    inclination=85,
    heading=0,
)