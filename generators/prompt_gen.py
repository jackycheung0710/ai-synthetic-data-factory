import random

class PromptGenerator:
    def __init__(self):
        self.styles = ["cyberpunk", "oil painting", "anime style", "photorealistic", "watercolor"]
        self.subjects = ["a futuristic city", "a cute cat", "a serene mountain lake", "an astronaut"]
        self.lighting = ["neon lights", "soft sunlight", "cinematic lighting", "dark and moody"]

    def generate(self, field_config):
        prompt = f"{random.choice(self.subjects)}, {random.choice(self.styles)}, {random.choice(self.lighting)}"
        return prompt
