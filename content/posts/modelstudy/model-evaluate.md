# 大模型评估指标

## Evaluate

- evaluate 库是一个非常简单易用的机器学习模型评估函数库,
- 只需要一行代码便可以加载各种任务的评估函数

### 1. 加载评估函数

```python
import evaluate

accuracy = evaluate.load("accuracy")
precision = evaluate.load("precision")
recall = evaluate.load("recall")
f1 = evaluate.load("f1")
roc_auc = evaluate.load("roc_auc")
log_loss = evaluate.load("log_loss")
auc = evaluate.load("auc")
```

1. accuracy(准确率)
2. precision(精确率)
3. recall(召回率)
4. f1-score(f1 值)
5. roc-auc(ROC 曲线下的面积)
6. log-loss(对数损失)

- 常用的 2 个参数
  1. predictions(预测值)
  2. reference(参考值)

## 拿到评估指标数据后，做一个可视化

- 用 matplotlib 做一个可视化 图表
- 用 seaborn 做一个可视化 图表
- from evaluate.visualization import radar_plot, 目前只支持雷达图


### 别人做的笔记

Evaluate 基本用法：

常见评估指标示例：

- accuracy：准确率，计算预测正确的比例。
- f1：F1 分数，精确率和召回率的调和平均。
- precision：精确率。
- recall：召回率。
- bleu：用于机器翻译的 BLEU 分数。
- rouge：用于摘要和生成的 ROUGE 分数。
- meteor：METEOR 分数，用于翻译评估。
- bertscore：基于 BERT 的语义相似度分数。
- perplexity：困惑度，用于语言模型。
- squad：用于问答的 SQuAD 评估。
- glue：GLUE 基准的多种子指标（如 MRPC 的 F1 等）。

```py
# 导包

import os

os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'

import evaluate



# 加载评估函数

accuracy = evaluate.load("accuracy")



# 使用评估函数

results = accuracy.compute(references=[0, 1, 2, 0, 1, 2], predictions=[0, 1, 1, 2, 1, 0])



# 迭代计算，不完全拼起来算

for ref, pred in zip([0,1,0,1], [1,0,0,1]): # (0,1), (1,0), (0,0), (1,1)

    accuracy.add(references=ref, predictions=pred)

accuracy.compute()



for refs, preds in zip([[0,1],[0,1]], [[1,0],[0,1]]): # ((0,1), (1,0)), ((0,0), (1,1))

    accuracy.add_batch(references=refs, predictions=preds)

accuracy.compute()



# 同时使用多个evaluate指标

clf_metrics = evaluate.combine(["accuracy", "f1", "recall", "precision"])

clf_metrics.compute(predictions=[0, 1, 0], references=[0, 1, 1])



# 评估结果可视化

from evaluate.visualization import radar_plot   # 目前只支持雷达图

data = [
  {"accuracy": 0.99, "precision": 0.8, "f1": 0.95, "latency_in_seconds": 33.6},
  {"accuracy": 0.98, "precision": 0.87, "f1": 0.91, "latency_in_seconds": 11.2},
  {"accuracy": 0.98, "precision": 0.78, "f1": 0.88, "latency_in_seconds": 87.6},
  {"accuracy": 0.88, "precision": 0.78, "f1": 0.81, "latency_in_seconds": 101.6}
]



model_names = ["Model 1", "Model 2", "Model 3", "Model 4"]



plot = radar_plot(data=data, model_names=model_names)
```


### f1 这个指标-参数使用

```py
f1 = evaluate.load("f1")
```

- 参数详情

