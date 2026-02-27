import numpy as np


class PortSchedule:
   def __init__(self, base_interval=24):
       self.base_interval = base_interval
       self.schedule = self._generate_schedule()


   def _generate_schedule(self):
       schedule = {}
       for day in range(30):
           for hour in range(0, 24, self.base_interval):
               time = day * 24 + hour
               schedule[time] = np.random.choice([True, False], p=[0.8, 0.2])
       return schedule


   def is_available(self, time):
       return self.schedule.get(time, False)


   def next_available_time(self, current_time):
       for time in sorted(self.schedule.keys()):
           if time > current_time and self.schedule[time]:
               return time
       return None


print("PortSchedule class defined")