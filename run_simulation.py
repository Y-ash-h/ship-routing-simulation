from main import create_grid, a_star, plot_route
from weather import WeatherData
from ship import Ship
from port import PortSchedule


def run_simulation():
   # Step 1: Set up the environment
   grid_size = (100, 100)
   obstacles = [(10, 10), (11, 10), (12, 10), (13, 10), (14, 10), (15, 10)]
   start = (0, 0)
   goal = (99, 99)


   # Step 2: Create the grid
   grid = create_grid(grid_size, obstacles)


   # Step 3: Initialize weather data
   weather_data = WeatherData(grid_size)


   # Step 4: Create a ship
   ship = Ship(fuel_capacity=1000, speed=10, safety_threshold=0.8)


   # Step 5: Set up port schedule
   port_schedule = PortSchedule()


   # Step 6: Run the A* algorithm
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
   run_simulation()
