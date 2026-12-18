# 手撕Transformer 代码

## 参考文档：

- [Transformer 论文精读](https://github.com/Hoper-J/AI-Guide-and-Demos-zh_CN/blob/master/PaperNotes/Transformer%20%E8%AE%BA%E6%96%87%E7%B2%BE%E8%AF%BB.md)    

## 一. 注意力机制

- 关注的是：输入序列

### 1. 自注意力机制(Self Attention)
```py
import torch
import torch.nn as nn

# SelfAttention 类 (高层接口)
class SelfAttention(nn.Module):
    def __init__(self, embed_size):
        super(SelfAttention, self).__init__()
        # 关键在这里：它创建了一个通用的Attention模块
        self.attention = Attention(embed_size) 

    def forward(self, x, mask=None):
        # 它直接将整个输入x作为Q, K, V传给内部的attention模块
        # 在自注意力机制中，q, k, v 都来自同一输入序列
        # q = k = v = x
        out, attention_weights = self.attention(x, x, x, mask)
        return out, attention_weights
```

### 2. 交叉注意力机制
```py
import torch
import torch.nn as nn

class CrossAttention(nn.Module):
    def __init__(self, embed_size):
        super(CrossAttention, self).__init__()
        self.attention = Attention(embed_size)  # 使用通用 Attention 模块

    def forward(self, q, kv, mask=None):
        # 在交叉注意力机制中，q 和 k, v 不同
        # q 来自解码器，k 和 v 来自编码器（观察模型架构图）
        out, attention_weights = self.attention(q, kv, kv, mask)

        return out, attention_weights
```

### 3. 掩码注意力机制(Mask Attention)
```py

```

### 4. 多头注意力机制(Multi-Head Attention)

#### 4.1 实现1
```py
# 先从符合直觉的角度构造多头。

import torch
import torch.nn as nn
import torch.nn.functional as F

class MultiHeadAttention(nn.Module):
    def __init__(self, embed_size, num_heads):
        """
        多头注意力机制。（暂时使用更复杂的变量名来减少理解难度，在最后将统一映射到论文的表达）
        参数:
            embed_size: 输入序列的嵌入维度。
            num_heads: 注意力头的数量，对应于数学公式中的 h。
        """
        super(MultiHeadAttention, self).__init__()
        self.embed_size = embed_size
        self.num_heads = num_heads

        # 为每个头单独定义 Q, K, V 的线性层，输出维度同为 embed_size
        self.w_q = nn.ModuleList([nn.Linear(embed_size, embed_size) for _ in range(num_heads)])
        self.w_k = nn.ModuleList([nn.Linear(embed_size, embed_size) for _ in range(num_heads)])
        self.w_v = nn.ModuleList([nn.Linear(embed_size, embed_size) for _ in range(num_heads)])

        # 输出线性层，用于将多头拼接后的输出映射回 embed_size
        self.fc_out = nn.Linear(num_heads * embed_size, embed_size)

    def forward(self, q, k, v, mask=None):
        """
        前向传播函数。
        
        参数:
            q: 查询矩阵 (batch_size, seq_len_q, embed_size)
            k: 键矩阵 (batch_size, seq_len_k, embed_size)
            v: 值矩阵 (batch_size, seq_len_v, embed_size)
            mask: 掩码矩阵 (batch_size, seq_len_q, seq_len_k)

        返回:
            out: 注意力加权后的输出
            attention_weights: 注意力权重矩阵
        """
        batch_size = q.shape[0]
        multi_head_outputs = []

        # 对每个头分别计算 Q, K, V，并执行缩放点积注意力
        for i in range(self.num_heads):
            Q = self.w_q[i](q)  # (batch_size, seq_len_q, embed_size)
            K = self.w_k[i](k)  # (batch_size, seq_len_k, embed_size)
            V = self.w_v[i](v)  # (batch_size, seq_len_v, embed_size)

            # 缩放点积注意力
            scaled_attention, _ = scaled_dot_product_attention(Q, K, V, mask)
            multi_head_outputs.append(scaled_attention)

        # 将所有头的输出拼接起来
        concat_out = torch.cat(multi_head_outputs, dim=-1)  # (batch_size, seq_len_q, num_heads * embed_size)

        # 通过输出线性层
        out = self.fc_out(concat_out)  # (batch_size, seq_len_q, embed_size)

        return out
    

def scaled_dot_product_attention(Q, K, V, mask=None):
    
    # ...（使用之前的缩放点积注意力函数）
    
    return output, attention_weights
```

#### 4.2 实现2
```py
import torch
import torch.nn as nn
import torch.nn.functional as F

class MultiHeadAttention(nn.Module):
    def __init__(self, embed_size, num_heads):
        """
        多头注意力机制：每个头单独定义线性层。
        
        参数:
            embed_size: 输入序列的嵌入维度。
            num_heads: 注意力头的数量。
        """
        super(MultiHeadAttention, self).__init__()
        assert embed_size % num_heads == 0, "embed_size 必须能被 num_heads 整除。"

        self.embed_size = embed_size
        self.num_heads = num_heads
        self.head_dim = embed_size // num_heads  # 每个头的维度

        # 为每个头单独定义 Q, K, V 的线性层
        self.w_q = nn.ModuleList([nn.Linear(embed_size, self.head_dim) for _ in range(num_heads)])
        self.w_k = nn.ModuleList([nn.Linear(embed_size, self.head_dim) for _ in range(num_heads)])
        self.w_v = nn.ModuleList([nn.Linear(embed_size, self.head_dim) for _ in range(num_heads)])

        # 输出线性层，将多头拼接后的输出映射回 embed_size
        self.fc_out = nn.Linear(embed_size, embed_size)

    def forward(self, q, k, v, mask=None):
        batch_size = q.shape[0]
        multi_head_outputs = []

        # 针对每个头独立计算 Q, K, V，并执行缩放点积注意力
        for i in range(self.num_heads):
            Q = self.w_q[i](q)  # (batch_size, seq_len_q, head_dim)
            K = self.w_k[i](k)  # (batch_size, seq_len_k, head_dim)
            V = self.w_v[i](v)  # (batch_size, seq_len_v, head_dim)

            # 执行缩放点积注意力
            scaled_attention, _ = scaled_dot_product_attention(Q, K, V, mask)
            multi_head_outputs.append(scaled_attention)

        # 将所有头的输出拼接起来
        concat_out = torch.cat(multi_head_outputs, dim=-1)  # (batch_size, seq_len_q, embed_size)

        # 通过输出线性层
        out = self.fc_out(concat_out)  # (batch_size, seq_len_q, embed_size)

        return out

def scaled_dot_product_attention(Q, K, V, mask=None):
    ...（使用之前的缩放点积注意力函数，区别在于修改了注释里面的 shape）

    return output, attention_weights
```


#### 4.3 实现3
```py
import torch
import torch.nn as nn
import torch.nn.functional as F
import math

class MultiHeadAttention(nn.Module):
    def __init__(self, d_model, h):
        """
        多头注意力机制：每个头单独定义线性层。
        
        参数:
            d_model: 输入序列的嵌入维度。
            h: 注意力头的数量。
        """
        super(MultiHeadAttention, self).__init__()
        assert d_model % h == 0, "d_model 必须能被 h 整除。"

        self.d_model = d_model
        self.h = h

        # “共享”的 Q, K, V 线性层
        self.w_q = nn.Linear(d_model, d_model)
        self.w_k = nn.Linear(d_model, d_model)
        self.w_v = nn.Linear(d_model, d_model)

        # 输出线性层，将多头拼接后的输出映射回 d_model
        self.fc_out = nn.Linear(d_model, d_model)

    def forward(self, q, k, v, mask=None):
        batch_size = q.size(0)
        
        # 获取查询和键值的序列长度
        seq_len_q = q.size(1)
        seq_len_k = k.size(1)

        # 将线性变换后的“共享”矩阵拆分为多头，调整维度为 (batch_size, h, seq_len, d_k)
        # d_k 就是每个注意力头的维度
        Q = self.w_q(q).view(batch_size, seq_len_q, self.h, -1).transpose(1, 2)
        K = self.w_k(k).view(batch_size, seq_len_k, self.h, -1).transpose(1, 2)
        V = self.w_v(v).view(batch_size, seq_len_k, self.h, -1).transpose(1, 2)

        # 执行缩放点积注意力
        scaled_attention, _ = scaled_dot_product_attention(Q, K, V, mask)

        # 合并多头并还原为 (batch_size, seq_len_q, d_model)
        concat_out = scaled_attention.transpose(1, 2).contiguous().view(batch_size, -1, self.d_model)

        # 通过输出线性层
        out = self.fc_out(concat_out)  # (batch_size, seq_len_q, d_model)

        return out

def scaled_dot_product_attention(Q, K, V, mask=None):
    """
    缩放点积注意力计算。

    返回:
        output: 注意力加权后的输出矩阵
        attention_weights: 注意力权重矩阵
    """
    d_k = Q.size(-1)  # d_k  也就是embed_size
    
    # 计算点积并进行缩放
    scores = torch.matmul(Q, K.transpose(-2, -1)) / math.sqrt(d_k)

    # 如果提供了掩码矩阵，则将掩码对应位置的分数设为 -inf
    if mask is not None:
        scores = scores.masked_fill(mask == 0, float('-inf'))

    # 对缩放后的分数应用 Softmax 函数，得到注意力权重
    attention_weights = F.softmax(scores, dim=-1)

    # 加权求和，计算输出
    output = torch.matmul(attention_weights, V)
    
    return output, attention_weights
```
## 二. 位置编码

### 1. Positional Encoding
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


## 三.FFN

### 1. 前馈神经网络(Feed Forward Network)
```py

```

## Add & Norm

**Add & Norm (残差和标准化)代码实现**

### 1. Add & Norm
```py
# Add & Norm 是Transformer Block中的一个**标准操作步骤**。它明确地描述了**先执行残差连接，再执行层归一化**。

# Add & Norm = **残差连接 + 层归一化**

# 代码实现

class SublayerConnection(nn.Module):
    def __init__(self, feature_size, dropout=0.1, epsilon=1e-9):
        """
        子层连接，包括残差连接和层归一化，应用于 Transformer 的每个子层。

        参数:
            feature_size: 输入特征的维度大小，即归一化的特征维度。
            dropout: 残差连接中的 Dropout 概率。
            epsilon: 防止除零的小常数。
        """
        super(SublayerConnection, self).__init__()
        self.residual = ResidualConnection(dropout)  # 使用 ResidualConnection 进行残差连接
        self.norm = LayerNorm(feature_size, epsilon)  # 层归一化

    def forward(self, x, sublayer):
        # 将子层输出应用 dropout 后经过残差连接后再进行归一化，可见本文「呈现」部分
        return self.norm(self.residual(x, sublayer))

```

> 残差连接与层归一化：Pre-LN 与 Post-LN 的实现差异及对训练稳定性的影响。 

这个点，在 Transformer 中也有写，暂时不做重点看

## 四. 残差连接(Residual Connection)

## 五. 层归一化(Layer Normalization) LN

- Pre-LN: Pre-Layer Normalization   --->>> Pre-Norm
- Post-LN: Post-Layer Normalization   --->>> Post-Norm

这里的“Layer”指的是Transformer块（Transformer Block）中的子层（Sublayer），例如自注意力子层和前馈神经网络子层。

> 详细解释如下：
> Add & Norm  和  残差连接  和   层归一化的区别

它触及了Transformer架构中最精巧的设计之一。很多人会混淆这三者，但它们各司其职，共同协作。



### 1. 核心概念与区别（一句话总结）

*   **残差连接**：一条“高速公路”，用于**解决梯度消失问题**。
*   **层归一化**：一个“稳定器”，用于**稳定数据分布，加速训练**。
*   **Add & Norm**：一个**组合单元**，它 = **残差连接 + 层归一化**。它是Transformer架构中一个具体的**操作步骤**。

---

### 2. 逐一详解

#### a. 残差连接

*   **是什么**：一种将神经网络中某一层的输入**直接跳过一层或多层**，加到这些层的输出上的技术。公式为：`输出 = 输入 + 子层函数(输入)`。
*   **为什么**：
    *   **核心目的**：缓解深度神经网络中的**梯度消失/爆炸**问题。在反向传播时，梯度可以通过这条“高速公路”直接传回底层，而不必经过可能带来梯度衰减的复杂变换（如注意力计算、全连接层），使得训练非常深的网络成为可能。
    *   **额外好处**：一定程度上保留了原始输入信息，防止网络退化（即层数加深后性能不升反降）。

#### b. 层归一化

*   **是什么**：一种对**单个样本**在**特征维度**上进行标准化的技术。它会计算该样本所有特征的均值和方差，然后进行标准化（减去均值、除以方差），最后使用可学习的参数进行缩放和偏移。
    *   公式：`LN(x) = γ * (x - μ) / √(σ² + ε) + β`
*   **为什么**：
    *   **核心目的**：**稳定训练过程**。深度神经网络中，每层的输入分布会随着前一层参数更新而发生变化（Internal Covariate Shift）。LN通过对每个样本进行归一化，将其激活值强制转换为均值为0、方差为1的标准分布，从而减小了这种分布变化，允许使用更大的学习率，加速模型收敛。

#### c. Add & Norm

*   **是什么**：这不是一个独立的技术，而是Transformer Block中的一个**标准操作步骤**。它明确地描述了**先执行残差连接，再执行层归一化**。
    *   在**原始Transformer (Post-LN)** 中：`输出 = LayerNorm( 输入 + 子层(输入) )`
    *   在现代**Pre-LN**架构中：`输出 = 输入 + 子层( LayerNorm(输入) )` （注意，这里Add和Norm的顺序变了，但“Add & Norm”这个术语通常仍被用来指代这个组合单元）
*   **为什么**：
    *   **组合优势**：它将**残差连接**的梯度畅通优势和**层归一化**的训练稳定优势**结合**在了一起。两者相辅相成，缺一不可。没有LN，深层Transformer的训练可能不稳定；没有残差，梯度无法有效回传，深层网络无法训练。

---

### 3. 关系与类比

为了更好地理解，我们可以用一个**加工流水线**的类比：

*   **原始输入**：一块待加工的原材料。
*   **子层函数**：一个复杂的加工机器（比如“自注意力机器”或“前馈神经网络机器”）。
*   **残差连接**：一条**传送带**，将未加工的原材料**直接运到**加工机器的出口处。
*   **层归一化**：一个**标准化工具**，用来调整加工后产品的尺寸和形状，使其符合下一台机器要求的输入规格。
*   **Add & Norm**：整个**“混合与标准化”工位**。在这个工位上，工人（或机器人）执行两个动作：
    1.  **Add**：将传送带送来的原始原材料，与加工机器出来的半成品**混合**在一起。
    2.  **Norm**：立即使用标准化工具对这个**混合后的结果**进行标准化处理，然后送往下一个工位。

**为什么先Add再Norm（Post-LN）？**
因为标准化工具（Norm）需要处理的是**混合后的新数据**，确保它的分布是稳定的，再送给下一台机器。如果先Norm再Add，相当于先把原材料标准化，然后和机器加工的复杂输出混合，这个混合结果的分布可能依然不稳定，达不到Norm想要的效果。

**为什么现代架构用Pre-LN？**
因为实践发现，如果把标准化工具（Norm）放在加工机器**之前**，先对原材料进行预处理，再加工，然后再和原始原材料混合，这样整个流水线的运行（训练过程）会更加**稳定高效**，尤其对于超长的流水线（非常深的模型）。

---

### 4. 总结对比表

| 特性 | 残差连接 | 层归一化 | Add & Norm |
| :--- | :--- | :--- | :--- |
| **本质** | **一种连接方式/结构** | **一种标准化技术** | **一个具体的操作步骤** |
| **目的** | 解决梯度消失，便于训练深模型 | 稳定激活值分布，加速收敛 | **结合两者优势**，构建Transformer核心组件 |
| **操作** | `输入 + 输出` | `(x - μ) / σ` | `LayerNorm(输入 + 子层(输入))` |
| **关系** | Add & Norm 的 **一部分** | Add & Norm 的 **另一部分** | **= 残差连接 + 层归一化** |

**结论：**
“残差连接”和“层归一化”是两种可以独立存在的、基础性的**技术思想**。而“Add & Norm”是Transformer架构对这两种技术思想的**一种具体应用和实现方式**，它们被紧密地耦合在一起，共同保证了模型的深度和训练稳定性。



## 六. 重要点

在 Transformer 模型中，`嵌入层`（Embedding Layer） 是处理输入和输出数据的关键步骤，因为模型实际操作的是`张量`（tensor），而非`字符串`（string）。在将输入文本传递给模型之前，首先需要进行`分词`（tokenization），即将文本拆解为多个 `token`，随后这些 token 会被映射为对应的 `token ID`，**从而转换为模型可理解的数值形式**。此时，数据的形状为 `(seq_len,)`，其中 `seq_len` 表示输入序列的长度。