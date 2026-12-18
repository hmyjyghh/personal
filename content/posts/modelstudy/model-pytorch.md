PyTorch 的 `torch.utils.data.Dataset` 和 Hugging Face 的 `datasets.Dataset` 虽然名称相同，且都用于数据处理，但它们属于不同库，设计目标和使用场景有显著区别：

> `PyTorch` 和 `Hugging Face` 是现代微调（Fine-tuning）中两个最核心、最流行的框架/生态系统。
> 
- **PyTorch 是深度学习的基础框架**，提供了构建和训练模型所需的底层张量计算和自动求导功能。

- **Hugging Face 是基于 PyTorch (和 TensorFlow) 构建的自然语言处理（NLP）生态系统**，它提供了海量的预训练模型、便捷的API和丰富的工具，极大地简化了微调过程。

### 1. 所属库与设计目标
- **`torch.utils.data.Dataset`**  
  属于 PyTorch 框架的核心数据加载模块，**专为 PyTorch 模型训练设计**，提供最基础的数据封装接口，灵活性高但功能相对基础。

- **`datasets.Dataset`**  
  来自 Hugging Face 的 `datasets` 库，**专为自然语言处理（NLP）和大规模数据集设计**，内置了大量预定义数据集（如 GLUE、SQuAD 等），并提供高级数据处理功能。


### 2. 核心区别对比

| 维度                | `torch.utils.data.Dataset`                | `datasets.Dataset`                          |
|---------------------|-------------------------------------------|---------------------------------------------|
| **数据存储形式**    | 通常需要手动管理数据（如列表、数组）      | 内部基于 Arrow 格式存储，支持高效磁盘映射   |
| **功能丰富度**      | 仅提供基础接口（`__len__`、`__getitem__`） | 内置数据切片、过滤、转换、缓存等高级功能    |
| **与框架集成**      | 与 PyTorch `DataLoader` 无缝配合          | 可直接转换为 PyTorch/TensorFlow 兼容格式    |
| **适用场景**        | 通用数据加载（图像、文本、自定义数据等）  | 大规模数据集、NLP 任务、快速原型开发        |
| **数据集获取**      | 需要手动加载本地/网络数据                 | 支持一行代码加载 Hugging Face  Hub 数据集  |


### 3. 使用示例对比

#### （1）`torch.utils.data.Dataset` 示例

需手动实现数据加载和预处理逻辑：

```python
import torch
from torch.utils.data import Dataset, DataLoader

class MyTorchDataset(Dataset):
  def __init__(self, data_list):
    self.data = data_list  # 手动传入数据列表
  
  def __len__(self):
    return len(self.data)
  
  def __getitem__(self, idx):
    # 手动实现数据读取和预处理
    text = self.data[idx]["text"]
    label = self.data[idx]["label"]
    return {"text": text, "label": torch.tensor(label)}

# 手动准备数据
data = [{"text": "hello", "label": 0}, {"text": "world", "label": 1}]
dataset = MyTorchDataset(data)

# 配合 DataLoader 使用
dataloader = DataLoader(dataset, batch_size=2)
for batch in dataloader:
  print(batch)
```


#### （2）`datasets.Dataset` 示例
内置丰富功能，无需手动实现基础逻辑：

```python
from datasets import Dataset, load_dataset

# 方式1：从字典创建
data = {"text": ["hello", "world"], "label": [0, 1]}
dataset = Dataset.from_dict(data)

# 方式2：直接加载 Hugging Face 公开数据集（如情感分析数据集）
dataset = load_dataset("imdb", split="train[:100]")  # 自动下载并加载

# 内置数据处理方法
dataset = dataset.filter(lambda x: x["label"] == 0)  # 过滤数据
dataset = dataset.map(lambda x: {"text_len": len(x["text"])})  # 新增列

# 转换为 PyTorch 兼容格式（自动转为 tensor）
torch_dataset = dataset.with_format("torch", columns=["label"])
```


### 4. 如何选择？
- 若需**高度定制化数据处理**（如复杂图像预处理），或已在 PyTorch 生态中开发，选 `torch.utils.data.Dataset`。  
- 若处理**NLP 任务**、需要**快速加载公开数据集**，或需**高效处理大规模数据**（GB 级别），选 `datasets.Dataset`。  

实际项目中，两者可结合使用：用 `datasets.Dataset` 加载和预处理数据，再通过 `with_format("torch")` 转换为 PyTorch 兼容格式，供 `DataLoader` 使用。

