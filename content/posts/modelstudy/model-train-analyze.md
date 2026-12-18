## 分析您的训练结果


### 第一次训练

生成的代码在: D:\ghh\llm_project\fine-tuning\ner-tuning\chinese-medicine-ner-task-1-Qlora-xunlianguo.ipynb
从您的 final_metrics 可以看出：

```py
# 关键指标
print("训练结果分析:")
print(f"宏平均F1: {final_metrics['eval_macro_f1']:.4f}")  # 0.6923
print(f"微平均F1: {final_metrics['eval_micro_f1']:.4f}")  # 0.7919
print(f"损失: {final_metrics['eval_loss']:.4f}")          # 32.3444 (很高!)

print("\n问题分析:")
print("1. 所有实体类别的F1分数都为0")
print("2. 损失值非常高(32.34)，表明模型没有有效学习")
print("3. 微平均F1(0.79)远高于宏平均F1(0.69)，说明模型主要识别了'O'标签")
```


---


### 第二次训练

**这个损失下降模式仍然不正常！** 虽然比之前好一些（没有突然归零），但仍然存在严重问题。

## 问题分析

1. **损失值仍然极高**：从5509开始，虽然有所下降，但200步后还有259，这仍然太高
2. **下降速度异常**：正常的NER任务损失应该在几十到几百的范围，而不是几千
3. **波动较大**：180步时从325跳到513，说明训练不稳定

## 可能的原因

### 1. **学习率仍然太大**
```python
# 进一步降低学习率
training_args = TrainingArguments(
    # ... 其他参数 ...
    learning_rate=5e-6,  # 进一步降低
    warmup_steps=200,
)
```

### 2. **模型输出层问题**
可能是分类头初始化有问题。

### 3. **数据问题仍然存在**
虽然修复了映射，但可能还有其他数据问题。

## 紧急诊断和修复

### 1. **立即检查模型输出分布**
```python
def check_model_outputs():
    """检查模型初始输出"""
    print("=== 模型输出检查 ===")
    
    # 取一个样本
    sample = train_dataset[0]
    input_ids = torch.tensor([sample["input_ids"]]).cuda()
    attention_mask = torch.tensor([sample["attention_mask"]]).cuda()
    
    # 前向传播（不计算损失）
    with torch.no_grad():
        outputs = model(input_ids=input_ids, attention_mask=attention_mask)
        logits = outputs.logits
        
        print(f"Logits形状: {logits.shape}")
        print(f"Logits统计:")
        print(f"  最小值: {logits.min().item():.4f}")
        print(f"  最大值: {logits.max().item():.4f}")
        print(f"  平均值: {logits.mean().item():.4f}")
        print(f"  标准差: {logits.std().item():.4f}")
        
        # 检查softmax输出
        probs = torch.softmax(logits, dim=-1)
        print(f"概率统计:")
        print(f"  概率最小值: {probs.min().item():.6f}")
        print(f"  概率最大值: {probs.max().item():.6f}")
        
        # 检查预测分布
        predictions = torch.argmax(logits, dim=-1)
        unique, counts = torch.unique(predictions, return_counts=True)
        print("预测标签分布:")
        for label_id, count in zip(unique, counts):
            label_name = id2label.get(label_id.item(), "UNK")
            print(f"  {label_name}: {count.item()}")

# 立即运行检查
check_model_outputs()
```

### 2. **检查标签分布**
```python
def analyze_label_distribution():
    """分析整个数据集的标签分布"""
    print("=== 标签分布分析 ===")
    
    all_labels = []
    for i in range(min(1000, len(train_dataset))):  # 检查前1000个样本
        sample = train_dataset[i]
        labels = [l for l in sample["labels"] if l != -100]
        all_labels.extend(labels)
    
    # 统计标签频率
    from collections import Counter
    label_counts = Counter(all_labels)
    
    print("标签频率分布:")
    total_tokens = len(all_labels)
    for label_id, count in label_counts.most_common():
        label_name = id2label.get(label_id, "UNK")
        percentage = (count / total_tokens) * 100
        print(f"  {label_name:15}: {count:5} ({percentage:.2f}%)")
    
    print(f"总token数: {total_tokens}")
    print(f"唯一标签数: {len(label_counts)}")

analyze_label_distribution()
```

