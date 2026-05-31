# AI Synthetic Data Factory

一个基于 Python 的轻量级、模块化开源工具，旨在为 AI 模型训练、算法测试及系统仿真提供高质量、多样化的合成数据。

## 核心特性

- **模块化生成引擎**：采用插件化架构设计，支持文本、数值、时间序列、AI 提示词（Prompt）及用户行为等多种数据类型的自由组合与扩展。
- **配置驱动**：通过简单的 `config.yaml` 文件即可定义数据字段、分布规律及生成数量，无需修改核心代码。
- **内置数据校验**：集成 `DataValidator` 质量校验器，自动检测数据的缺失率与方差，确保合成数据满足模型训练的基本统计学要求。
- **多格式导出**：原生支持将生成的数据导出为 CSV 或 JSON 格式，无缝对接 Pandas、PyTorch、TensorFlow 等主流数据科学工具。
  
  ## 项目目录结构
  
  ```
  ai-synthetic-data-factory/
  ├── core/ # 核心生成引擎与校验逻辑
  │ ├── engine.py # 动态调度生成器的主引擎
  │ └── validator.py # 数据质量与分布校验器
  ├── generators/ # 各类数据生成器插件
  │ ├── text_gen.py # 文本/姓名/地址生成器
  │ ├── numeric_gen.py # 正态分布等数值生成器
  │ ├── prompt_gen.py # AI 绘画/大模型提示词生成器
  │ ├── instruction_gen.py # 大模型指令微调（SFT）数据模拟
  │ ├── time_series_gen.py # 时间序列数据生成
  │ └── user_behavior_gen.py # 用户点击/浏览等行为模拟
  ├── exporters/ # 数据导出工具
  │ ├── csv_exporter.py # CSV 格式导出
  │ └── json_exporter.py # JSON 格式导出
  ├── utils/ # 通用工具类 (如日志)
  ├── config.yaml # 全局配置文件
  └── main.py # 项目启动入口
  ```

## 快速开始

### 1. 环境准备

确保你的本地环境已安装 Python 3.7+，并安装以下依赖库：

bash

编辑

```
pip install pandas numpy faker pyyaml
```

### 2. 配置生成规则

在项目根目录下的 `config.yaml` 中定义你需要生成的数据类型和数量。例如：

yaml

编辑

```
output:
  format: "csv"
  count: 1000

generators:
  - type: "numeric"
    name: "user_age"
    params:
      mean: 30
      std: 5
  - type: "text"
    name: "user_name"
    params:
      locale: "zh_CN"
```

### 3. 运行项目

直接运行主程序即可开始生成数据：

bash

编辑

```
python main.py
```

生成的文件将默认保存在项目根目录下的 `output` 文件夹中。

文本

编辑

```
以上内容即为修复后的完整文档，可直接用于项目初始化。
```