> 注意：`datasets.Dataset` 支持多种数据格式（如 CSV、JSON、Parquet 等），并提供了丰富的转换方法，可轻松处理不同数据源。

> 重要

`torch.utils.data.Dataset` 继承自这个类的自定义类，处理过的数据， 和 `DataLoader` 配合使用。


> 重要2： `from datasets`

datasets 库中，有哪些常用方法，比如：
1. from datasets import load_dataset

```py
# 方式2：直接加载 Hugging Face 公开数据集（如情感分析数据集）
dataset = load_dataset("imdb", split="train[:100]")  # 自动下载并加载
```
2. from datasets import Dataset

```py
ds = Dataset.load_from_disk('./nlpcc_2017')
```

  - 2.1 Dataset.from_list(data)
    - 2.1.1 ds.save_to_disk('./nlpcc_2017')
  - 2.2 Dataset.from_dict(data)
  - 2.3 Dataset.from_pandas(df)


## 5. 重要，`datasets.Dataset` 常用方法

`Dataset.load_from_disk()` 是 Hugging Face Datasets 库的方法.

`Dataset.load_from_disk()` 是 Hugging Face Datasets 库的方法，`nlpcc_2017` 目录需要满足特定的格式要求。主要有以下几种格式：

## 必需的目录结构

### 1. Arrow 格式（推荐）
```
nlpcc_2017/
├── dataset_info.json
├── state.json
└── *.arrow  (一个或多个arrow文件)
```

### 2. CSV 格式
```
nlpcc_2017/
├── dataset_info.json
├── state.json
└── *.csv  (CSV文件)
```

### 3. JSON 格式
```
nlpcc_2017/
├── dataset_info.json
├── state.json
└── *.json  (JSON文件)
```

### 4. 文本格式
```
nlpcc_2017/
├── dataset_info.json
├── state.json
└── *.txt   (文本文件)
```

## 核心文件说明

### dataset_info.json
包含数据集的元信息：
```json
{
  "description": "",
  "citation": "",
  "homepage": "",
  "license": "",
  "features": {
    "text": {"dtype": "string", "_type": "Value"},
    "label": {"dtype": "int64", "_type": "Value"}
  },
  "builder_name": "custom",
  "config_name": "default",
  "version": {"version_str": "0.0.0", "major": 0, "minor": 0, "patch": 0}
}
```

### state.json
包含数据集的状态信息：
```json
{
  "_data_files": [{"filename": "data.arrow"}],
  "_fingerprint": "xxxxxxxx",
  "_format_columns": null
}
```

## 创建兼容的数据集

你可以这样创建兼容格式的数据集：

```python
from datasets import Dataset, DatasetDict
import pandas as pd

# 从列表创建
data = [
  {"text": "文本1", "label": 0},
  {"text": "文本2", "label": 1}
]
dataset = Dataset.from_list(data)

# 从pandas创建
df = pd.DataFrame(data)
dataset = Dataset.from_pandas(df)

# 保存数据集
dataset.save_to_disk('./nlpcc_2017')
```

## 检查目录结构

如果目录不存在或不完整，你可以这样检查：

```python
import os
from pathlib import Path

dataset_path = './nlpcc_2017'
if not os.path.exists(dataset_path):
  print(f"目录 {dataset_path} 不存在")
else:
  print("目录内容:")
  for file in Path(dataset_path).rglob('*'):
    print(f"  {file}")
```

## 重要的完整示例，看这个

```python
from datasets import Dataset

# 创建示例数据
data = [
  {"text": "这是一个正面的评论", "label": 1},
  {"text": "这是一个负面的评论", "label": 0}
]

# 创建并保存数据集
dataset = Dataset.from_list(data)
dataset.save_to_disk('./nlpcc_2017')

# 重新加载
ds = Dataset.load_from_disk('./nlpcc_2017')
print(ds)

Dataset({
  features: ['title', 'content'],
  num_rows: 230
})

# 对数据进行划分, 这时的ds 可以调用train_test_split 方法，创建训练集和测试集
ds = ds.train_test_split(100, seed=42)
ds

DatasetDict({
  train: Dataset({
    features: ['title', 'content'],
    num_rows: 130
  })
  test: Dataset({
    features: ['title', 'content'],
    num_rows: 100
  })
})

# 读取
ds['train'][0]
```

**确保 `nlpcc_2017` 目录是通过 `save_to_disk()` 方法创建的，这样才能保证格式兼容。**

## 很重要，很重要

1. 加载数据集
2. 进行分词
3. 转换为 PyTorch 张量
4. 创建 DataLoader