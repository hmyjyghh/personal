## OM 错误

```
OutOfMemoryError: CUDA out of memory. Tried to allocate 260.00 MiB. GPU 0 has a total capacity of 23.55 GiB of which 225.00 MiB is free. Including non-PyTorch memory, this process has 23.32 GiB memory in use. Of the allocated memory 22.80 GiB is allocated by PyTorch, and 149.64 MiB is reserved by PyTorch but unallocated. If reserved but unallocated memory is large try setting PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True to avoid fragmentation.  See documentation for Memory Management  (https://pytorch.org/docs/stable/notes/cuda.html#environment-variables)
```

这是一个典型的 **GPU 内存不足** 错误。你的 GPU 有 24GB 内存，但已经被占用了 23.32GB，只剩下 225MB 可用。

## 🔧 立即解决方案

### 方案1：清理内存并减少批次大小

```python
import torch
import gc

# 清理GPU内存
torch.cuda.empty_cache()
gc.collect()

# 检查当前GPU内存使用情况
print(f"GPU内存使用: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
print(f"GPU内存保留: {torch.cuda.memory_reserved()/1024**3:.2f} GB")

# 减少批次大小
training_args = TrainingArguments(
  output_dir="./results",
  per_device_train_batch_size=2,  # 大幅减少批次大小
  per_device_eval_batch_size=2,
  dataloader_drop_last=True,  # 丢弃不完整的批次
  ...
)
```

### 方案2：使用梯度累积

```python
training_args = TrainingArguments(
    output_dir="./results",
    per_device_train_batch_size=2,      # 小批次
    gradient_accumulation_steps=8,       # 梯度累积
    per_device_eval_batch_size=2,
    dataloader_drop_last=True,
    ...
)
```

### 方案3：启用内存优化

```python
training_args = TrainingArguments(
    output_dir="./results",
    per_device_train_batch_size=2,
    gradient_accumulation_steps=4,
    # 内存优化选项
    dataloader_pin_memory=False,  # 禁用内存锁定
    fp16=True,  # 使用混合精度训练
    # 或者使用bf16（如果GPU支持）
    # bf16=True,
    ...
)
```

## 🎯 完整的优化配置

```python
from transformers import TrainingArguments, Trainer

# 优化的训练参数
training_args = TrainingArguments(
    output_dir="./results",
    overwrite_output_dir=True,
    
    # 批次大小优化
    per_device_train_batch_size=2,      # 小批次
    per_device_eval_batch_size=2,
    gradient_accumulation_steps=8,      # 等效批次大小 = 2 * 8 = 16
    
    # 内存优化
    dataloader_drop_last=True,
    dataloader_pin_memory=False,
    fp16=True,                          # 混合精度训练
    
    # 训练参数
    num_train_epochs=3,
    learning_rate=2e-5,
    warmup_steps=500,
    weight_decay=0.01,
    
    # 保存和日志
    logging_dir="./logs",
    logging_steps=50,
    save_steps=500,
    eval_steps=500,
    
    # 防止内存泄漏
    remove_unused_columns=True,
    label_names=["labels"],
)
```

## 🔧 高级内存优化技术

### 方案4：使用DeepSpeed（推荐用于大模型）

```python
# 创建deepspeed配置
deepspeed_config = {
    "fp16": {
        "enabled": True
    },
    "optimizer": {
        "type": "AdamW",
        "params": {
            "lr": 2e-5
        }
    },
    "zero_optimization": {
        "stage": 2,  # 使用ZeRO第二阶段
        "offload_optimizer": {
            "device": "cpu"  # 将优化器卸载到CPU
        }
    },
    "train_batch_size": 16,
    "gradient_accumulation_steps": 8
}

training_args = TrainingArguments(
    output_dir="./results",
    per_device_train_batch_size=2,
    deepspeed=deepspeed_config,  # 使用DeepSpeed
    ...
)
```

### 方案5：模型内存优化