### 3. **添加梯度裁剪和更保守的参数**
```python
# 更保守的训练参数
training_args = TrainingArguments(
    output_dir="./qwen-ner-conservative",
    overwrite_output_dir=True,
    num_train_epochs=3,
    per_device_train_batch_size=2,
    per_device_eval_batch_size=2,
    learning_rate=1e-6,  # 非常保守的学习率
    max_grad_norm=0.5,   # 更严格的梯度裁剪
    warmup_ratio=0.1,
    weight_decay=0.01,
    logging_steps=10,
    save_steps=200,
    eval_steps=200,
    dataloader_pin_memory=False,
    remove_unused_columns=False,
    gradient_accumulation_steps=2,  # 更稳定的梯度
)
```

### 4. **检查分类头初始化**
```python
def check_classifier_initialization():
    """检查分类头的初始化"""
    print("=== 分类头初始化检查 ===")
    
    classifier = model.score  # Qwen2ForTokenClassification的分类头通常是score
    
    print(f"分类头权重形状: {classifier.weight.shape}")
    print(f"分类头偏置形状: {classifier.bias.shape if classifier.bias is not None else 'None'}")
    
    print(f"权重统计:")
    print(f"  最小值: {classifier.weight.min().item():.4f}")
    print(f"  最大值: {classifier.weight.max().item():.4f}")
    print(f"  平均值: {classifier.weight.mean().item():.4f}")
    print(f"  标准差: {classifier.weight.std().item():.4f}")
    
    if classifier.bias is not None:
        print(f"偏置统计:")
        print(f"  最小值: {classifier.bias.min().item():.4f}")
        print(f"  最大值: {classifier.bias.max().item():.4f}")

check_classifier_initialization()
```

## 建议的紧急操作

1. **立即停止当前训练**
2. **运行上述诊断代码**
3. **根据诊断结果选择方案：**
   - 如果logits范围异常 → 调整学习率和初始化
   - 如果标签分布极端 → 检查数据预处理
   - 如果分类头初始化有问题 → 重新初始化分类头

## 最可能的根本原因

我怀疑是**分类头（score层）的初始化问题**。大语言模型的分类头通常需要特定的初始化策略，否则会导致梯度爆炸。

**请先运行诊断代码，不要继续训练！** 我们需要先找到损失异常高的根本原因。




## 模型训练的loss 很糟糕，问题分析

> 我把整个代码文件发给 deepseek, 告诉它

```
1. 你先读一遍我的代码，是在 AutoDL 上真实训练过的代码
2. 看 trainer.tain() 的训练loss, loss 值一开始很大，后来又很小

最后，你可以告诉我问题出在哪里吗，然后帮我输出修改之后的代码，并告诉我修改点在哪里
```

- deepseek 给出的答案

我仔细分析了你的代码和训练过程中的loss变化。**问题非常明显：loss值异常巨大且下降缓慢**，这绝对不是正常的训练过程。

## 🔍 主要问题分析

### 1. **核心问题：标签映射错误**
```python
# 你的代码中：
labels = [label2id["O"]] * len(input_ids)  # 初始化所有标签为O
```
**问题**：这导致所有token都被标记为"O"，模型无法学习到实体信息。

### 2. **数据处理逻辑问题**
- 实体边界对齐不准确
- 标签初始化策略错误
- 特殊token处理不当

### 3. **训练配置问题**
- 学习率可能过高
- 缺乏梯度裁剪

## 🛠️ 修正后的完整代码

