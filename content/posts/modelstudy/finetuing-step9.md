## 起因，我想要图中的效果

![trainer-train-loss-display](/assets/images/fine-tuning/loss-compute-metrics.png)

- 图中展示了具体的`实体类`名称的 F1指标


### 个人心得

1. 在训练前测试回调函数：
```py
# 测试回调函数
print("=== 测试回调函数 ===")
test_callback = F1MetricsCallback(trainer)
test_metrics = {
  'eval_macro_f1': 0.75,
  'eval_中医治疗': 0.82,
  'eval_中药': 0.91,
  'eval_方剂': 0.78
}

# 模拟日志记录
class MockState:
    def __init__(self):
        self.global_step = 100

class MockArgs:
    def __init__(self):
        self.eval_steps = 50

test_state = MockState()
test_args = MockArgs()
test_logs = {}

test_callback.on_log(test_args, test_state, None, test_logs)
print("测试日志:", test_logs)
```
2. 在训练前，局部训练小范围数据

```py
# 处理少量数据验证
small_train = train_ds.select(range(100))
processed = small_train.map(process_func_precise, batched=True, remove_columns=small_train.column_names)

# 检查实体标签是否正确分配
entity_count = 0
for i in range(3):
    sample = processed[i]
    labels = sample["labels"]
    entity_labels = [l for l in labels if l != label2id["O"] and l != -100]
    entity_count += len(entity_labels)
    print(f"样本 {i}: {len(entity_labels)} 个实体标签")

print(f"总实体标签数: {entity_count}")
```

3. 在训练前添加验证集检查

- 保证测试集不为 None
```py
print("=== 验证集检查 ===")
print(f"验证集样本数: {len(val_dataset)}")
print(f"验证集是否为空: {len(val_dataset) == 0}")

# 手动运行一次评估测试
print("\n=== 手动评估测试 ===")
try:
    eval_results = trainer.evaluate()
    print("评估成功！结果:")
    print(eval_results)
except Exception as e:
    print(f"评估失败: {e}")

# 检查compute_metrics函数
print("\n=== compute_metrics函数测试 ===")
sample_logits = np.random.randn(10, len(val_dataset[0]['input_ids']), num_labels)
sample_labels = [val_dataset[0]['labels']] * 10
try:
    metrics = compute_metrics((sample_logits, sample_labels))
    print("compute_metrics函数正常")
    print("返回的指标:", list(metrics.keys()))
except Exception as e:
    print(f"compute_metrics函数错误: {e}")
```
4. 在数据处理后添加调试

