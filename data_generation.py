import pandas as pd
import numpy as np

np.random.seed(42)

n_samples = 500

distance_km = np.random.uniform(1, 30, n_samples)
traffic_level = np.random.choice([0, 1, 2], n_samples)
weather = np.random.choice([0, 1, 2], n_samples)
load_kg = np.random.uniform(5, 100, n_samples)
hour_of_day = np.random.randint(8, 20, n_samples)
vehicle_speed_factor = np.random.uniform(0.8, 1.2, n_samples)

base_speed = 40

traffic_multiplier = np.where(traffic_level == 0, 1.0,
                     np.where(traffic_level == 1, 1.3, 1.6))

weather_multiplier = np.where(weather == 0, 1.0,
                     np.where(weather == 1, 1.2, 1.4))

handling_time = load_kg * 0.2

travel_time = (distance_km / (base_speed / vehicle_speed_factor)) * 60

delivery_time_minutes = travel_time * traffic_multiplier * weather_multiplier + handling_time

data = pd.DataFrame({
    "distance_km": distance_km,
    "traffic_level": traffic_level,
    "weather": weather,
    "load_kg": load_kg,
    "hour_of_day": hour_of_day,
    "vehicle_speed_factor": vehicle_speed_factor,
    "delivery_time_minutes": delivery_time_minutes
})

data.to_csv("ups_delivery_data.csv", index=False)

print("Dataset created:", data.shape)
print(data.head())