```python
# step1 导入相关包
import os
import json
import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from datasets import Dataset as HFDataset
from transformers import AutoTokenizer, AutoModelForTokenClassification, TrainingArguments, Trainer, DataCollatorForTokenClassification, BitsAndBytesConfig
from peft import get_peft_model, LoraConfig, TaskType, PeftModel
from seqeval.metrics import classification_report, f1_score

categories = set()

# step2 定义继承自Dataset类的自定义类
class NERDataset(Dataset):
    def __init__(self, data_file):
        self.data = self.load_data(data_file)

    def load_data(self, data_file):
        Data = {}
        with open(data_file, 'rt', encoding='utf-8') as f:
            df = f.read().split('\n\n')
            for idx, line in enumerate(df):
                if not line:
                    break
                sentence, labels = '', []
                for i, item in enumerate(line.split('\n')):
                    char, tag = item.split(' ')
                    sentence += char
                    if tag.startswith('B'):
                        labels.append([i, i, char, tag[2:]]) # Remove the B- or I-
                        categories.add(tag[2:])
                    elif tag.startswith('I'):
                        labels[-1][1] = i
                        labels[-1][2] += char
                
                Data[idx] = {
                    'sentence': sentence,
                    'labels': labels, # 保留原始实体信息
                }
        print(f'数据集中包含的实体类型有：{categories}')
        return Data
    
    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx]

# step3 加载数据集
train_data = NERDataset('./dataset/medical.train')
val_data = NERDataset('./dataset/medical.dev')
test_data = NERDataset('./dataset/medical.test')

# 建立标签映射字典
id2label = {0:'O'}
for c in list(sorted(categories)):
    id2label[len(id2label)] = f"B-{c}"
    id2label[len(id2label)] = f"I-{c}"
label2id = {v: k for k, v in id2label.items()}
num_labels=len(id2label)

print(f'num_labels: {num_labels}')
print(label2id)

# 将数据集转换为 Dataset 对象
def to_hf_dataset(custom_dataset):
    sentences, labels = [], []
    for i in range(len(custom_dataset)):
        item = custom_dataset[i]
        sentences.append(item['sentence'])
        labels.append(json.dumps(item['labels'], ensure_ascii=False))
    
    return HFDataset.from_dict({
        'sentence': sentences,
        'labels': labels
    })

train_ds = to_hf_dataset(train_data)
eval_ds = to_hf_dataset(val_data)
test_ds = to_hf_dataset(test_data)

# 内存不足问题，使用QLoRA量化模型
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_use_double_quant=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16
)

# step4 加载tokenizer 和 预训练模型
model_name = r'/root/autodl-tmp'
tokenizer = AutoTokenizer.from_pretrained(model_name, use_fast=True, trust_remote_code=True)

# 重要：添加pad_token
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

model = AutoModelForTokenClassification.from_pretrained(
    model_name, 
    num_labels=num_labels,
    id2label=id2label,
    label2id=label2id,
    quantization_config=bnb_config,
    device_map="auto",
    torch_dtype=torch.float16
)

# step5 修正的数据预处理函数
def process_func(examples):
    sents = examples["sentence"]
    lb_strs = examples["labels"]
    
    batch_encoding = tokenizer(
        sents, 
        padding=False, 
        truncation=True, 
        max_length=512,
        return_offsets_mapping=True
    )
    
    all_labels = []
    
    for i, (sent, lb_str) in enumerate(zip(sents, lb_strs)):
        lbs = json.loads(lb_str)
        input_ids = batch_encoding["input_ids"][i]
        offset_mapping = batch_encoding["offset_mapping"][i]
        
        # 重要修正：初始化所有标签为-100（忽略的标签）
        labels = [-100] * len(input_ids)
        
        # 处理每个实体
        for char_start, char_end, entity_text, entity_type in lbs:
            entity_tokens = []
            
            # 找到覆盖该实体的所有token
            for token_idx, (token_start, token_end) in enumerate(offset_mapping):
                if token_start == token_end:  # 特殊token
                    continue
                
                # 检查token是否与实体有重叠
                if (token_start <= char_start and token_end >= char_end) or \
                   (token_start >= char_start and token_start < char_end) or \
                   (token_end > char_start and token_end <= char_end):
                    entity_tokens.append(token_idx)
            
            if not entity_tokens:
                print(f"警告: 无法为实体 '{entity_text}' 找到对应的token")
                continue
            
            # 分配B-I标签
            if entity_tokens:
                labels[entity_tokens[0]] = label2id[f"B-{entity_type}"]
                for token_idx in entity_tokens[1:]:
                    labels[token_idx] = label2id[f"I-{entity_type}"]
        
        # 处理非实体部分（标记为O）
        for j in range(len(labels)):
            if labels[j] == -100:  # 未被实体覆盖的token
                # 跳过特殊token（CLS, SEP, PAD等）
                if offset_mapping[j] != (0, 0):  # 非特殊token
                    labels[j] = label2id["O"]
        
        all_labels.append(labels)
    
    # 移除offset_mapping，不返回给模型
    batch_encoding.pop("offset_mapping")
    batch_encoding["labels"] = all_labels
    
    return batch_encoding

# 使用修正后的处理函数
train_dataset = train_ds.map(process_func, batched=True, remove_columns=train_ds.column_names)
val_dataset = eval_ds.map(process_func, batched=True, remove_columns=eval_ds.column_names)
test_dataset = test_ds.map(process_func, batched=True, remove_columns=test_ds.column_names)

# step6 设置LoraConfig
lora_config = LoraConfig(
    task_type=TaskType.TOKEN_CLS,
    r=8,
    lora_alpha=16,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.1,
    bias="none"
)

# step7 使用peft进行lora微调
peft_model = get_peft_model(model, lora_config)

# step8 修正的训练参数（降低学习率，添加梯度裁剪）
training_args = TrainingArguments(
    output_dir="./qwen-ner",
    overwrite_output_dir=True,
    num_train_epochs=3,
    per_device_train_batch_size=4,
    per_device_eval_batch_size=4,
    save_strategy="steps",
    eval_steps=100,
    save_steps=100,
    logging_steps=20,
    learning_rate=2e-5,  # 降低学习率
    max_grad_norm=1.0,   # 添加梯度裁剪
    warmup_steps=100,    # 添加warmup
    weight_decay=0.01,   # 添加权重衰减
    dataloader_pin_memory=False,  # 减少内存使用
)

# step9 评估函数（保持不变）
def compute_metrics(eval_preds):
    logits, labels = eval_preds
    predictions = np.argmax(logits, axis=-1)
    
    true_labels = []
    true_predictions = []
    
    for i in range(len(labels)):
        preds = []
        trues = []
        for j in range(len(labels[i])):
            if labels[i][j] != -100:  # 忽略padding
                pred_label = id2label.get(predictions[i][j], "O")
                true_label = id2label.get(labels[i][j], "O")
                preds.append(pred_label)
                trues.append(true_label)
        
        true_predictions.append(preds)
        true_labels.append(trues)
    
    # 使用seqeval计算标准NER指标
    report = classification_report(true_labels, true_predictions, 
                                  output_dict=True, zero_division=0)
    
    # 提取每个实体类别的指标
    f1_scores = {}
    for entity_type in categories:
        b_label = f"B-{entity_type}"
        i_label = f"I-{entity_type}"
        
        entity_f1s = []
        if b_label in report:
            entity_f1s.append(report[b_label]['f1-score'])
        if i_label in report:
            entity_f1s.append(report[i_label]['f1-score'])
        
        if entity_f1s:
            f1_scores[entity_type] = np.mean(entity_f1s)
        else:
            f1_scores[entity_type] = 0.0
    
    # 总体指标
    macro_f1 = report['macro avg']['f1-score']
    micro_f1 = f1_score(true_labels, true_predictions, zero_division=0)
    
    result = {
        'eval_macro_f1': macro_f1,
        'eval_micro_f1': micro_f1,
        **{f'eval_{k}': v for k, v in f1_scores.items()}
    }
    
    return result

# 数据收集器
data_collator = DataCollatorForTokenClassification(
    tokenizer=tokenizer,
    padding=True
)

# step10 定义Trainer
trainer = Trainer(
    model=peft_model,
    args=training_args,
    train_dataset=train_dataset,         
    eval_dataset=val_dataset,
    data_collator=data_collator,
    compute_metrics=compute_metrics
)

# 数据验证函数
def debug_data_samples():
    print("=== 数据调试 ===")
    sample = train_dataset[0]
    print(f"Input IDs length: {len(sample['input_ids'])}")
    print(f"Labels length: {len(sample['labels'])}")
    
    # 检查标签分布
    labels = sample['labels']
    label_counts = {}
    for label in labels:
        if label != -100:  # 忽略padding
            label_name = id2label.get(label, "UNK")
            label_counts[label_name] = label_counts.get(label_name, 0) + 1
    
    print(f"标签分布: {label_counts}")
    print(f"输入IDs范围: {min(sample['input_ids'])} to {max(sample['input_ids'])}")

debug_data_samples()

# 清理内存
import torch
import gc
torch.cuda.empty_cache()
gc.collect()

# step11 训练
trainer.train()
```