```py
# 在数据处理后添加调试
def debug_sample_data():
    print("=== 数据样本调试 ===")
    sample_idx = 0
    sample = train_dataset[sample_idx]
    
    print(f"原始句子: {train_ds[sample_idx]['sentence']}")
    print(f"原始标签: {train_ds[sample_idx]['labels']}")
    print(f"Tokenized长度: {len(sample['input_ids'])}")
    print(f"标签长度: {len(sample['labels'])}")
    
    # 解码查看
    tokens = tokenizer.convert_ids_to_tokens(sample['input_ids'])
    label_names = [id2label.get(l, "UNK") for l in sample['labels']]
    
    print("\nToken和标签对齐:")
    for i, (token, label) in enumerate(zip(tokens, label_names)):
        if label != "O":  # 只显示非O的标签
            print(f"  {i:3d} | {token:10s} | {label:15s}")
    
    # 统计标签分布
    label_counts = {}
    for label in sample['labels']:
        label_name = id2label.get(label, "UNK")
        label_counts[label_name] = label_counts.get(label_name, 0) + 1
    
    print(f"\n标签分布: {label_counts}")

# 在训练前调用
debug_sample_data()
```
5. 在训练前，清理GPU内存
```py
import torch
import gc

# 清理GPU内存
torch.cuda.empty_cache()
gc.collect()

# 检查当前GPU内存使用情况
print(f"GPU内存使用: {torch.cuda.memory_allocated()/1024**3:.2f} GB")
print(f"GPU内存保留: {torch.cuda.memory_reserved()/1024**3:.2f} GB")
```
6. 在训练前，添加数据验证函数
```py
def debug_entity_mapping():
    """调试实体到token的映射"""
    print("=== 实体映射调试 ===\\n")
    
    # 测试几个样本句子
    test_samples = [
        ("现头昏口苦", [[3, 4, "口苦", "临床表现"]]),
        ("患者头痛发热", [[2, 3, "头痛", "临床表现"], [4, 5, "发热", "临床表现"]]),
        ("使用黄芪治疗", [[2, 3, "黄芪", "中药"]])
    ]
    
    for sent, entities in test_samples:
        print(f"句子: '{sent}'")
        print(f"实体: {entities}")
        
        # 获取tokenization结果
        encoding = tokenizer(sent, return_offsets_mapping=True, add_special_tokens=True)
        tokens = tokenizer.convert_ids_to_tokens(encoding["input_ids"])
        offsets = encoding["offset_mapping"]
        
        print("Token化结果:")
        for i, (token, offset) in enumerate(zip(tokens, offsets)):
            print(f"  {i:2d}: '{token:10}' -> 字符位置 {offset}")
        
        # 模拟标签分配
        labels = [label2id["O"]] * len(tokens)
        for char_start, char_end, entity_text, entity_type in entities:
            entity_tokens = []
            for token_idx, (token_start, token_end) in enumerate(offsets):
                if token_start == token_end:
                    continue
                if (token_start <= char_start < token_end) or (token_start < char_end <= token_end):
                    entity_tokens.append(token_idx)
            
            print(f"实体 '{entity_text}'(位置{char_start}-{char_end}) -> tokens: {entity_tokens}")
            
            if entity_tokens:
                labels[entity_tokens[0]] = label2id[f"B-{entity_type}"]
                for token_idx in entity_tokens[1:]:
                    labels[token_idx] = label2id[f"I-{entity_type}"]
        
        print("最终标签:")
        for i, (token, label) in enumerate(zip(tokens, labels)):
            label_name = id2label.get(label, "O")
            if label_name != "O":
                print(f"  {i:2d}: '{token:10}' -> {label_name}")
        print()

# 运行调试
debug_entity_mapping()
```



2. 在训练前，
```py
```
2. 在训练前，














--------



```py
# step8 创建评估函数
def compute_metrics(eval_preds):
  """
  计算评估指标
  """
  preds, labels = eval_preds
  preds = np.argmax(preds, axis=-1)

  # 移除填充部分
  true_labels = [[l for l in label if l != -100] for label in labels]
  true_preds = [
      [p for (p, l) in zip(pred, label) if l != -100]
      for (pred, label) in zip(preds, labels)
  ]

  # 将ID转换回标签
  true_labels = [tokenizer.decode(l, skip_special_tokens=True) for l in true_labels]
  true_preds = [tokenizer.decode(p, skip_special_tokens=True) for p in true_preds]

  # 计算准确率
  accuracy = sum(p == l for p, l in zip(true_preds, true_labels)) / len(true_labels)
  return {"accuracy": accuracy}
```


## 评估函数分析

```py
# compute_metrics函数的输入格式
def compute_metrics(eval_preds):
    """
    eval_preds的结构:
    - eval_preds[0]: logits, 形状 (batch_size, sequence_length, num_labels)
    - eval_preds[1]: labels, 形状 (batch_size, sequence_length)
    """
    logits, labels = eval_preds
    
    # 必须返回字典
    return {
        "macro_f1": 0.85,
        "临床表现_f1": 0.90,
        "中医治疗_f1": 0.80,
        # ... 其他指标
    }

# Trainer会自动在指标名称前加上"eval_"前缀
# 所以返回的字典中的键会变成:
# eval_macro_f1, eval_临床表现_f1, eval_中医治疗_f1, etc.
```
- 在 Hugging Face Transformers 的 Trainer 中，评估函数的执行顺序和机制如下：

总结来说，评估函数的执行顺序是：
1. **触发评估**（根据evaluation_strategy）
2. **模型前向传播**获取logits
3. **调用compute_metrics**处理预测结果
4. **计算各实体类型指标**
5. **返回并记录指标**
6. **在训练日志中显示**（按返回字典的顺序）




## 检验compute_metrics 是否被调用

```py
def compute_metrics(eval_preds):
    print("=== compute_metrics被调用了 ===")
    logits, labels = eval_preds
    # ... 您的评估逻辑
    return {"macro_f1": 0.85}

trainer = Trainer(
    model=model,
    args=args,
    train_dataset=train_dataset,
    eval_dataset=eval_dataset,
    compute_metrics=compute_metrics,
)

# 训练时您会在控制台看到 "=== compute_metrics被调用了 ==="
trainer.train()
```