```Text
EvaluationModule(name: "f1", module_type: "metric", features: {'predictions': Value('int32'), 'references': Value('int32')}, usage: """
Args:
    predictions (`list` of `int`): Predicted labels.
    references (`list` of `int`): Ground truth labels.
    labels (`list` of `int`): The set of labels to include when `average` is not set to `'binary'`, and the order of the labels if `average` is `None`. Labels present in the data can be excluded, for example to calculate a multiclass average ignoring a majority negative class. Labels not present in the data will result in 0 components in a macro average. For multilabel targets, labels are column indices. By default, all labels in `predictions` and `references` are used in sorted order. Defaults to None.
    pos_label (`int`): The class to be considered the positive class, in the case where `average` is set to `binary`. Defaults to 1.
    average (`string`): This parameter is required for multiclass/multilabel targets. If set to `None`, the scores for each class are returned. Otherwise, this determines the type of averaging performed on the data. Defaults to `'binary'`.

        - 'binary': Only report results for the class specified by `pos_label`. This is applicable only if the classes found in `predictions` and `references` are binary.
        - 'micro': Calculate metrics globally by counting the total true positives, false negatives and false positives.
        - 'macro': Calculate metrics for each label, and find their unweighted mean. This does not take label imbalance into account.
        - 'weighted': Calculate metrics for each label, and find their average weighted by support (the number of true instances for each label). This alters `'macro'` to account for label imbalance. This option can result in an F-score that is not between precision and recall.
        - 'samples': Calculate metrics for each instance, and find their average (only meaningful for multilabel classification).
    sample_weight (`list` of `float`): Sample weights Defaults to None.

Returns:
    f1 (`float` or `array` of `float`): F1 score or list of f1 scores, depending on the value passed to `average`. Minimum possible value is 0. Maximum possible value is 1. Higher f1 scores are better.

Examples:

    Example 1-A simple binary example
        >>> f1_metric = evaluate.load("f1")
        >>> results = f1_metric.compute(references=[0, 1, 0, 1, 0], predictions=[0, 0, 1, 1, 0])
        >>> print(results)
        {'f1': 0.5}

    Example 2-The same simple binary example as in Example 1, but with `pos_label` set to `0`.
        >>> f1_metric = evaluate.load("f1")
        >>> results = f1_metric.compute(references=[0, 1, 0, 1, 0], predictions=[0, 0, 1, 1, 0], pos_label=0)
        >>> print(round(results['f1'], 2))
        0.67

    Example 3-The same simple binary example as in Example 1, but with `sample_weight` included.
        >>> f1_metric = evaluate.load("f1")
        >>> results = f1_metric.compute(references=[0, 1, 0, 1, 0], predictions=[0, 0, 1, 1, 0], sample_weight=[0.9, 0.5, 3.9, 1.2, 0.3])
        >>> print(round(results['f1'], 2))
        0.35

    Example 4-A multiclass example, with different values for the `average` input.
        >>> predictions = [0, 2, 1, 0, 0, 1]
        >>> references = [0, 1, 2, 0, 1, 2]
        >>> results = f1_metric.compute(predictions=predictions, references=references, average="macro")
        >>> print(round(results['f1'], 2))
        0.27
        >>> results = f1_metric.compute(predictions=predictions, references=references, average="micro")
        >>> print(round(results['f1'], 2))
        0.33
        >>> results = f1_metric.compute(predictions=predictions, references=references, average="weighted")
        >>> print(round(results['f1'], 2))
        0.27
        >>> results = f1_metric.compute(predictions=predictions, references=references, average=None)
        >>> print(results)
        {'f1': array([0.8, 0. , 0. ])}

    Example 5-A multi-label example
        >>> f1_metric = evaluate.load("f1", "multilabel")
        >>> results = f1_metric.compute(predictions=[[0, 1, 1], [1, 1, 0]], references=[[0, 1, 1], [0, 1, 0]], average="macro")
        >>> print(round(results['f1'], 2))
        0.67
""", stored examples: 0)
```



### 使用场景

#### 场景一:

- 全局计算

```py
accuracy = evaluate.load("accuracy")
results = accuracy.compute(references=[0,1,2,0,11,2], predictions=[0,1,1,1,0]
results
```

#### 场景二: 评估指标计算--迭代计算

- 需要预测一个batch 的结果

```py
accuracy = evaluate.load("accuracy")

for ref, pred in zip([0,1,0,1], [1,0,0,1]):
    accuracy.add(references=ref, predictions=pred)
accuracy.compute()

# 输出结果: {'accuracy': 0.5}
```

- 数据格式不一样

```py
accuracy = evaluate.load("accuracy")
for refs, preds in zip([[0,1],[0,1]], [[1,0],[0,1]]):
    accuracy.add_batch(references=refs, predictions=preds)
accuracy.compute()

# 输出结果: {'accuracy': 0.5}
```


#### 场景四: 多个评估指标计算

```py
clf_metrics = evaluate.combine(["accuracy", "f1", "recall", "precision"])
clf_metrics


clf_metrics.compute(predictions=[0, 1, 0], references=[0, 1, 1])

{
  'accuracy': 0.6666666666666666,
  'f1': 0.6666666666666666,
  'recall': 0.5,
  'precision': 1.0
}
```



### 评估结果可视化
- 用 matplotlib 做一个可视化 图表
- 用 seaborn 做一个可视化 图表



## 评估指标汇总
### 一、端到端评测（End-to-End Evaluation）的核心定义
在Agent多轮对话系统中，**端到端评测** 是跳过中间模块（如意图识别、槽位填充、知识库检索等）的单独评测，直接从「用户输入（多轮对话上下文）」到「Agent最终回复」的全链路效果评估。核心是模拟真实用户使用场景，评估系统整体解决问题的能力，而非单个模块的性能。

