import time

from ai_simulation.brain import Brain
from ai_simulation.perception import Perception
from ai_simulation.action import Action
from ai_simulation.motivation import Motivation

def main():
    """
    The main execution loop for the AI simulation.

    This function initializes all the core components of the AI and runs
    the main loop, demonstrating a single cycle of perception, thought,
    and action.
    """
    print("--- AI Simulation Initializing ---")

    # Initialize components
    motivation = Motivation()
    perception = Perception()
    brain = Brain()
    action = Action()

    print("--- Initialization Complete ---")
    print("\n--- Starting AI Main Loop ---")

    # Get the initial goal from the Motivation component
    current_goal = motivation.get_current_goal()

    if not current_goal:
        print("AI has no goals. Shutting down.")
        return

    # This simulation will run for a single cycle to demonstrate the loop.
    print(f"\n--- Cycle 1: Fulfilling Goal: '{current_goal}' ---")

    # 1. PERCEIVE: The AI gathers information from its environment.
    perceived_data = perception.perceive()

    # 2. THINK: The AI's brain processes the perceived data to form a plan.
    action_plan = brain.think(perceived_data)

    # 3. ACT: The AI executes the plan.
    if action_plan:
        action.execute(action_plan)
    else:
        print("Brain decided on no action.")

    time.sleep(1) # Pause for readability

    print("\n--- AI Main Loop Finished ---")

if __name__ == "__main__":
    main()
