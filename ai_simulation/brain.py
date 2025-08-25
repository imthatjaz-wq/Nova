class Brain:
    """
    The Brain of the AI.

    This class is responsible for processing perceived information,
    making decisions, and forming plans. It represents the cognitive
    and reasoning core of the agent. In the future, this could house
    complex algorithms for logic, planning, and learning.
    """
    def __init__(self):
        self.plan = None

    def think(self, perceived_data):
        """
        Processes data and decides on a course of action.

        Args:
            perceived_data (any): Information from the Perception module.

        Returns:
            str: A description of the action to be taken.
        """
        print("Brain: Thinking...")
        # Simple logic: if there's data, decide to act on it.
        if perceived_data:
            self.plan = "Create a summary of the perceived data."
            return self.plan
        else:
            self.plan = "Do nothing, there is no data."
            return self.plan
