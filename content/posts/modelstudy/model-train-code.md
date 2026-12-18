## 如何基于一个已有模型进行预训练
1. 首先设定模型路径
2. 然后加载预训练大模型
3. 将模型插入显卡
4. 读取数据，进行分词
5. 设定训练参数
6. 清零梯度
7. 前向传播
8. 反向传播和优化
9. 打印训练进度

### 1. 设定模型路径
```py
model_path = "THUDM/chatglm2-6b"
```

### 2. 加载预训练大模型
```py
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# 加载预训练大模型
model = AutoModelForCausalLM.from_pretrained(model_path)
tokenizer = AutoTokenizer.from_pretrained(model_path)


```py
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# 设定模型路径
model_path = "THUDM/chatglm2-6b"

# 加载预训练大模型
model = AutoModelForCausalLM.from_pretrained(model_path)
tokenizer = AutoTokenizer.from_pretrained(model_path)

# 将模型插入显卡
model.to("cuda")
# 定义一个优化器
optimizer = AdamW(model.parameters(), lr=1e-5)

text = '今天天气不错'
# 对输入文本进行分词
# input_ids = tokenizer(text, return_tensors='pt').input_ids.to("cuda")
input = tokenizer(text, return_tensors='pt')
# 将分词的input 也放入显卡
input = {k: v.to("cuda") for k,v in input.items()}

# 设置lables 和 input 一致
input['labels'] = input['input_ids'].clone()

# 前向传播
output = model(**input)

# huggingface 大模型的输出里，包含了loss，这是因为我们传入了labels
# 所以模型前向传播时，会自动计算loss



# 获取模型的loss
loss = outputs.loss
# 有了loss，我们就可以进行后向传播/反向传播
loss.backward()
# 更新模型参数, 保存模型
optimizer.step()
optimizer.zero_grad()

model.save_pretrained("output_dir")
```

### 3. 设定训练参数

```py
from transformers import AdamW, get_linear_schedule_with_warmup




```

```py
def train_model():

  return model


# 清零梯度
model.zero_grad()

# 前向传播
outputs = model(
  input_ids=input_ids,
  attention_mask=attention_mask,
  labels=labels
)

loss = outputs.loss
total_train_loss += loss.item()

# 反向传播和优化
loss.backward()
optimizer.step()
scheduler.step()

# 打印训练进度
if (step + 1) % 10 == 0:
  print(f"训练批次: {step + 1}/{len(train_loader)}, 损失: {loss.item():.4f}")
```


### 4. 代码比较

- 第一段代码
```py
input_ids = tokenizer(text, return_tensors='pt').input_ids.to("cuda")
```

- 第二段代码
```py
input = tokenizer(text, return_tensors='pt')
input = {k: v.to("cuda") for k,v in input.items()}
```


| 特性 | 第一段代码 | 第二段代码 |
|------|------------|------------|
| **返回内容** | 只获取 `input_ids` | 获取所有tokenizer输出 |
| **数据结构** | 单个张量 (`input_ids`) | 字典 (包含所有字段) |
| **内存占用** | 较少 | 较多 |
| **适用场景** | 只需要input_ids时 | 需要所有输入信息时 |
| **灵活性** | 较低 | 较高 |


### 5. 随机种子
```py
# 设置随机种子，保证结果可复现
def set_seed(seed=42):
  torch.manual_seed(seed)
  torch.cuda.manual_seed_all(seed)
  np.random.seed(seed)
  torch.backends.cudnn.deterministic = True

在大语言模型训练中，这段代码的作用
```

这段代码在大语言模型训练中的作用是**固定随机种子，确保实验结果的可复现性**，具体来说有以下几个关键作用：

1. **控制随机性来源**：
  - 为PyTorch框架本身设置随机种子（`torch.manual_seed`）
  - 为所有CUDA设备设置随机种子（`torch.cuda.manual_seed_all`）
  - 为NumPy库设置随机种子（`np.random.seed`）
  - 启用cuDNN的确定性模式（`torch.backends.cudnn.deterministic = True`）

2. **保证实验可复现**：
  在大语言模型训练中，存在大量随机操作（如参数初始化、数据打乱、dropout层随机失活、注意力机制中的随机采样等）。通过固定随机种子，能确保每次运行代码时：
  - 从相同初始状态开始训练
  - 数据处理的随机过程完全一致
  - 模型中的随机操作产生相同结果

3. **便于调试和对比**：
  当需要对比不同超参数、不同模型结构的效果时，固定随机种子可以排除随机性对结果的干扰，确保实验结论的可靠性。

这种做法在机器学习和深度学习领域是一种最佳实践，尤其对于需要严谨验证模型改进效果的场景至关重要。