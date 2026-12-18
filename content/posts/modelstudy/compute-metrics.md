## 基于词的 `f1 score`

```python
def compute_metrics(eval_preds):
  """计算基于词的F1分数 - 适配您的标签体系"""
  logits, labels = eval_preds
  predictions = np.argmax(logits, axis=-1)
  
  # 移除padding和特殊token的标签
  true_labels = []
  true_predictions = []
  
  for i in range(len(labels)):
    preds = []
    trues = []
    for j in range(len(labels[i])):
      if labels[i][j] != -100:  # 忽略的标签
        preds.append(id2label[predictions[i][j]])
        trues.append(id2label[labels[i][j]])
    
    true_predictions.append(preds)
    true_labels.append(trues)
  
  # 计算每个实体类别的F1分数
  report = classification_report(true_labels, true_predictions, output_dict=True, zero_division=0)
  
  # 定义实体类别映射（将B-和I-标签合并为实体类别）
  entity_categories = {
      '中医治则': ['B-中医治则', 'I-中医治则'],
      '中医治疗': ['B-中医治疗', 'I-中医治疗'],
      '中医证候': ['B-中医证候', 'I-中医证候'],
      '中医诊断': ['B-中医诊断', 'I-中医诊断'],
      '中药': ['B-中药', 'I-中药'],
      '临床表现': ['B-临床表现', 'I-临床表现'],
      '其他治疗': ['B-其他治疗', 'I-其他治疗'],
      '方剂': ['B-方剂', 'I-方剂'],
      '西医治疗': ['B-西医治疗', 'I-西医治疗'],
      '西医诊断': ['B-西医诊断', 'I-西医诊断']
  }
  
  # 提取每个实体类别的F1分数
  f1_scores = {}
  for category, labels_in_category in entity_categories.items():
      category_f1_scores = []
      
      for label in labels_in_category:
          if label in report:
              category_f1_scores.append(report[label]['f1-score'])
      
      if category_f1_scores:
          # 取该类别的平均F1分数
          f1_scores[category] = np.mean(category_f1_scores)
      else:
          f1_scores[category] = 0.0
  
  # 计算宏平均F1和微平均F1
  macro_f1 = report['macro avg']['f1-score']
  micro_f1 = f1_score(true_labels, true_predictions, zero_division=0)
  
  result = {
      'macro_f1': macro_f1,
      'micro_f1': micro_f1,
      **f1_scores
  }
  
  return result
```

```python
def print_detailed_f1_scores(metrics):
    """打印每个实体类别的详细F1分数"""
    print("\n" + "="*60)
    print("各实体类别F1分数详细报告")
    print("="*60)
    
    # 提取实体类别的F1分数（排除总体指标）
    entity_scores = {}
    for key, value in metrics.items():
        if key not in ['eval_loss', 'eval_macro_f1', 'eval_micro_f1', 'eval_runtime', 
                      'eval_samples_per_second', 'eval_steps_per_second', 'epoch']:
            entity_scores[key] = value
    
    # 按F1分数排序
    sorted_scores = sorted(entity_scores.items(), key=lambda x: x[1], reverse=True)
    
    for entity, f1 in sorted_scores:
        print(f"{entity:>10}: {f1:.4f}")
    
    print("-"*60)
    if 'eval_macro_f1' in metrics:
        print(f"{'宏平均F1':>10}: {metrics['eval_macro_f1']:.4f}")
    if 'eval_micro_f1' in metrics:
        print(f"{'微平均F1':>10}: {metrics['eval_micro_f1']:.4f}")
    print("="*60)
```

```python
# 在训练前定义您的标签映射（确保在compute_metrics函数中可访问）
id2label = {0: 'O', 1: 'B-中医治则', 2: 'I-中医治则', 3: 'B-中医治疗', 4: 'I-中医治疗', 
           5: 'B-中医证候', 6: 'I-中医证候', 7: 'B-中医诊断', 8: 'I-中医诊断', 
           9: 'B-中药', 10: 'I-中药', 11: 'B-临床表现', 12: 'I-临床表现', 
           13: 'B-其他治疗', 14: 'I-其他治疗', 15: 'B-方剂', 16: 'I-方剂', 
           17: 'B-西医治疗', 18: 'I-西医治疗', 19: 'B-西医诊断', 20: 'I-西医诊断'}

label2id = {'O': 0, 'B-中医治则': 1, 'I-中医治则': 2, 'B-中医治疗': 3, 'I-中医治疗': 4, 
           'B-中医证候': 5, 'I-中医证候': 6, 'B-中医诊断': 7, 'I-中医诊断': 8, 
           'B-中药': 9, 'I-中药': 10, 'B-临床表现': 11, 'I-临床表现': 12, 
           'B-其他治疗': 13, 'I-其他治疗': 14, 'B-方剂': 15, 'I-方剂': 16, 
           'B-西医治疗': 17, 'I-西医治疗': 18, 'B-西医诊断': 19, 'I-西医诊断': 20}
```

```python
# 创建Trainer时使用修正后的评估函数
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    tokenizer=tokenizer,
    data_collator=data_collator,
    compute_metrics=compute_metrics,  # 使用修正后的评估函数
)
```

```python
# 训练完成后，在评估时打印详细结果
final_metrics = trainer.evaluate()
print_detailed_f1_scores(final_metrics)
```

## 这个评估函数的特点：

1. **✅ 基于词的F1score**：使用seqeval库，它专门用于序列标注任务，计算的是实体级别的F1分数，不是单字级别的。

2. **✅ 每种实体类别的F1score**：
   - 将相关的B-标签和I-标签合并为实体类别
   - 例如：`B-中药`和`I-中药`合并为"中药"类别
   - 计算每个实体类别的平均F1分数

3. **✅ 完整的实体类别覆盖**：
   - 中医治则、中医治疗、中医证候、中医诊断
   - 中药、临床表现、其他治疗、方剂
   - 西医治疗、西医诊断

4. **✅ 清晰的输出格式**：通过`print_detailed_f1_scores`函数按分数排序打印所有实体类别的F1分数。

## 输出示例：
```
============================================================
各实体类别F1分数详细报告
============================================================
      中药: 0.8543
    方剂: 0.8121
临床表现: 0.7890
中医治疗: 0.7654
西医诊断: 0.7432
中医诊断: 0.7210
西医治疗: 0.6987
中医证候: 0.6543
其他治疗: 0.6210
中医治则: 0.5876
------------------------------------------------------------
  宏平均F1: 0.7246
  微平均F1: 0.7389
============================================================
```

这样就能完美满足您的要求：**基于词的F1score，并打印每一种实体类别的F1 score**。