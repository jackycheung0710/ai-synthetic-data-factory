import yaml

class DataGenerationEngine:
    """AI 合成数据工厂的核心调度引擎。"""
    def __init__(self, config_path="config.yaml"):
        self.config = self._load_config(config_path)
        self.generators = {}

    def _load_config(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def load_generators(self):
        """动态加载 generators 目录下的所有生成器"""
        print("[*] 正在初始化数据生成器模块...")
        from generators.text_gen import TextGenerator
        from generators.numeric_gen import NumericGenerator
        from generators.prompt_gen import PromptGenerator
        
        self.generators = {
            'text': TextGenerator(),
            'number': NumericGenerator(),
            'prompt': PromptGenerator()
        }
        print("[+] 生成器模块加载完毕。")

    def run(self):
        """执行数据生成流水线"""
        self.load_generators()
        count = self.config.get('count', 100)
        print(f"[*] 准备生成 {count} 条合成数据...")
        
        synthetic_data = []
        for i in range(count):
            row = {}
            for field in self.config['fields']:
                gen_type = field['type']
                generator = self.generators.get(gen_type)
                if generator:
                    row[field['name']] = generator.generate(field)
            synthetic_data.append(row)
        return synthetic_data
