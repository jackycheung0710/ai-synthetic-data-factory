import random

class UserBehaviorGenerator:
    def generate(self, field_config):
        actions = ["click", "view", "purchase", "add_to_cart"]
        return random.choice(actions)
