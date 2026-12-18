## logits 是什么？

在深度学习（尤其是自然语言处理的语言模型任务中），**logits** 是模型在最后一层输出的**原始未归一化的概率分数**。

以这段代码为例，当我们把分词后的输入 `inputs` 传入 `model` 后，模型会针对每个输入 token（分词后的基本单元），预测下一个可能出现的 token。`logits` 就是这些预测的**原始分数**，它还没有经过 softmax 函数的归一化处理（如果要得到概率，需要对 logits 做 softmax 操作，将其转换为 0 到 1 之间的概率分布）。

`logits.shape` 输出的是一个张量形状，比如假设这里是 `(batch_size, sequence_length, vocab_size)`，其中 `batch_size` 是批次大小（这里是 1），`sequence_length` 是输入序列的长度，`vocab_size` 是模型词汇表的大小（即模型能生成的不同 token 的总数）。这个形状反映了模型对每个位置的每个可能 token 都给出了一个原始分数。