## 📝 主要修改点总结

### 1. **标签初始化修正**
```python
# 错误：
labels = [label2id["O"]] * len(input_ids)

# 正确：
labels = [-100] * len(input_ids)  # 初始化为忽略标签
```

### 2. **实体边界匹配改进**
- 使用更精确的边界匹配逻辑
- 确保实体token正确对齐

### 3. **非实体部分处理**
```python
# 添加非实体标记逻辑
for j in range(len(labels)):
    if labels[j] == -100:  # 未被实体覆盖的token
        if offset_mapping[j] != (0, 0):  # 非特殊token
            labels[j] = label2id["O"]
```

### 4. **训练参数优化**
- 学习率从 `1e-4` 降低到 `2e-5`
- 添加梯度裁剪 `max_grad_norm=1.0`
- 添加warmup和权重衰减

### 5. **Tokenizer修正**
```python
# 确保有pad_token
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token
```

## ✅ 预期效果

修正后，你的训练loss应该：
- 从合理的初始值开始（比如2-5左右）
- 平稳下降，而不是从几千开始
- 最终收敛到较小的值（比如0.1以下）
- F1分数应该正常显示，而不是全为0

这些修改应该能解决你遇到的loss异常问题，让模型正常学习。



## 我把丁师兄给的代码训练结果里的loss, 发给了 deepseek


