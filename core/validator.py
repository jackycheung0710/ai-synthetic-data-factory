import pandas as pd

class DataValidator:
    """对生成的合成数据进行质量把关。"""
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.errors = []

    def check_missing_values(self, threshold=0.05):
        """检查缺失率"""
        for col in self.df.columns:
            missing_pct = self.df[col].isnull().sum() / len(self.df)
            if missing_pct > threshold:
                self.errors.append(f"❌ 字段 '{col}' 缺失率过高: {missing_pct:.2%}")

    def check_variance(self, threshold=0.01):
        """检查数值型字段的方差"""
        for col in self.df.select_dtypes(include=['number']).columns:
            if self.df[col].var() < threshold:
                self.errors.append(f"⚠️ 字段 '{col}' 方差过小，缺乏多样性")

    def validate(self):
        print("[*] 正在执行数据质量校验...")
        self.check_missing_values()
        self.check_variance()
        
        if self.errors:
            print("[-] 数据质量未达标，发现以下问题：")
            for err in self.errors:
                print(err)
            return False
        else:
            print("[+] 数据质量校验通过！合成数据可信。")
            return True
