class ImagePromptAgent:
    def __init__(self):
        self.role = "Image Prompt Generator"
        self.goal = "Create detailed image prompts for the given topic."
    
    def generate_prompts(self, topic):
        prompts = [
            f"Create an artistic representation of {topic} that captures its essence.",
            f"Design a visually appealing image that illustrates the key concepts of {topic}.",
            f"Generate a prompt for a scene depicting the future of {topic} in a vibrant and engaging way."
        ]
        return prompts

    def send_to_api(self, prompts):
        # This method would interact with a text-to-image API to generate images based on the prompts.
        pass