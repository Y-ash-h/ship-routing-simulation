import numpy as np


class WeatherData:
   def __init__(self, grid_size):
       self.grid_size = grid_size
       self.wind_data = self._generate_random_weather()
       self.wave_data = self._generate_random_weather()
       self.current_data = self._generate_random_weather()


   def _generate_random_weather(self):
       return np.random.rand(*self.grid_size)


   def get_conditions(self, x, y, time):
       return {
           'wind': self.wind_data[x, y],
           'wave': self.wave_data[x, y],
           'current': self.current_data[x, y]
       }


   def plot_on_grid(self, plt):
       plt.imshow(self.wind_data, cmap='YlOrRd', alpha=0.5)


   def update(self, time):
       self.wind_data += np.random.normal(0, 0.1, self.grid_size)
       self.wave_data += np.random.normal(0, 0.1, self.grid_size)
       self.current_data += np.random.normal(0, 0.1, self.grid_size)
