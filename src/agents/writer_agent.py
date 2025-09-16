class WriterAgent:
    def __init__(self):
        self.role = "Content Writer"
        self.goal = "Write compelling Instagram captions, including short-form and long-form versions."
    
    def generate_short_caption(self, topic):
        # Logic to generate a short caption based on the topic
        short_caption = f"Discover the latest insights on {topic}! #InstaCaption"
        return short_caption

    def generate_long_caption(self, topic):
        # Logic to generate a long caption based on the topic
        long_caption = (f"Have you ever wondered about {topic}? In today's post, we delve into the intricacies "
                        f"and explore the key aspects that make it fascinating. Join us on this journey! "
                        f"#InstaCaption #Explore")
        return long_caption

    def generate_hashtags(self, topic):
        # Logic to generate relevant hashtags based on the topic
        hashtags = [f"#{topic.replace(' ', '')}", "#InstaGood", "#ContentCreation"]
        return hashtags

    def generate_call_to_action(self):
        # Logic to generate a call to action
        return "👉 Follow us for more insights!"

    def create_instagram_post(self, topic):
        short_caption = self.generate_short_caption(topic)
        long_caption = self.generate_long_caption(topic)
        hashtags = self.generate_hashtags(topic)
        call_to_action = self.generate_call_to_action()

        return {
            "short_caption": short_caption,
            "long_caption": long_caption,
            "hashtags": hashtags,
            "call_to_action": call_to_action
        }