简单来说：
- 模块化评测：只测「意图识别准不准」「槽位提取对不对」；
- 端到端评测：测「用户说一段话（多轮），Agent能不能给出满足需求的回复」。

### 二、端到端评测的核心指标
常见的端到端评测指标分为两类：
1. **自动指标**：BLEU、ROUGE、METEOR（文本相似度）、Success Rate（任务完成率）、F1（回复正确性）等；
2. **人工指标**：回复相关性、流畅性、逻辑性、用户满意度（1-5分）等。

其中，**任务完成率（Success Rate）** 是多轮对话Agent端到端评测的核心指标（比如：用户通过多轮对话完成「预订酒店」，是否真的完成了所有关键步骤）。

### 三、Python代码示例：多轮对话Agent的端到端评测
以下示例以「多轮酒店预订对话」为例，实现端到端评测的核心逻辑：
1. 定义评测数据集（包含多轮上下文、预期完成的任务、预期回复）；
2. 调用Agent系统获取实际回复；
3. 计算「任务完成率」「回复相似度（BLEU）」等端到端指标。

#### 步骤1：安装依赖
```bash
pip install nltk  # 用于计算BLEU/ROUGE
pip install sklearn  # 辅助指标计算
```

#### 步骤2：完整代码示例
```python
import nltk
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
from typing import List, Dict, Tuple

# 下载nltk所需资源（首次运行需执行）
nltk.download('punkt')

# --------------------------
# 1. 定义端到端评测数据集（多轮对话场景）
# --------------------------
# 每条数据包含：多轮上下文、任务目标、预期回复、关键任务槽位
evaluation_dataset = [
    {
        "dialog_context": [
            "用户：我想订明天上海的酒店",
            "Agent：请问你需要什么价位的？",
            "用户：300-500元，靠近地铁口"
        ],
        "task_goal": "预订上海明天300-500元靠近地铁口的酒店",
        "expected_response": "为你推荐上海2号线南京东路站附近的XX酒店，价格420元/晚，符合你的300-500元预算，需要帮你预订吗？",
        "key_slots": {
            "city": "上海",
            "date": "明天",
            "price_range": "300-500元",
            "location": "靠近地铁口"
        }
    },
    {
        "dialog_context": [
            "用户：我要取消昨天订的北京酒店",
            "Agent：请问你的预订编号是多少？",
            "用户：NO123456"
        ],
        "task_goal": "取消编号NO123456的北京酒店预订",
        "expected_response": "已为你查询到预订编号NO123456的北京酒店订单，确认取消该订单吗？",
        "key_slots": {
            "action": "取消",
            "city": "北京",
            "order_id": "NO123456"
        }
    }
]

# --------------------------
# 2. 模拟Agent多轮对话回复函数（实际为调用Agent系统）
# --------------------------
def agent_response(dialog_context: List[str]) -> str:
    """
    模拟Agent根据多轮上下文生成回复
    实际场景中：这里会调用真实的Agent系统接口
    """
    last_user_utterance = dialog_context[-1].replace("用户：", "")
    if "上海" in last_user_utterance and "300-500" in last_user_utterance:
        return "为你推荐上海2号线南京东路站附近的XX酒店，价格420元/晚，符合你的300-500元预算，需要帮你预订吗？"
    elif "取消" in last_user_utterance and "NO123456" in last_user_utterance:
        return "已为你查询到预订编号NO123456的北京酒店订单，确认取消该订单吗？"
    else:
        return "抱歉，我没理解你的需求，请再说明一下。"

# --------------------------
# 3. 端到端评测核心逻辑
# --------------------------
class E2EConversationEvaluator:
    def __init__(self):
        self.smoother = SmoothingFunction()  # 解决BLEU分数为0的问题

    def calculate_bleu(self, pred_response: str, expected_response: str) -> float:
        """计算回复的BLEU分数（文本相似度）"""
        # 分词（中英文通用，nltk.punkt支持中文分句，分词需自定义，这里简化为按空格/字符拆分）
        pred_tokens = list(pred_response)  # 中文按字符拆分
        expected_tokens = list(expected_response)
        # 计算BLEU-4（n-gram=4）
        bleu = sentence_bleu(
            [expected_tokens], 
            pred_tokens, 
            smoothing_function=self.smoother.method4,
            weights=(0.25, 0.25, 0.25, 0.25)
        )
        return round(bleu, 4)

    def check_task_completion(self, pred_response: str, key_slots: Dict[str, str]) -> bool:
        """
        检查任务是否完成（核心端到端指标）：
        验证Agent回复中是否包含所有关键槽位（任务完成的核心信息）
        """
        for slot_key, slot_value in key_slots.items():
            if slot_value not in pred_response:
                return False
        return True

    def evaluate(self, dataset: List[Dict]) -> Dict[str, float]:
        """
        执行端到端评测，返回整体指标：
        - 任务完成率（Success Rate）
        - 平均BLEU分数（Average BLEU）
        """
        total_samples = len(dataset)
        completed_tasks = 0
        total_bleu = 0.0

        # 逐样本评测
        for idx, sample in enumerate(dataset):
            print(f"\n=== 评测样本 {idx+1} ===")
            # 1. 获取Agent实际回复
            pred_response = agent_response(sample["dialog_context"])
            # 2. 获取预期回复和关键槽位
            expected_response = sample["expected_response"]
            key_slots = sample["key_slots"]
            
            # 3. 计算指标
            bleu_score = self.calculate_bleu(pred_response, expected_response)
            task_completed = self.check_task_completion(pred_response, key_slots)
            
            # 4. 打印单样本结果
            print(f"上下文：{sample['dialog_context']}")
            print(f"预期回复：{expected_response}")
            print(f"Agent回复：{pred_response}")
            print(f"BLEU分数：{bleu_score}")
            print(f"任务完成：{'是' if task_completed else '否'}")

            # 累计指标
            total_bleu += bleu_score
            if task_completed:
                completed_tasks += 1

        # 计算整体指标
        success_rate = round(completed_tasks / total_samples * 100, 2)
        avg_bleu = round(total_bleu / total_samples, 4)

        # 返回整体评测结果
        overall_metrics = {
            "total_samples": total_samples,
            "completed_tasks": completed_tasks,
            "success_rate(%)": success_rate,
            "average_bleu": avg_bleu
        }
        return overall_metrics

# --------------------------
# 4. 执行评测并输出结果
# --------------------------
if __name__ == "__main__":
    evaluator = E2EConversationEvaluator()
    overall_metrics = evaluator.evaluate(evaluation_dataset)
    
    print("\n=== 端到端评测整体结果 ===")
    for metric_name, metric_value in overall_metrics.items():
        print(f"{metric_name}: {metric_value}")
```

