import pandas as pd

class CSVExporter:
    def export(self, data, filename="synthetic_data.csv"):
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)
        print(f"[+] 数据已成功导出至 {filename}")
