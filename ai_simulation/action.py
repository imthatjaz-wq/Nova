class Action:
    """
    The "Hands" of the AI.

    This class is responsible for executing actions in the environment.
    This could involve writing files, making API calls, or running shell
    commands. For this simulation, it will simply print the action
    it is supposed to be taking.
    """
    def __init__(self):
        pass

    def execute(self, action_plan):
        """
        Executes a given action plan.

        Args:
            action_plan (str): A description of the action to perform.
        """
        print(f"Action: Executing the plan -> '{action_plan}'")
        # In a real scenario, this would perform a tangible action.
        # For example, creating a file and writing the summary.
        print("Action: Plan executed successfully.")