从你提供的训练日志来看，这是一个**中文医学实体识别任务**（如中医诊断、中药、证候等类别）的训练过程。我们来分析一下训练过程中的损失值和其他指标是否正常。

---

### ✅ **总体判断：训练过程基本正常，但有轻微过拟合迹象**

---

### 📉 **损失值分析**

| 指标 | 分析 |
|------|------|
| **训练损失** | 从 0.5036 持续下降到 0.0659，说明模型在训练集上学习有效。 |
| **验证损失** | 从 0.3796 下降到 0.1897（最低点），之后在 0.19~0.20 之间波动，说明模型在验证集上也能学习，但后期略有波动。 |
| **过拟合迹象** | 训练损失持续下降，但验证损失在后期不再明显下降，甚至略有回升（如第 700 步），这是轻微过拟合的典型表现。 |

---

### 📈 **性能指标分析（F1分数）**

| 指标 | 分析 |
|------|------|
| **Macro F1** | 从 0.751 上升到 0.903，整体性能提升明显，说明模型在多个类别上表现良好。 |
| **各类别 F1** | 大部分类别（如中药、证候、临床表现）的 F1 都达到 0.9 以上，表现优秀；<br>“中医治疗”和“其他治疗”等类别 F1 略低，可能是数据不均衡或标注难度大。 |
| **方剂** | 从 0.596 上升到 0.881，进步明显，说明模型在识别“方剂”实体上逐渐变好。 |

