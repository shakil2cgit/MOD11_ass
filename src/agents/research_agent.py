class ResearchAgent:
    def __init__(self, topic):
        self.topic = topic
        self.key_points = []
        self.relevant_data = []

    def gather_information(self):
        # Simulate gathering information about the topic
        self.key_points = self.collect_key_points()
        self.relevant_data = self.collect_relevant_data()

    def collect_key_points(self):
        # Placeholder for logic to collect key points
        return [
            f"Key point 1 about {self.topic}",
            f"Key point 2 about {self.topic}",
            f"Key point 3 about {self.topic}",
        ]

    def collect_relevant_data(self):
        # Placeholder for logic to collect relevant data
        return [
            f"Relevant data 1 for {self.topic}",
            f"Relevant data 2 for {self.topic}",
        ]

    def get_summary(self):
        return {
            "key_points": self.key_points,
            "relevant_data": self.relevant_data,
        }