```py
args = TrainingArguments(
    output_dir="./output/Qwen2-NER",
    per_device_train_batch_size=4,
    per_device_eval_batch_size=4,
    gradient_accumulation_steps=4,
    logging_steps=10,
    num_train_epochs=2,
    save_steps=100,
    learning_rate=1e-4,
    save_on_each_node=True,
    gradient_checkpointing=True,
    report_to="none",  # 这个不影响评估
    
    # 添加这些参数才能启用评估：
    evaluation_strategy="steps",      # 或者 "epoch"
    eval_steps=50,                    # 每50步评估一次
    load_best_model_at_end=True,      # 训练结束时加载最佳模型
    metric_for_best_model="eval_loss", # 用于选择最佳模型的指标
)
```


```py
# 启用评估的完整配置
args = TrainingArguments(
    output_dir="./output/Qwen2-NER",
    # 批次大小相关
    per_device_train_batch_size=4,
    per_device_eval_batch_size=4,
    gradient_accumulation_steps=4,
    
    # 评估相关
    evaluation_strategy="steps",      # 关键：启用评估
    eval_steps=50,                    # 每50步评估一次
    eval_accumulation_steps=1,
    
    # 日志和保存
    logging_steps=10,
    save_steps=100,
    save_total_limit=3,
    
    # 训练参数
    num_train_epochs=2,
    learning_rate=1e-4,
    weight_decay=0.01,
    
    # 优化设置
    gradient_checkpointing=True,
    save_on_each_node=True,
    
    # 仅禁用第三方日志（不影响评估）
    report_to="none",
    
    # 模型选择
    load_best_model_at_end=True,
    metric_for_best_model="eval_macro_f1",  # 使用您的评估指标
    greater_is_better=True,
)
```

```py
# 旧版本 (Transformers < 4.21.0)
training_args = TrainingArguments(
    evaluation_strategy="steps",  # 旧参数名
    eval_steps=100,
)

# 新版本 (Transformers >= 4.21.0)  
training_args = TrainingArguments(
    eval_strategy="steps",        # 新参数名
    eval_steps=100,
)
```



---

常用库：seqeval（支持 BIO/BIOES 标注格式，自动统计实体级 TP/FN/FP，输出召回率、精确率、F1）。

```py
from seqeval.metrics import recall_score

# 标注的实体标签序列（BIO格式，如B-临床表现、I-临床表现、O）
y_true = [["B-临床表现", "I-临床表现", "O", "B-临床表现", "I-临床表现"]]
# 模型预测的实体标签序列
y_pred = [["O", "O", "O", "B-临床表现", "I-临床表现"]]

# 计算整体召回率（average="micro"表示整体平均）
overall_recall = recall_score(y_true, y_pred, average="micro")
print(f"整体召回率：{overall_recall:.2f}")  # 输出：整体召回率：0.50（因仅识别1个实体，漏1个）

# 计算类型级召回率（average="weighted"按样本量加权，"macro"按类型数量平均）
type_wise_recall = recall_score(y_true, y_pred, average="weighted")
print(f"类型级召回率（加权）：{type_wise_recall:.2f}")
```

---

如果您仍然看到所有F1为0，建议添加这个诊断版本：

```py
# 诊断版本的评估函数
def compute_metrics_diagnostic(eval_preds):
    """诊断版本，帮助确定问题根源"""
    logits, labels = eval_preds
    
    print(f"\n=== 诊断信息 ===")
    print(f"logits形状: {logits.shape}")
    print(f"labels形状: {labels.shape}")
    
    # 检查前几个样本
    for i in range(min(3, len(labels))):
        non_padding = labels[i] != -100
        if non_padding.any():
            print(f"样本{i}: 非padding位置 {non_padding.sum()}/{len(labels[i])}")
            print(f"标签值: {np.unique(labels[i][non_padding])}")
    
    # 简单计算token级别的准确率
    predictions = np.argmax(logits, axis=-1)
    mask = labels != -100
    accuracy = (predictions == labels)[mask].mean()
    
    result = {"macro_f1": float(accuracy), "token_accuracy": float(accuracy)}
    for entity_type in categories:
        result[f"{entity_type}_f1"] = float(accuracy)
    
    print(f"Token级别准确率: {accuracy:.4f}")
    return result
```



