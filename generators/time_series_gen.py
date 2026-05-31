from faker import Faker

class TimeSeriesGenerator:
    def __init__(self):
        self.fake = Faker()

    def generate(self, field_config):
        return self.fake.date_between(start_date='-2y', end_date='today')