```python
from transformers import AutoModelForTokenClassification

# 加载模型时启用内存优化
model = AutoModelForTokenClassification.from_pretrained(
    "bert-base-chinese",
    num_labels=len(label2id),
    id2label=id2label,
    label2id=label2id,
    # 内存优化
    torch_dtype=torch.float16,  # 使用半精度
)

# 或者动态量化
model = model.half()  # 转换为半精度
```

## 🚀 立即执行的紧急方案

```python
# 立即执行的完整方案
import torch
import gc

# 1. 清理内存
torch.cuda.empty_cache()
gc.collect()

# 2. 设置环境变量（在代码开头）
import os
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"

# 3. 最小化批次大小
training_args = TrainingArguments(
    output_dir="./results",
    per_device_train_batch_size=1,      # 最小批次
    gradient_accumulation_steps=16,     # 累积到16
    per_device_eval_batch_size=1,
    dataloader_drop_last=True,
    dataloader_pin_memory=False,
    fp16=True,
    remove_unused_columns=True,
    num_train_epochs=3,
    learning_rate=2e-5,
    logging_steps=10,
    save_steps=500,
)

# 4. 创建Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=eval_dataset,
    tokenizer=tokenizer,
)

# 5. 开始训练
try:
    trainer.train()
except RuntimeError as e:
    if "out of memory" in str(e):
        print("内存仍然不足，尝试进一步优化...")
        # 进一步减少批次大小或使用CPU训练
```

## 💡 预防措施

### 监控GPU内存

```python
def print_gpu_memory():
    if torch.cuda.is_available():
        print(f"已分配: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
        print(f"已保留: {torch.cuda.memory_reserved()/1024**3:.2f} GB")
        print(f"最大已分配: {torch.cuda.max_memory_allocated()/1024**3:.2f} GB")

# 在训练循环中定期调用
print_gpu_memory()
```

### 使用更小的模型

```python
# 如果仍然内存不足，使用更小的模型
from transformers import AutoModelForTokenClassification

model = AutoModelForTokenClassification.from_pretrained(
  "hfl/chinese-bert-wwm-ext",  # 更小的中文模型
  # 或者 "hfl/chinese-roberta-wwm-ext"
  num_labels=len(label2id),
  id2label=id2label,
  label2id=label2id,
)
```

## 🎯 推荐执行顺序

1. **立即执行**：方案1 + 方案3（清理内存 + 小批次 + FP16）
2. **如果仍然OOM**：添加方案4（DeepSpeed）
3. **最后手段**：使用更小的模型或CPU训练

选择其中一个组合方案应该能解决你的内存问题！



## OM错误，清理内存后再开始训练

```py
# 在开始训练前清理内存
import torch
import gc

# 清理GPU内存
torch.cuda.empty_cache()
gc.collect()

# 检查可用内存
print(f"GPU内存使用情况:")
print(f"已分配: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
print(f"已缓存: {torch.cuda.memory_reserved()/1024**3:.2f} GB")
```
从您的内存使用情况来看，我发现了问题所在：

## 内存分析

```
已分配: 4.17 GB  (实际使用的GPU内存)
已缓存: 6.66 GB  (预分配的缓存内存)
剩余可用: 约 12.72 GB (24GB - 4.17GB - 6.66GB)
```

**关键问题**：模型加载后已经占用了4.17GB，但训练开始时会需要更多内存用于前向传播、反向传播和优化器状态。

## 具体问题分析

1. **模型参数**：7B模型在float16下约需要14GB
2. **优化器状态**：Adam优化器需要2倍模型参数内存
3. **激活值/梯度**：需要额外内存
4. **当前状态**：模型只部分加载到GPU

## 解决方案

### 方案1：立即清理缓存并重新加载

```python
import torch
import gc

# 强制清理缓存
torch.cuda.empty_cache()
gc.collect()

print("清理后内存:")
print(f"已分配: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
print(f"已缓存: {torch.cuda.memory_reserved()/1024**3:.2f} GB")
```

### 方案2：使用更小的模型（推荐）

