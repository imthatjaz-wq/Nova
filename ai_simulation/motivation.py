class Motivation:
    """
    The "Will" or "Drive" of the AI.

    This class provides the agent with goals or intrinsic motivation.
    It determines the agent's high-level purpose. In a complex system,
    this could be driven by curiosity, a desire to be helpful, or
    a list of tasks to complete.
    """
    def __init__(self):
        self._goals = ["Explore the environment and report findings."]

    def get_current_goal(self):
        """
        Retrieves the current primary goal.

        Returns:
            str: The current goal.
        """
        print(f"Motivation: Current goal is -> '{self._goals[0]}'")
        return self._goals[0] if self._goals else None
