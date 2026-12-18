## step5 数据处理函数

### 两种方案对比

```py
# step5 数据预处理函数
def process_func(examples):
  sents = examples["sentence"]
  lb_strs = examples["labels"]
  
  batch_inputs = tokenizer(sents, padding=False, truncation=True, max_length=512)
  
  all_labels = []
  for b_idx, (sent, lb_str) in enumerate(zip(sents, lb_strs)):
      lbs = json.loads(lb_str)
      # 使用offset_mapping获取准确的字符到token映射
      encoding = tokenizer(sent, return_offsets_mapping=True, add_special_tokens=True)
      input_ids = encoding["input_ids"]
      offset_mapping = encoding["offset_mapping"]
      
      n = len(input_ids)
      labels = [-100] * n
      
      # 为每个实体分配标签
      for char_start, char_end, _, tag in lbs:
          entity_tokens = []
          for token_idx, (token_start, token_end) in enumerate(offset_mapping):
              if token_start == token_end:  # 跳过特殊token
                  continue
              # 检查token是否在实体范围内
              if not (token_end <= char_start or token_start > char_end):
                  entity_tokens.append(token_idx)
          
          if not entity_tokens:
              continue
              
          # 分配B-I标签
          labels[entity_tokens[0]] = label2id[f"B-{tag}"]
          for token_idx in entity_tokens[1:]:
              labels[token_idx] = label2id[f"I-{tag}"]
      
      all_labels.append(labels)
  
  return {
    "input_ids": batch_inputs["input_ids"],
    "attention_mask": batch_inputs["attention_mask"],
    "labels": all_labels
  }
```


---


- 进阶版本

```py
def process_func(examples):
  sents = examples["sentence"]
  lb_strs = examples["labels"]
  
  # 一次性获取offset_mapping
  batch_encodings = tokenizer(
      sents, 
      padding=False, 
      truncation=True, 
      max_length=512,
      return_offsets_mapping=True  # 关键参数
  )
  
  all_labels = []
  for i, (sent, lb_str) in enumerate(zip(sents, lb_strs)):
      lbs = json.loads(lb_str)
      input_ids = batch_encodings["input_ids"][i]
      offset_mapping = batch_encodings["offset_mapping"][i]
      
      n = len(input_ids)
      labels = [-100] * n
      
      for char_start, char_end, _, tag in lbs:
          entity_tokens = []
          for token_idx, (token_start, token_end) in enumerate(offset_mapping):
              # 跳过特殊token (CLS, SEP, PAD等)
              if token_start == token_end:
                  continue
              # 检查token是否与实体有重叠
              if token_start < char_end and token_end > char_start:
                  entity_tokens.append(token_idx)
          
          if not entity_tokens:
              continue
              
          # 分配B-I标签
          labels[entity_tokens[0]] = label2id[f"B-{tag}"]
          for token_idx in entity_tokens[1:]:
              labels[token_idx] = label2id[f"I-{tag}"]
      
      all_labels.append(labels)
  
  # 移除offset_mapping，因为训练时不需要
  batch_encodings.pop("offset_mapping")
  batch_encodings["labels"] = all_labels
  
  return batch_encodings
```



### 第3种版本

```py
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
```












----------------

=== 增强数据验证 ===

--- 样本 0 ---
文本长度: 5
标签长度: 5
文本: 现头昏口苦
实体标签分布: {'B-临床表现': 1, 'I-临床表现': 1}
总标签数: 5, 实体标签数: 2
前20个token的标签:
  Token 0: '现' -> O
  Token 1: '头' -> O
  Token 2: '昏' -> O
  Token 3: '口' -> B-临床表现
  Token 4: '苦' -> I-临床表现

--- 样本 1 ---
文本长度: 27
标签长度: 27
文本: 目的观察复方丁香开胃贴外敷神阙穴治疗慢性心功能不全伴功能性消化不良的临床疗效
实体标签分布: {'B-中医治疗': 1, 'I-中医治疗': 6, 'B-西医诊断': 1, 'I-西医诊断': 7}
总标签数: 27, 实体标签数: 15
前20个token的标签:
  Token 0: '目的' -> O
  Token 1: '观察' -> O
  Token 2: '复' -> B-中医治疗
  Token 3: '方' -> I-中医治疗
  Token 4: '丁' -> I-中医治疗
  Token 5: '香' -> I-中医治疗
  Token 6: '开' -> I-中医治疗
  Token 7: '胃' -> I-中医治疗
  Token 8: '贴' -> I-中医治疗
  Token 9: '外' -> O
  Token 10: '敷' -> O
  Token 11: '神' -> O
  Token 12: '阙' -> O
  Token 13: '穴' -> O
  Token 14: '治疗' -> O
  Token 15: '慢性' -> O
  Token 16: '心' -> B-西医诊断
  Token 17: '功能' -> I-西医诊断
  Token 18: '不' -> I-西医诊断
  Token 19: '全' -> I-西医诊断

--- 样本 2 ---
文本长度: 11
标签长度: 11
文本: 舒肝和胃消痞汤；功能性消化不良
实体标签分布: {'B-西医诊断': 1, 'I-西医诊断': 2}
总标签数: 11, 实体标签数: 3
前20个token的标签:
  Token 0: '舒' -> O
  Token 1: '肝' -> O
  Token 2: '和' -> O
  Token 3: '胃' -> O
  Token 4: '消' -> O
  Token 5: '痞' -> O
  Token 6: '汤' -> O
  Token 7: '；' -> O
  Token 8: '功能性' -> B-西医诊断
  Token 9: '消化' -> I-西医诊断
  Token 10: '不良' -> I-西医诊断





  -----------------
  def compute_metrics(eval_preds):
    logits, labels = eval_preds
    predictions = np.argmax(logits, axis=-1)
    
    true_labels = []
    true_predictions = []
    
    for i in range(len(labels)):
        preds = []
        trues = []
        for j in range(len(labels[i])):
            if labels[i][j] != -100:
                pred_label = id2label.get(predictions[i][j], "O")
                true_label = id2label.get(labels[i][j], "O")
                preds.append(pred_label)
                trues.append(true_label)
        
        true_predictions.append(preds)
        true_labels.append(trues)
    
    report = classification_report(true_labels, true_predictions, 
                                  output_dict=True, zero_division=0)
    
    # 关键：列名就是实体名称，没有后缀
    result = {
        'Macro F1': report['macro avg']['f1-score'],
    }
    
    # 为每个实体类别添加F1分数
    for entity_type in sorted(categories):
        b_label = f"B-{entity_type}"
        i_label = f"I-{entity_type}"
        
        # 计算实体级别的F1
        entity_f1s = []
        if b_label in report:
            entity_f1s.append(report[b_label]['f1-score'])
        if i_label in report:
            entity_f1s.append(report[i_label]['f1-score'])
        
        entity_f1 = np.mean(entity_f1s) if entity_f1s else 0.0
        
        # 关键：直接使用实体名称作为列名
        result[entity_type] = entity_f1
    
    return result



---------------------

`use_cache=True` is incompatible with gradient checkpointing. Setting `use_cache=False`.
/root/miniconda3/envs/tuning_env/lib/python3.10/site-packages/torch/utils/checkpoint.py:85: UserWarning: None of the inputs have requires_grad=True. Gradients will be None
  warnings.warn(







-----------------------------



result = {
    'eval_macro_f1': macro_f1,
    'eval_micro_f1': micro_f1,
    **{f'eval_{k}': v for k, v in f1_scores.items()}
}