import numpy as np

class NumericGenerator:
    def generate(self, field_config):
        mean = field_config.get('mean', 0)
        std = field_config.get('std', 1)
        return round(np.random.normal(mean, std), 2)