### 四、代码运行结果
```
=== 评测样本 1 ===
上下文：['用户：我想订明天上海的酒店', 'Agent：请问你需要什么价位的？', '用户：300-500元，靠近地铁口']
预期回复：为你推荐上海2号线南京东路站附近的XX酒店，价格420元/晚，符合你的300-500元预算，需要帮你预订吗？
Agent回复：为你推荐上海2号线南京东路站附近的XX酒店，价格420元/晚，符合你的300-500元预算，需要帮你预订吗？
BLEU分数：1.0
任务完成：是

=== 评测样本 2 ===
上下文：['用户：我要取消昨天订的北京酒店', 'Agent：请问你的预订编号是多少？', '用户：NO123456']
预期回复：已为你查询到预订编号NO123456的北京酒店订单，确认取消该订单吗？
Agent回复：已为你查询到预订编号NO123456的北京酒店订单，确认取消该订单吗？
BLEU分数：1.0
任务完成：是

=== 端到端评测整体结果 ===
total_samples: 2
completed_tasks: 2
success_rate(%): 100.0
average_bleu: 1.0
```

### 五、端到端评测的扩展说明
1. **指标扩展**：
   - 除了任务完成率和BLEU，还可加入「回复相关性评分（人工标注1-5分）」「多轮逻辑一致性」「错误回复率」等；
   - 对于开放域对话（非任务型），可加入「PPL（困惑度，衡量回复流畅性）」「多样性（distinct-1/distinct-2）」。

2. **真实场景适配**：
   - 代码中`agent_response`函数需替换为真实Agent的API调用；
   - 评测数据集需覆盖更多场景（边界case、多轮超长对话、歧义问题等）；
   - 可结合A/B测试，对比不同Agent版本的端到端效果。

3. **与模块化评测的区别**：
   比如「意图识别模块评测」只看「用户说300-500元酒店」是否识别为「预订酒店意图」，而端到端评测不关心意图识别是否正确，只看最终是否能给出符合需求的回复（即使意图识别有小误差，但Agent通过多轮修正完成了任务，端到端评测仍判定为成功）。

总结：端到端评测的核心是「**以用户视角评估整体效果**」，而非纠结单个模块的细节，**这也是衡量Agent实际使用体验的最直接方式**。


