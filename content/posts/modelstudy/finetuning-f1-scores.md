```py
# 第十步：详细的实体类别F1分数打印
def print_detailed_f1_scores(metrics):
  """打印每个实体类别的详细F1分数"""
  print("\n=== 各实体类别F1分数 ===")
  print("-" * 40)
  
  entity_f1_scores = {}
  for key, value in metrics.items():
    if key not in ['eval_loss', 'eval_macro_f1', 'eval_micro_f1', 'eval_runtime', 
                  'eval_samples_per_second', 'eval_steps_per_second', 'epoch']:
      if isinstance(value, (int, float)):
        entity_f1_scores[key] = value
  
  # 按F1分数排序
  sorted_scores = sorted(entity_f1_scores.items(), key=lambda x: x[1], reverse=True)
  
  for entity, f1 in sorted_scores:
    print(f"{entity:15}: {f1:.4f}")
  
  if 'eval_macro_f1' in metrics:
    print("-" * 40)
    print(f"{'宏平均F1':15}: {metrics['eval_macro_f1']:.4f}")
  if 'eval_micro_f1' in metrics:
    print(f"{'微平均F1':15}: {metrics['eval_micro_f1']:.4f}")

# 调用函数打印详细结果
print_detailed_f1_scores(final_metrics)
```



## 推理测试函数

```py
# 第十一步：推理测试函数
def predict_entities(text, model, tokenizer, data_processor):
  """使用训练好的模型进行实体识别预测"""
  # 分词
  tokens = list(text)
  
  # Tokenize
  inputs = tokenizer(
    tokens,
    return_tensors="pt",
    truncation=True,
    is_split_into_words=True,
    max_length=512
  )
  
  # 预测
  model.eval()
  with torch.no_grad():
    outputs = model(**inputs)
  
  predictions = torch.argmax(outputs.logits, dim=-1)[0].cpu().numpy()
  
  # 获取单词ID
  word_ids = inputs.word_ids()
  
  # 对齐预测结果
  aligned_predictions = []
  previous_word_idx = None
  
  for i, word_idx in enumerate(word_ids):
    if word_idx is not None and word_idx != previous_word_idx:
      aligned_predictions.append(data_processor.id2label[predictions[i]])
      previous_word_idx = word_idx
  
  # 提取实体
  entities = []
  current_entity = ""
  current_label = ""
  
  for token, label in zip(tokens, aligned_predictions):
    if label.startswith('B-'):
        if current_entity:
            entities.append((current_entity, current_label))
        current_entity = token
        current_label = label[2:]
    elif label.startswith('I-') and current_label == label[2:]:
        current_entity += token
    else:
        if current_entity:
            entities.append((current_entity, current_label))
            current_entity = ""
            current_label = ""
  
  if current_entity:
    entities.append((current_entity, current_label))
  
  return entities

# 测试推理
test_text = "患者出现口干舌燥，使用复方丁香开胃贴治疗功能性消化不良"
entities = predict_entities(test_text, model, tokenizer, data_processor)
print("预测结果:")
for entity, label in entities:
  print(f"实体: {entity}, 类别: {label}")
```



## 其他相关代码-备份
```py
# 定义实体类别映射（将B-和I-标签合并为实体类别）
def create_entity_categories_robust(id2label):
  """更健壮的实体类别映射生成函数"""
  entity_categories = {}
  
  # 首先收集所有B-标签
  b_labels = {}
  for label_id, label_name in id2label.items():
      if label_name.startswith('B-'):
          entity_type = label_name[2:]
          b_labels[entity_type] = label_name
  
  # 然后为每个B-标签查找对应的I-标签
  for entity_type, b_label in b_labels.items():
      i_label = f'I-{entity_type}'
      
      # 检查I-标签是否存在
      i_labels_found = []
      if i_label in id2label.values():
          i_labels_found.append(i_label)
      
      entity_categories[entity_type] = [b_label] + i_labels_found
  
  return entity_categories
```