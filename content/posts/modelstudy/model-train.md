## transformer实战

### 1. 数据集准备
要看数据集是什么格式的，进行格式化处理

看模型分词需要什么格式的

**手撕代码，任务拆解**

```py
# 1. 引入 torch.utils.data.Dataset 类
from torch.utils.data import Dataset

# 2. 自定义数据集类

# 3. 引入的 from datasets import Dataset 类
from datasets import Dataset, load_dataset

Dataset.from_dict()
Dataset.load_from_disk()


确定引入哪个类，来处理数据

1. 自定义数据集类，继承 Dataset 类，实现 __getitem__ 和 __len__ 方法。
2. 引入 from datasets import Dataset 类，使用 from_dict 方法或 load_from_disk 方法加载数据集。




# 4. 数据预处理

接着，我们就需要通过 DataLoader 库来按 batch 加载数据，并且将文本以及标签都转换为模型可以接受的输入形式。前面我们已经通过 categories 搜集了数据集中的所有实体标签，因此很容易建立标签映射字典：
```


### 2. 数据集分词

### 3. 数据集处理

### 4. 模型训练

### 5. 模型评估

### 6. 模型保存

### 7. 模型加载

### 8. 模型预测