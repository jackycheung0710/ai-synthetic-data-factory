import json

class JSONExporter:
    def export(self, data, filename="synthetic_data.json"):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"[+] 数据已成功导出至 {filename}")