```python
# 切换到更小的模型
small_model_name = "Qwen/Qwen2.5-1.5B"  # 或 "Qwen/Qwen2.5-0.5B"

print(f"切换到更小的模型: {small_model_name}")

# 重新加载tokenizer和模型
tokenizer = AutoTokenizer.from_pretrained(small_model_name)
model = AutoModelForTokenClassification.from_pretrained(
    small_model_name, 
    num_labels=len(label2id),
    id2label=id2label,
    label2id=label2id,
    torch_dtype=torch.float16,
    device_map="auto"
)
```

### 方案3：优化数据加载

```python
# 进一步优化数据参数
training_args = TrainingArguments(
    output_dir="./qwen-ner",
    overwrite_output_dir=True,
    num_train_epochs=3,
    per_device_train_batch_size=1,  # 必须为1
    per_device_eval_batch_size=1,
    gradient_accumulation_steps=8,  # 增加梯度累积
    save_strategy="steps",
    eval_steps=500,  # 减少评估频率
    save_steps=500,
    logging_steps=100,
    learning_rate=2e-4,
    fp16=True,
    dataloader_pin_memory=False,
    remove_unused_columns=False,
    # 添加内存优化参数
    dataloader_num_workers=0,  # 避免多进程内存开销
    no_cuda=False,
)

# 优化collate_fn，减小序列长度
def collote_fn_memory_optimized(batch_samples):
    batch_sentence = [sample['sentence'][:100] for sample in batch_samples]  # 限制句子长度
    batch_char_labels = [sample['char_labels'][:100] for sample in batch_samples]
    
    batch_inputs = tokenizer(
        batch_sentence,
        padding=True,
        truncation=True,
        max_length=64,  # 进一步减小序列长度
        return_tensors="pt",
        is_split_into_words=True
    )
    
    # 其余代码不变...
    aligned_labels = []
    for i, char_labels in enumerate(batch_char_labels):
        word_ids = batch_inputs.word_ids(batch_index=i)
        token_labels = []
        
        for word_idx in word_ids:
            if word_idx is None:
                token_labels.append(-100)
            else:
                token_labels.append(label2id[char_labels[word_idx]])
        
        aligned_labels.append(token_labels)
    
    batch_inputs['labels'] = torch.tensor(aligned_labels, dtype=torch.long)
    return batch_inputs
```

### 方案4：分步加载和训练

```python
# 分步验证内存使用
def step_by_step_memory_check():
    print("=== 分步内存检查 ===")
    
    # 1. 加载模型
    print("1. 加载模型...")
    model = AutoModelForTokenClassification.from_pretrained(
        model_name, 
        num_labels=len(label2id),
        id2label=id2label,
        label2id=label2id,
        torch_dtype=torch.float16,
        device_map="auto"
    )
    print(f"   模型加载后内存: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
    
    # 2. 应用LoRA
    print("2. 应用LoRA...")
    peft_model = get_peft_model(model, lora_config)
    print(f"   LoRA应用后内存: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
    
    return peft_model

peft_model = step_by_step_memory_check()
```

## 推荐执行顺序

```python
# 完整的优化方案
def optimized_training_pipeline():
    # 1. 清理内存
    torch.cuda.empty_cache()
    gc.collect()
    
    # 2. 使用小模型
    small_model_name = "Qwen/Qwen2.5-1.5B"  # 或 "Qwen/Qwen2.5-0.5B"
    print(f"使用模型: {small_model_name}")
    
    # 3. 重新加载
    tokenizer = AutoTokenizer.from_pretrained(small_model_name)
    model = AutoModelForTokenClassification.from_pretrained(
        small_model_name, 
        num_labels=len(label2id),
        id2label=id2label,
        label2id=label2id,
        torch_dtype=torch.float16,
        device_map="auto"
    )
    
    # 4. 检查内存
    print(f"模型加载后内存: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
    
    # 5. 应用LoRA
    peft_model = get_peft_model(model, lora_config)
    print(f"LoRA应用后内存: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
    
    return peft_model, tokenizer

# 执行优化流程
peft_model, tokenizer = optimized_training_pipeline()
```

