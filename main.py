# main.py

print("Starting main.py")
import numpy as np
print("numpy imported")
from scipy.spatial import distance
print("distance imported from scipy.spatial")
import matplotlib.pyplot as plt
print("matplotlib.pyplot imported")
from queue import PriorityQueue
print("PriorityQueue imported")


print("Attempting to import WeatherData")
from weather import WeatherData
print("WeatherData imported successfully")


print("Attempting to import Ship")
from ship import Ship
print("Ship imported successfully")


print("Attempting to import PortSchedule")
from port import PortSchedule
print("PortSchedule imported successfully")
class Node:
   def __init__(self, position, g=0, h=0):
       self.position = position
       self.g = g
       self.h = h
       self.f = g + h
       self.parent = None


   def __lt__(self, other):
       return self.f < other.f


def heuristic(a, b):
   return distance.euclidean(a, b)


def get_neighbors(node, grid, weather_data, ship, current_time):
   neighbors = []
   for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]:
       x, y = node.position[0] + dx, node.position[1] + dy
       if 0 <= x < grid.shape[0] and 0 <= y < grid.shape[1]:
           if not is_unsafe(x, y, weather_data, ship, current_time):
               neighbors.append(Node((x, y)))
   return neighbors


def is_unsafe(x, y, weather_data, ship, current_time):
   weather_conditions = weather_data.get_conditions(x, y, current_time)
   return ship.is_unsafe(weather_conditions)


def calculate_cost(current, neighbor, weather_data, ship, current_time):
   distance_cost = distance.euclidean(current.position, neighbor.position)
   weather_conditions = weather_data.get_conditions(neighbor.position[0], neighbor.position[1], current_time)
   fuel_cost = ship.calculate_fuel_consumption(weather_conditions, distance_cost)
   time_cost = ship.calculate_time(weather_conditions, distance_cost)
   return fuel_cost + time_cost


def a_star(start, goal, grid, weather_data, ship, port_schedule):
   print(f"Starting A* algorithm from {start} to {goal}")
   start_node = Node(start)
   goal_node = Node(goal)
  
   open_list = PriorityQueue()
   open_list.put((start_node.f, start_node))
   closed_set = set()
   current_time = 0
  
   while not open_list.empty():
       current_node = open_list.get()[1]
       print(f"Exploring node: {current_node.position}")
      
       if current_node.position == goal_node.position:
           if port_schedule.is_available(current_time):
               print("Goal reached!")
               path = []
               while current_node:
                   path.append(current_node.position)
                   current_node = current_node.parent
               return path[::-1], current_time
           else:
               print(f"Goal reached but port not available at time {current_time}")
               current_time = port_schedule.next_available_time(current_time)
               continue
      
       closed_set.add(current_node.position)
      
       neighbors = get_neighbors(current_node, grid, weather_data, ship, current_time)
       print(f"Found {len(neighbors)} neighbors")
       for neighbor in neighbors:
           if neighbor.position in closed_set:
               continue
          
           tentative_g = current_node.g + calculate_cost(current_node, neighbor, weather_data, ship, current_time)
          
           if tentative_g < neighbor.g or neighbor.position not in [n[1].position for n in open_list.queue]:
               neighbor.parent = current_node
               neighbor.g = tentative_g
               neighbor.h = heuristic(neighbor.position, goal_node.position)
               neighbor.f = neighbor.g + neighbor.h
              
               if neighbor.position not in [n[1].position for n in open_list.queue]:
                   open_list.put((neighbor.f, neighbor))
                   print(f"Added neighbor {neighbor.position} to open list")
      
       current_time += 1
       if current_time % 100 == 0:
        print(f"Current time: {current_time}")
  
   print("No path found")
   return None, None


def create_grid(size, obstacles):
   grid = np.zeros(size)
   for obstacle in obstacles:
       grid[obstacle] = 1
   return grid


def plot_route(grid, path, weather_data):
   plt.figure(figsize=(12, 8))
   plt.imshow(grid, cmap='binary')
  
   # Plot weather data
   weather_data.plot_on_grid(plt)
  
   # Plot path
   if path:
       path = np.array(path)
       plt.plot(path[:, 1], path[:, 0], color='red', linewidth=2, marker='o')
  
   plt.title("Optimal Ship Route")
   plt.colorbar(label="Weather Intensity")
   plt.show()


def run_simulation():
   print("Setting up simulation environment")
  
   # Step 1: Set up the environment
   grid_size = (100, 100)
   obstacles = [(10, 10), (11, 10), (12, 10), (13, 10), (14, 10), (15, 10)]
   start = (0, 0)
   goal = (99, 99)
   print(f"Grid size: {grid_size}")
   print(f"Obstacles: {obstacles}")
   print(f"Start: {start}")
   print(f"Goal: {goal}")


   # Step 2: Create the grid
   grid = create_grid(grid_size, obstacles)
   print("Grid created")


   # Step 3: Initialize weather data
   weather_data = WeatherData(grid_size)
   print("Weather data initialized")


   # Step 4: Create a ship
   ship = Ship(fuel_capacity=1000, speed=10, safety_threshold=0.8)
   print(f"Ship created with fuel capacity: {ship.fuel_capacity}, speed: {ship.speed}, safety threshold: {ship.safety_threshold}")


   # Step 5: Set up port schedule
   port_schedule = PortSchedule()
   print("Port schedule initialized")


   # Step 6: Run the A* algorithm
   print("Starting A* algorithm")
   path, arrival_time = a_star(start, goal, grid, weather_data, ship, port_schedule)


   # Step 7: Display results
   if path:
       print("Optimal path found!")
       print(f"Path length: {len(path)}")
       print(f"Estimated arrival time: {arrival_time}")
       plot_route(grid, path, weather_data)
   else:
       print("No path found. Try adjusting parameters or reducing obstacles.")


if __name__ == "__main__":
   print("Starting simulation")
   run_simulation()
   print("Simulation complete")