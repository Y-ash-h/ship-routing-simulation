# Ship Routing Simulation

A Python-based simulation tool that calculates optimal ship routes using the A* pathfinding algorithm while considering real-time weather constraints and ship-specific dynamics.

## Features
- **A* Pathfinding**: Optimized route calculation between ports.
- **Weather Integration**: Dynamic adjustment of routes based on weather data to ensure safety and efficiency.
- **Ship Dynamics**: Considers ship-specific parameters for realistic simulation.
- **Port Scheduling**: Integrated port management and scheduling.

## Project Structure
- `main.py`: Entry point for the simulation.
- `ship.py`: Ship class and dynamics logic.
- `weather.py`: Weather data handling and safety checks.
- `port.py`: Port management and scheduling.
- `run_simulation.py`: Script to execute simulation runs.

## Setup
1. Clone the repository.
2. Ensure `numpy`, `scipy`, and `matplotlib` are installed:
   ```bash
   pip install numpy scipy matplotlib
   ```
3. Run the simulation:
   ```bash
   python main.py
   ```