## 关键建议

**强烈建议使用 1.5B 或 0.5B 模型**，原因：
- 7B模型在您的环境下训练会很困难
- 1.5B模型在NER任务上表现已经不错
- 内存占用更可控，训练速度更快

您的24GB GPU更适合训练1.5B-3B规模的模型，7B模型需要更多的优化和可能的多GPU配置。





---

## 错误2，step5 数据处理函数上面
```py
def process_func(batch_samples):
```

**这个写法也报错**, 待研究

```py
# step5 定义数据处理函数
def process_func_1(batch_samples):
  batch_sentence = [sample['sentence'] for sample in batch_samples]
  batch_labels = [sample['labels'] for sample in batch_samples]
  
  batch_inputs = tokenizer(
      batch_sentence,
      padding=True,
      truncation=True,
      max_length=512,
      return_tensors="pt",
      is_split_into_words=True
  )
  
  aligned_labels = []
  for i, labels in enumerate(batch_labels):
      word_ids = batch_inputs.word_ids(batch_index=i)
      token_labels = []
      
      for word_idx in word_ids:
          if word_idx is None:
              token_labels.append(-100)
          else:
              token_labels.append(label2id[labels[word_idx]])
      
      aligned_labels.append(token_labels)
  
  # batch_inputs['labels'] = torch.tensor(aligned_labels, dtype=torch.long)
  batch_inputs['labels'] = torch.tensor(aligned_labels, dtype=torch.long)
  # 注意看这一步，参考代码没有这一步操作，
  
  return {
    'input_ids': batch_inputs['input_ids'],
    'attention_mask': batch_inputs['attention_mask'], 
    'labels': batch_inputs['labels']
    # "labels": all_labels # 参考代码里直接用的是:  aligned_labels 参考代码里面的变量是: all_labels
  }
```


---

**这个写法也是报错的，只能先用丁师兄给的** `ner_qwen_lora.ipynb` 这个文件里面的写法

> 这个文件地址在: D:\ghh\Downloads\feishu\ner_qwen_lora.ipynb, 里面没用 `word_ids()`

```py
def process_func(batch_samples):
  batch_sentence = [sample['sentence'] for sample in batch_samples]
  batch_labels = [sample['labels'] for sample in batch_samples]
  
  batch_inputs = tokenizer(
    batch_sentence,
    padding=True,
    truncation=True,
    max_length=512,
    return_tensors="pt",
    is_split_into_words=True
  )
  
  # 标签对齐逻辑
  aligned_labels = []
  for i, (sentence, labels) in enumerate(zip(batch_sentence, batch_labels)):
      word_ids = batch_inputs.word_ids(batch_index=i)
      token_labels = []
      
      # 先创建字符级标签序列
      char_level_labels = ['O'] * len(sentence)
      for entity in labels:
          start, end, _, entity_type = entity
          # 设置BIO标签
          char_level_labels[start] = f'B-{entity_type}'
          for pos in range(start + 1, end + 1):
              if pos < len(char_level_labels):
                  char_level_labels[pos] = f'I-{entity_type}'
      
      # 现在将字符级标签对齐到token级
      previous_word_idx = None
      for word_idx in word_ids:
          if word_idx is None:
              token_labels.append(-100)
          elif word_idx != previous_word_idx:
              # 新单词的第一个token
              token_labels.append(label2id[char_level_labels[word_idx]])
          else:
              # 同一单词的后续subword tokens
              token_labels.append(-100)  # 或者 label2id[char_level_labels[word_idx]]
          previous_word_idx = word_idx
      
      aligned_labels.append(token_labels)
  
  batch_inputs['labels'] = torch.tensor(aligned_labels, dtype=torch.long)
  
  return batch_inputs
```


## 其他错误在：D:\ghh\model\blog\model-blog\docs\.vuepress\public\images\fine-tuning\error

在这里，图片形式