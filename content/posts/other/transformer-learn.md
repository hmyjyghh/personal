```py
from transformers import AutoTokenizer, AutoModelForCausalLM, AutoModelForSeq2SeqLM, DataCollatorForSeq2Seq, Seq2SeqTrainingArguments, Seq2SeqTrainer

# 这些是transformers库中的一些常用类和函数，它们可以帮助你加载预训练模型、处理数据、训练模型等。下面是一些简单的示例代码，展示了如何使用这些类和函数：

加载预训练模型：

tokenizer = AutoTokenizer.from_pretrained("gpt2")

# 问题1： 我怎么知道什么模型该用哪个函数？ 不同NLP任务，用不同的模型，可以问deepseek
# 问题2: 为什么要给随机种子？ 是为了给GLM模型去做对比
# 问题3: 模型的评估，使用 BLEU  或者 Rouge
创建评估函数

from rouge_chinese import Rouge
rouge = Rouge()

def compute_metrics(eval_pred):
  predictions, labels = eval_pred
  # 解码， 数据不止一条，所以用batch_decode 批量解码
  decoded_preds = tokenizer.batch_decode(predictions, skip_special_tokens=True)
  # 对 labels 进行处理后，再解码
  labels = np.where(labels != -100, labels, tokenizer.pad_token_id)
  decoded_labels = tokenizer.batch_decode(labels, skip_special_tokens=True)

  # decoded_preds = [pred.strip() for pred in decoded_preds]
  # decoded_labels = [label.strip() for label in decoded_labels]
  decoded_preds = [" ".join(pred) for pred in decoded_preds]
  decoded_labels = [" ".join(label) for label in decoded_labels]

  # 计算ROUGE分数
  rouge_scores = rouge.get_scores(decoded_preds, decoded_labels, avg=True)
```

```py
# 首先加载预训练模型和tokenizer
  # 计算ROUGE分数
  rouge_scores = rouge.get_scores(decoded_preds, decoded_labels, avg=True)
```

1. 先处理输入部分
2. 再处理输出部分  是那个labels
3. tokenizer.decode(tokenizer_ds["train"][0]["input_ids"])

```py
# 首尾加了标记的输出结果
tokenizer_ds = tokenizer("你好，我是GLM-130B，请问我有什么问题可以帮您解答？", return_tensors="pt")
tokenizer.decode(tokenizer_ds["train"][0]["input_ids"])
```

[实战视频](https://space.bilibili.com/21060026/lists/1357748?type=season)
- 看这里面的： 实战演练之文本摘要（T5） 这一章节
- 基于字来做 or 基于词来做
- 只要是：能从文本中生成另一段文本的，都可以用这种方式来做
- 比如文本摘要，机器翻译


## Dataset

```py
from datasets import Dataset

# 和

from torch.utils.data import Dataset

区别

# 和 torch.utils.data.Dataset 类似，但是这个类是专门为transformers库设计的，可以更方便地处理文本数据。
```


是的，你说得对。当你使用 `datasets` 库的 `load_from_disk` 函数时，目标目录（在你的例子中是 `./nlpcc`）**必须**包含由 `save_to_disk` 方法创建的那些特定文件，其中最重要的两个就是：

*   `dataset_info.json`
*   `state.json`


## 2. torch.utils.data.Dataset 需要配合`DataLoader` 使用