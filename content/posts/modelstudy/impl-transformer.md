# 手撕Transformer

## 1. Add & Norm (残差和标准化)

操作步骤：

- 残差连接：将输入直接与输出相加。
- 层归一化：对相加后的结果进行归一化。




## 1. 位置编码

### 1. 为什么需要位置编码?

1. 在 Transformer 模型中，由于不是循环（RNN）结构，模型本身无法捕捉输入序列中元素的位置信息。回顾一下注意力机制的计算过程，**得分（score）**是通过查询向量（query）和键向量（key）之间的内积得到的，生成的注意力权重（attention weights）也只是基于这些内积结果，这个操作不会捕捉到位置信息。

2. 举个例子，把序列 `["A", "B", "C"] `改成 `["B", "A", "C"]`，得到的输出也会是原来的结果按同样顺序打乱后的形式，假设原输出为 `[Z_A, Z_B, Z_C]`，打乱后的输出将变为 `[Z_B, Z_A, Z_C]`。

3. 所以如果嵌入向量本身不包含位置信息，就意味着输入元素的顺序不会影响输出的权重计算，模型无法从中捕捉到序列的顺序信息，换句话说，只是输出的位置跟着对应变化，但对应的计算结果不会改变。

> 为了解决这个问题，Transformer 引入了位置编码（Positional Encoding）：为每个位置生成一个向量，这个向量与对应的嵌入向量相加，从而在输入中嵌入位置信息。

### 2. 位置编码的代码实现
```py
import torch
import torch.nn as nn
import math

class PositionalEncoding(nn.Module):
    def __init__(self, d_model, dropout=0.1, max_len=5000):
        """
        位置编码，为输入序列中的每个位置添加唯一的位置表示，以引入位置信息。

        参数:
            d_model: 嵌入维度，即每个位置的编码向量的维度。
            dropout: 位置编码后应用的 Dropout 概率。
            max_len: 位置编码的最大长度，适应不同长度的输入序列。
        """
        super(PositionalEncoding, self).__init__()
        self.dropout = nn.Dropout(p=dropout)  # 正如论文 5.4 节所提到的，需要将 Dropout 应用在 embedding 和 positional encoding 相加的时候
        
        # 创建位置编码矩阵，形状为 (max_len, d_model)
        pe = torch.zeros(max_len, d_model)
        position = torch.arange(0, max_len).unsqueeze(1)  # 位置索引 (max_len, 1)
        
        # 计算每个维度对应的频率
        div_term = torch.exp(
            torch.arange(0, d_model, 2) * (-math.log(10000.0) / d_model)
        )
        
        # 将位置和频率结合，计算 sin 和 cos
        pe[:, 0::2] = torch.sin(position * div_term)  # 偶数维度
        pe[:, 1::2] = torch.cos(position * div_term)  # 奇数维度
        
        # 增加一个维度，方便后续与输入相加，形状变为 (1, max_len, d_model)
        pe = pe.unsqueeze(0)
        
        # 将位置编码注册为模型的缓冲区，不作为参数更新
        self.register_buffer('pe', pe)
    
    def forward(self, x):
        """
        前向传播函数。

        参数:
            x: 输入序列的嵌入向量，形状为 (batch_size, seq_len, d_model)。

        返回:
            加入位置编码和 Dropout 后的嵌入向量，形状为 (batch_size, seq_len, d_model)。
        """
        # 取出与输入序列长度相同的部分位置编码，并与输入相加
        x = x + self.pe[:, :x.size(1), :]
        
        # 应用 dropout
        return self.dropout(x)
```



## 2. 多头注意力 Multi-Head Attention

### 1. 多头注意力的实现

### 2. 


## 3. 前馈神经网络 Feed Forward Network

前馈神经网络接收**来自注意力机制层的输出结果**，随后对该输出执行进一步的线性变换. 

- 通过这种方式，网络能够**深入挖掘并捕获更为复杂、抽象的特征**.

### 1. 前馈神经网络的实现

> 前馈神经网络的实现比较简单，具体可以参考 [Transformer 前馈神经网络](https://zhuanlan.zhihu.com/p/34871928)。

### 2. 前馈神经网络的作用

前馈神经网络的作用是对输入进行非线性变换，从而提取输入的特征。在 Transformer 模型中，前馈神经网络的作用是对每个位置的嵌入向量进行变换，从而提取位置信息。




> Transformer 已成为语言模型领域的奠基之作，大幅推动了自然语言处理（NLP，Natural Language Processing）的发展。

[Transfromer 论文精读](https://github.com/Hoper-J/AI-Guide-and-Demos-zh_CN/blob/master/PaperNotes/Transformer%20%E8%AE%BA%E6%96%87%E7%B2%BE%E8%AF%BB.md#rnn-%E7%9A%84%E9%80%92%E5%BD%92%E5%8E%9F%E7%90%86)



> Transformer 直接放弃 `RNN` 的递归结构，只使用注意力机制来编码和解码序列信息。这相当于，大家原本都端着碗（RNN）拿着筷子（Attention）吃饭，而 Transformer 直接把“碗”扔掉，表示只用筷子也能直接吃，而且吃得又快又好，还不用装饭。展示了一种全新的思路：Attention Is All You Need。

Transformer 的主要贡献如下：

- 取消递归结构，实现并行计算

- 通过采用自注意力机制（Self-Attention），Transformer 可以同时处理多个输入序列，极大提高了计算的并行度和训练速度。

- 引入位置编码（Positional Encoding）并结合 Attention 机制巧妙地捕捉位置信息

- 在不依赖 RNN 结构的情况下，通过位置编码为序列中的每个元素嵌入位置信息，从而使模型能够感知输入的顺序。


Transformer 的核心是多头注意力机制（Multi-Head Attention），它将输入序列的每个位置的嵌入向量映射到多个不同的空间表示，每个空间表示对应一个注意力头（Attention Head）。每个注意力头都有自己的查询向量（Query）、键向量（Key）和值向量（Value），通过计算查询向量与键向量的内积，得到注意力权重（Attention Weight），再将权重与值向量进行加权求和，得到注意力输出（Attention Output）。

多头注意力机制的作用是允许模型同时关注输入序列中的不同位置，从而提取更丰富的特征表示。

前馈神经网络的作用是对每个位置的嵌入向量进行变换，从而提取位置信息。

位置编码的作用是为每个位置添加唯一的位置表示，以引入位置信息。

通过将多头注意力机制、前馈神经网络和位置编码结合起来，Transformer 模型能够同时考虑输入序列的内容和位置信息，从而实现高效的序列建模。































































# 注意要看  速览疑问