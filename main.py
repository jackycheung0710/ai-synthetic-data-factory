from core.engine import DataGenerationEngine
from core.validator import DataValidator
from exporters.csv_exporter import CSVExporter
import pandas as pd

def main():
    print("🚀 欢迎使用 AI 合成数据工厂 (ai-synthetic-data-factory)")
    
    # 1. 启动生成引擎
    engine = DataGenerationEngine("config.yaml")
    data = engine.run()
    
    # 2. 导出为 CSV
    exporter = CSVExporter()
    exporter.export(data, "output_data.csv")
    
    # 3. 质量校验
    df = pd.read_csv("output_data.csv")
    validator = DataValidator(df)
    validator.validate()

if __name__ == "__main__":
    main()