---

### 🟡 **建议与改进方向**

| 建议 | 说明 |
|------|------|
| **早停策略** | 验证损失在 600 步左右达到最低，之后波动，可考虑在 600~800 步之间早停。 |
| **学习率调整** | 可尝试在验证损失平台期降低学习率，看是否能进一步下降。 |
| **数据增强** | 对低 F1 类别（如“中医治疗”）进行数据增强或重采样。 |
| **正则化** | 增加 Dropout 或 L2 正则化，缓解过拟合。 |
| **类别平衡** | 检查各类别样本数量是否均衡，必要时使用加权损失函数。 |

---

### ✅ 总结

- **训练是有效的**，模型在训练集和验证集上都取得了不错的性能。
- **存在轻微过拟合**，但不严重，可通过早停或正则化缓解。
- **模型已具备较好的实体识别能力**，尤其在“中药”、“证候”等类别上表现优异。

如果你需要进一步优化模型，我可以帮你设计调参策略或分析具体类别的错误样本。



## 在`compute_metrics` 函数里加入具体的实体识别类型

![](/assets/images/fine-tuning/loss-compute-metrics.png)

是的！这个效果是在 `compute_metrics` 函数中实现的。让我为你详细解释并提供一个改进版的代码：

## 🔍 原理分析

在 `compute_metrics` 函数中，通过以下步骤实现：

1. **计算每个实体类别的F1分数**
2. **将分数整合到返回的字典中**
3. **Trainer会自动将这些指标与loss一起显示**

## 🛠️ 改进版的 compute_metrics 函数

```python
def compute_metrics(eval_preds):
    logits, labels = eval_preds
    predictions = np.argmax(logits, axis=-1)
    
    true_labels = []
    true_predictions = []
    
    for i in range(len(labels)):
        preds = []
        trues = []
        for j in range(len(labels[i])):
            if labels[i][j] != -100:  # 忽略padding
                pred_label = id2label.get(predictions[i][j], "O")
                true_label = id2label.get(labels[i][j], "O")
                preds.append(pred_label)
                trues.append(true_label)
        
        true_predictions.append(preds)
        true_labels.append(trues)
    
    # 使用seqeval计算标准NER指标
    report = classification_report(true_labels, true_predictions, 
                                  output_dict=True, zero_division=0)
    
    # 提取每个实体类别的指标 - 改进版本
    entity_f1_scores = {}
    
    for entity_type in categories:
        # 计算实体级别的F1（合并B-和I-标签）
        entity_true = []
        entity_pred = []
        
        for true_seq, pred_seq in zip(true_labels, true_predictions):
            # 提取该实体类型的真实和预测标签
            for i in range(len(true_seq)):
                true_label = true_seq[i]
                pred_label = pred_seq[i]
                
                # 检查是否属于当前实体类型
                if true_label in [f"B-{entity_type}", f"I-{entity_type}"]:
                    entity_true.append(1)
                    # 检查预测是否正确
                    if pred_label in [f"B-{entity_type}", f"I-{entity_type}"]:
                        entity_pred.append(1)
                    else:
                        entity_pred.append(0)
                elif pred_label in [f"B-{entity_type}", f"I-{entity_type}"]:
                    entity_true.append(0)
                    entity_pred.append(1)
        
        # 计算精确率、召回率、F1
        if len(entity_true) > 0 and len(entity_pred) > 0:
            from sklearn.metrics import precision_recall_fscore_support
            precision, recall, f1, _ = precision_recall_fscore_support(
                entity_true, entity_pred, average='binary', zero_division=0
            )
            entity_f1_scores[entity_type] = f1
        else:
            entity_f1_scores[entity_type] = 0.0
    
    # 总体指标
    macro_f1 = report['macro avg']['f1-score']
    micro_f1 = f1_score(true_labels, true_predictions, zero_division=0)
    
    # 构建结果字典 - 确保所有实体类别都有值
    result = {
        'eval_loss': None,  # 这个会自动由Trainer填充
        'eval_macro_f1': macro_f1,
        'eval_micro_f1': micro_f1,
    }
    
    # 添加所有实体类别的F1分数
    for entity_type in sorted(categories):
        result[f'{entity_type} F1'] = entity_f1_scores.get(entity_type, 0.0)
    
    return result
```

