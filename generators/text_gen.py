from faker import Faker

class TextGenerator:
    def __init__(self):
        self.fake = Faker('zh_CN')

    def generate(self, field_config):
        category = field_config.get('category', 'word')
        if category == 'name':
            return self.fake.name()
        elif category == 'address':
            return self.fake.address()
        else:
            return self.fake.word()
