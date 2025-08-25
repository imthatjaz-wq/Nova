# AI Simulation Project

This project is a Python-based simulation of a conceptual AI architecture. It is designed to model the core components of an autonomous agent, including perception, cognition, and action. This serves as a foundational framework that can be extended and scaled to explore more complex AI behaviors.

## Project Structure

The project is organized into several modules, each representing a key component of the AI:

-   `ai_simulation/`: The main Python package containing the AI's source code.
    -   `__init__.py`: Makes the directory a Python package.
    -   `motivation.py`: Contains the `Motivation` class, which defines the AI's goals and driving purpose.
    -   `perception.py`: Contains the `Perception` class, responsible for gathering information from the environment.
    -   `brain.py`: Contains the `Brain` class, which processes information and makes decisions.
    -   `action.py`: Contains the `Action` class, which executes the AI's decisions.
    -   `main.py`: The main entry point of the simulation, which orchestrates the interaction between all the components in the core `perceive -> think -> act` loop.

## How to Run the Simulation

To run the simulation, navigate to the root directory of the project (the directory containing this README) and execute the following command:

```bash
python -m ai_simulation.main
```

This command runs the `main` module as part of the `ai_simulation` package, which ensures that all the necessary imports work correctly. You should see output detailing the AI's initialization and a single cycle of its operation.