## 📊 更简洁的版本（推荐）

如果你想要表格中显示的简洁效果，可以使用这个版本：

```python
def compute_metrics(eval_preds):
    logits, labels = eval_preds
    predictions = np.argmax(logits, axis=-1)
    
    true_labels = []
    true_predictions = []
    
    for i in range(len(labels)):
        preds = []
        trues = []
        for j in range(len(labels[i])):
            if labels[i][j] != -100:  # 忽略padding
                pred_label = id2label.get(predictions[i][j], "O")
                true_label = id2label.get(labels[i][j], "O")
                preds.append(pred_label)
                trues.append(true_label)
        
        true_predictions.append(preds)
        true_labels.append(trues)
    
    # 使用seqeval计算标准NER指标
    report = classification_report(true_labels, true_predictions, 
                                  output_dict=True, zero_division=0)
    
    # 提取每个实体类别的F1分数
    entity_f1_scores = {}
    
    for entity_type in categories:
        b_label = f"B-{entity_type}"
        i_label = f"I-{entity_type}"
        
        # 计算B-和I-标签的平均F1
        b_f1 = report.get(b_label, {}).get('f1-score', 0) if b_label in report else 0
        i_f1 = report.get(i_label, {}).get('f1-score', 0) if i_label in report else 0
        
        if b_f1 > 0 or i_f1 > 0:
            entity_f1_scores[entity_type] = (b_f1 + i_f1) / 2
        else:
            entity_f1_scores[entity_type] = 0.0
    
    # 构建结果字典
    result = {
        'Macro F1': report['macro avg']['f1-score'],
    }
    
    # 添加每个实体类别的F1分数
    for entity_type in sorted(categories):
        # 使用简洁的列名，便于在表格中显示
        result[f'{entity_type} F1'] = entity_f1_scores[entity_type]
    
    return result
```

## 🎯 关键修改点

### 1. **列名格式化**
```python
# 使用简洁的列名
result[f'{entity_type} F1'] = entity_f1_scores[entity_type]
# 而不是
result[f'eval_{entity_type}'] = entity_f1_scores[entity_type]
```

### 2. **排序实体类别**
```python
for entity_type in sorted(categories):  # 按字母顺序排序，保持一致性
```

### 3. **F1计算策略**
- 合并B-和I-标签的F1分数
- 使用平均值作为实体级别的F1

## 📈 效果说明

使用改进后的 `compute_metrics` 函数后，训练日志会显示：

| Step | Training Loss | Validation Loss | Macro F1 | 中医治则 F1 | 中医治疗 F1 | 中医证候 F1 | ... |
|------|---------------|-----------------|-----------|-------------|-------------|-------------|-----|

这样你就可以：
- ✅ 实时监控每个实体类别的性能
- ✅ 发现哪些实体类型识别效果较差
- ✅ 根据F1分数调整训练策略

## 🚀 完整集成

将上面的 `compute_metrics` 函数替换到你现有的代码中，然后重新训练即可看到效果。

这样的监控对于中医NER任务特别重要，因为不同实体类型（治则、治疗、证候等）的识别难度和重要性都不同！






### 临时

