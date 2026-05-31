import random

class InstructionGenerator:
    """模拟生成大模型 SFT 阶段的指令数据"""
    def __init__(self):
        self.tasks = ["翻译", "总结", "问答", "分类"]
        
    def generate(self, count=1):
        return [{"instruction": "请总结以下文本", "input": "...", "output": "..."} for _ in range(count)]
