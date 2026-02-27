# ship.py
import numpy as np


class Ship:
   def __init__(self, fuel_capacity=1000, speed=10, safety_threshold=0.8):
       self.fuel_capacity = fuel_capacity

       self.speed = speed
       self.safety_threshold = safety_threshold


   def calculate_fuel_consumption(self, weather_conditions, distance):
       base_consumption = distance * 0.1
       weather_factor = 1 + (weather_conditions['wind'] + weather_conditions['wave'] + weather_conditions['current']) / 3
       return base_consumption * weather_factor


   def calculate_time(self, weather_conditions, distance):
       weather_factor = 1 - (weather_conditions['wind'] + weather_conditions['wave'] + weather_conditions['current']) / 6
       effective_speed = self.speed * max(weather_factor, 0.5)
       return distance / effective_speed


   def is_unsafe(self, weather_conditions):
       weather_severity = (weather_conditions['wind'] + weather_conditions['wave'] + weather_conditions['current']) / 3
       return weather_severity > self.safety_threshold


print("Ship class defined")