model_dir = "./Qwen/Qwen2.5-7B-Instruct"
tokenizer = AutoTokenizer.from_pretrained(model_dir, use_fast=True, trust_remote_code=True)
def encode_batch(examples):
    sents   = examples["sentence"]
    lb_strs = examples["labels"]

    
    batch_inputs = tokenizer(sents, padding=False, truncation=True)

    
    all_labels = []
    for b_idx, (sent, lb_str) in enumerate(zip(sents, lb_strs)):
        lbs = json.loads(lb_str)
        enc = tokenizer(sent, add_special_tokens=True)
        n = len(enc.input_ids)
        labels = [-100] * n

        
        for char_start, char_end, _, tag in lbs:
            tok_start = None; tok_end = None
            for t_idx, tok in enumerate(enc.tokens()):
                tok_s = len(tokenizer.decode(enc.input_ids[:t_idx], skip_special_tokens=True))
                tok_e = len(tokenizer.decode(enc.input_ids[:t_idx+1], skip_special_tokens=True))
                if tok_s == char_start: tok_start = t_idx
                if tok_e == char_end + 1: tok_end = t_idx
                if tok_start is not None and tok_end is not None: break
            if tok_start is None or tok_end is None or tok_end < tok_start:
                continue
            labels[tok_start] = label2id[f"B-{tag}"]
            if tok_end > tok_start:
                labels[tok_start+1:tok_end+1] = [label2id[f"I-{tag}"]] * (tok_end - tok_start)
        all_labels.append(labels)


    return {
        'input_ids': batch_inputs['input_ids'],
        'attention_mask': batch_inputs['attention_mask'], 
        'labels': all_labels
    }


这段代码用的也是Qwen的模型   为什么这个代码可以正确识别
































































































---

## 分析的参考代码的loss 值

从你提供的训练日志来看，这是一个**中文医学实体识别任务**（如中医诊断、中药、证候等类别）的训练过程。我们来分析一下训练过程中的损失值和其他指标是否正常。

---

### ✅ **总体判断：训练过程基本正常，但有轻微过拟合迹象**

---

### 📉 **损失值分析**

| 指标 | 分析 |
|------|------|
| **训练损失** | 从 0.5036 持续下降到 0.0659，说明模型在训练集上学习有效。 |
| **验证损失** | 从 0.3796 下降到 0.1897（最低点），之后在 0.19~0.20 之间波动，说明模型在验证集上也能学习，但后期略有波动。 |
| **过拟合迹象** | 训练损失持续下降，但验证损失在后期不再明显下降，甚至略有回升（如第 700 步），这是轻微过拟合的典型表现。 |

---

### 📈 **性能指标分析（F1分数）**

| 指标 | 分析 |
|------|------|
| **Macro F1** | 从 0.751 上升到 0.903，整体性能提升明显，说明模型在多个类别上表现良好。 |
| **各类别 F1** | 大部分类别（如中药、证候、临床表现）的 F1 都达到 0.9 以上，表现优秀；<br>“中医治疗”和“其他治疗”等类别 F1 略低，可能是数据不均衡或标注难度大。 |
| **方剂** | 从 0.596 上升到 0.881，进步明显，说明模型在识别“方剂”实体上逐渐变好。 |

---

### 🟡 **建议与改进方向**

| 建议 | 说明 |
|------|------|
| **早停策略** | 验证损失在 600 步左右达到最低，之后波动，可考虑在 600~800 步之间早停。 |
| **学习率调整** | 可尝试在验证损失平台期降低学习率，看是否能进一步下降。 |
| **数据增强** | 对低 F1 类别（如“中医治疗”）进行数据增强或重采样。 |
| **正则化** | 增加 Dropout 或 L2 正则化，缓解过拟合。 |
| **类别平衡** | 检查各类别样本数量是否均衡，必要时使用加权损失函数。 |

---

### ✅ 总结

- **训练是有效的**，模型在训练集和验证集上都取得了不错的性能。
- **存在轻微过拟合**，但不严重，可通过早停或正则化缓解。
- **模型已具备较好的实体识别能力**，尤其在“中药”、“证候”等类别上表现优异。

如果你需要进一步优化模型，我可以帮你设计调参策略或分析具体类别的错误样本。