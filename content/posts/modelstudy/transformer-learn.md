我来帮您分析图中的学习建议，并提供一个快速掌握Transformer核心组件的学习路径。

## 📊 Transformer 核心组件学习路线

### 1. **位置编码 (Positional Encoding)**
**学习重点：**
- Q: 为什么需要位置编码?

1. 在 Transformer 模型中，由于不是循环（RNN）结构，模型本身无法捕捉输入序列中元素的位置信息。回顾一下注意力机制的计算过程，**得分（score）**是通过查询向量（query）和键向量（key）之间的内积得到的，生成的注意力权重（attention weights）也只是基于这些内积结果，这个操作不会捕捉到位置信息。

2. 举个例子，把序列 `["A", "B", "C"] `改成 `["B", "A", "C"]`，得到的输出也会是原来的结果按同样顺序打乱后的形式，假设原输出为 `[Z_A, Z_B, Z_C]`，打乱后的输出将变为 `[Z_B, Z_A, Z_C]`。

3. 所以如果嵌入向量本身不包含位置信息，就意味着输入元素的顺序不会影响输出的权重计算，模型无法从中捕捉到序列的顺序信息，换句话说，只是输出的位置跟着对应变化，但对应的计算结果不会改变，可以用一句诗概括当前的现象：「天涯若比邻」。

> 为了解决这个问题，Transformer 引入了位置编码（Positional Encoding）：为每个位置生成一个向量，这个向量与对应的嵌入向量相加，从而在输入中嵌入位置信息。

**代码实现**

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





**快速上手代码：**
```python
import torch
import torch.nn as nn
import math

class PositionalEncoding(nn.Module):
  def __init__(self, d_model, max_len=5000):
    super().__init__()
    pe = torch.zeros(max_len, d_model)
    position = torch.arange(0, max_len, dtype=torch.float).unsqueeze(1)
    div_term = torch.exp(torch.arange(0, d_model, 2).float() * (-math.log(10000.0) / d_model))
    
    pe[:, 0::2] = torch.sin(position * div_term)
    pe[:, 1::2] = torch.cos(position * div_term)
    self.register_buffer('pe', pe.unsqueeze(0))
  
  def forward(self, x):
    return x + self.pe[:, :x.size(1)]
```

### 2. **多头注意力机制 (Multi-Head Attention)**
**学习重点：**
- Q, K, V 矩阵的含义和作用
- 缩放点积注意力公式
- 多头并行的原理

#### 2.1 理解多头注意力机制之前，要先理解：缩放点积注意力机制（Scaled Dot-Product Attention）

**学习重点：**
- Q, K, V 矩阵的含义和作用
- 缩放点积注意力公式
- 多头并行的原理

#### 2.1.1 缩放点积注意力机制（Scaled Dot-Product Attention）

- QK 相乘求点积
- 点积除以缩放系数
- 点积经过 softmax 归一化
- 再进行加权求和

> 代码实现
```py
import torch
import torch.nn.functional as F
import math

def scaled_dot_product_attention(Q, K, V, mask=None):
  """
  缩放点积注意力计算。
  
  参数:
    Q: 查询矩阵 (batch_size, seq_len_q, embed_size)
    K: 键矩阵 (batch_size, seq_len_k, embed_size)
    V: 值矩阵 (batch_size, seq_len_v, embed_size)
    mask: 掩码矩阵，用于屏蔽不应该关注的位置 (可选)

  返回:
    output: 注意力加权后的输出矩阵
    attention_weights: 注意力权重矩阵
  """
  embed_size = Q.size(-1)  # embed_size
  
  # 计算点积并进行缩放
  scores = torch.matmul(Q, K.transpose(-2, -1)) / math.sqrt(embed_size)

  # 如果提供了掩码矩阵，则将掩码对应位置的分数设为 -inf
  if mask is not None:
    scores = scores.masked_fill(mask == 0, float('-inf'))

  # 对缩放后的分数应用 Softmax 函数，得到注意力权重
  attention_weights = F.softmax(scores, dim=-1)

  # 加权求和，计算输出
  output = torch.matmul(attention_weights, V)
  
  return output, attention_weights
```
**解释**

1. **缩放点积计算**

  使用 `torch.matmul(Q, K.transpose(-2, -1))` 计算查询与键之间的点积相似度，然后结果除以 $\sqrt{d_k}$ 进行缩放。

2. **掩码处理（Masked Attention）**

  如果提供了掩码矩阵（`mask`），则将掩码为 0 的位置的分数设为 $-\infty$（-inf）。这样在 Softmax 归一化时，这些位置的概率会变为 0，不参与输出计算：

  ```python
  if mask is not None:
    scores = scores.masked_fill(mask == 0, float('-inf'))
  ```

  > Softmax 函数的数学定义为：
  > 
  > $`\text{Softmax}(x_i) = \frac{e^{x_i}}{\sum_j e^{x_j}}`$
  > 
  > 当某个分数为 $-\infty$ 时, $e^{-\infty} = 0$, 因此该位置的权重为 0。
   
3. **Softmax 归一化**

   Softmax 将缩放后的分数转换为概率分布（对行），表示每个查询向量与键向量之间的匹配程度：

   ```python
   attention_weights = F.softmax(scores, dim=-1)
   ```

4. **加权求和（Weighted Sum）**

   使用注意力权重对值矩阵 $V$ 进行加权求和，生成最终的输出：

   ```python
   output = torch.matmul(attention_weights, V)
   ```


#### 2.1.2 单头注意力机制（Single-Head Attention）

将输入序列（Inputs）通过线性变换生成**查询矩阵**（Query, $Q$）、**键矩阵**（Key, $K$）和**值矩阵**（Value, $V$），随后执行**缩放点积注意力**（Scaled Dot-Product Attention）。

是的，实际就这么简单，让我们直接查看处理的代码：

```python
class Attention(nn.Module):
  def __init__(self, embed_size):
    """
    单头注意力机制。
    
    参数:
      embed_size: 输入序列（Inputs）的嵌入（Input Embedding）维度，也是论文中所提到的d_model。
    """
    super(Attention, self).__init__()
    self.embed_size = embed_size

    # 定义线性层，用于生成查询、键和值矩阵
    self.w_q = nn.Linear(embed_size, embed_size)
    self.w_k = nn.Linear(embed_size, embed_size)
    self.w_v = nn.Linear(embed_size, embed_size)

  def forward(self, q, k, v, mask=None):
    """
    前向传播函数。
    
    参数:
      q: 查询矩阵 (batch_size, seq_len_q, embed_size)
      k: 键矩阵 (batch_size, seq_len_k, embed_size)
      v: 值矩阵 (batch_size, seq_len_v, embed_size)
      mask: 掩码矩阵，用于屏蔽不应关注的位置 (batch_size, seq_len_q, seq_len_k)

    返回:
      out: 注意力加权后的输出
      attention_weights: 注意力权重矩阵
    """
    # 将输入序列通过线性变换生成 Q, K, V
    Q = self.w_q(q)  # (batch_size, seq_len_q, embed_size)
    K = self.w_k(k)  # (batch_size, seq_len_k, embed_size)
    V = self.w_v(v)  # (batch_size, seq_len_v, embed_size)

    # 使用缩放点积注意力函数计算输出和权重
    out, attention_weights = scaled_dot_product_attention(Q, K, V, mask)

    return out, attention_weights
```


#### 2.1.3 掩码机制（Masked Attention）



#### 2.1.4 多头注意力机制（Multi-Head Attention）

多头注意力机制在 Transformer 中发挥着与卷积神经网络（CNN）中的**卷积核**（Kernel）类似的作用。CNN 使用多个不同的卷积核在空间域上捕捉不同的局部特征，而 Transformer 的多头注意力通过**多个头**（Head）并行地关注输入数据在不同维度上的依赖关系。

#### 数学表达

假设我们有 $h$ 个头，每个头拥有独立的线性变换矩阵 $W_i^Q, W_i^K, W_i^V$（分别作用于查询、键和值的映射），每个头的计算如下：

$$
\text{head}_i = \text{Attention}(Q W_i^Q, K W_i^K, V W_i^V)
$$

这些头的输出将沿最后一维拼接（**Concat**），并通过线性变换矩阵 $W^O$ 映射回原始嵌入维度（`embed_size`）：

$$
\text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \dots, \text{head}_h) W^O
$$

- **$h$**：注意力头的数量。
- **$W^O$**：拼接后所通过的线性变换矩阵，用于将多头的输出映射回原始维度。 

> 最终优化后的代码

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
      """
      前向传播函数。
      
      参数:
        q: 查询矩阵 (batch_size, seq_len_q, d_model)
        k: 键矩阵 (batch_size, seq_len_k, d_model)
        v: 值矩阵 (batch_size, seq_len_v, d_model)
        mask: 掩码矩阵 (batch_size, 1, seq_len_q, seq_len_k)

      返回:
        out: 注意力加权后的输出
        attention_weights: 注意力权重矩阵
      """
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
  
  参数:
    Q: 查询矩阵 (batch_size, num_heads, seq_len_q, d_k)
    K: 键矩阵 (batch_size, num_heads, seq_len_k, d_k)
    V: 值矩阵 (batch_size, num_heads, seq_len_v, d_v)
    mask: 掩码矩阵 (batch_size, 1, seq_len_q, seq_len_k) 或 (1, 1, seq_len_q, seq_len_k) 或 (batch_size, h, seq_len_q, seq_len_k)

  返回:
    output: 注意力加权后的输出矩阵
    attention_weights: 注意力权重矩阵
  """
  d_k = Q.size(-1)  # d_k
  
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

**核心代码实现：**
```python
class MultiHeadAttention(nn.Module):
  def __init__(self, d_model, num_heads):
    super().__init__()
    self.d_model = d_model
    self.num_heads = num_heads
    self.head_dim = d_model // num_heads
    
    self.wq = nn.Linear(d_model, d_model)
    self.wk = nn.Linear(d_model, d_model)
    self.wv = nn.Linear(d_model, d_model)
    self.wo = nn.Linear(d_model, d_model)
  
  def forward(self, q, k, v, mask=None):
    batch_size = q.size(0)
    
    # 线性变换并分头
    q = self.wq(q).view(batch_size, -1, self.num_heads, self.head_dim).transpose(1, 2)
    k = self.wk(k).view(batch_size, -1, self.num_heads, self.head_dim).transpose(1, 2)
    v = self.wv(v).view(batch_size, -1, self.num_heads, self.head_dim).transpose(1, 2)
    
    # 缩放点积注意力
    scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(self.head_dim)
    if mask is not None:
        scores = scores.masked_fill(mask == 0, -1e9)
    attention = torch.softmax(scores, dim=-1)
    
    # 输出拼接
    output = torch.matmul(attention, v)
    output = output.transpose(1, 2).contiguous().view(batch_size, -1, self.d_model)
    return self.wo(output)
```

### 3. **Add & Norm (残差连接和层归一化)**
**学习重点：**
- 残差连接解决梯度消失问题
- 层归一化 vs 批归一化
- Pre-Norm 和 Post-Norm 的区别

**代码实现：**
```python
class AddNorm(nn.Module):
  def __init__(self, d_model, dropout=0.1):
    super().__init__()
    self.norm = nn.LayerNorm(d_model)
    self.dropout = nn.Dropout(dropout)
  
  def forward(self, x, sublayer_output):
    # 残差连接 + dropout + 层归一化
    return self.norm(x + self.dropout(sublayer_output))
```

### 4. **前馈神经网络 (FFN)**
**学习重点：**
- 两个线性层 + 激活函数
- 中间层的维度扩展（通常4倍）
- ReLU vs GELU 激活函数

**代码实现：**
```python
class FeedForward(nn.Module):
  def __init__(self, d_model, d_ff=2048, dropout=0.1):
    super().__init__()
    self.linear1 = nn.Linear(d_model, d_ff)
    self.linear2 = nn.Linear(d_ff, d_model)
    self.dropout = nn.Dropout(dropout)
    self.activation = nn.GELU()
  
  def forward(self, x):
    return self.linear2(self.dropout(self.activation(self.linear1(x))))
```

> 残差连接（Residual Connection）和层归一化（Layer Normalization）

在 Transformer 架构中，**残差连接**（Residual Connection）与**层归一化**（LayerNorm）结合使用，统称为 **Add & Norm** 操作。

### Add（残差连接，Residual Connection）

> **ResNet**
> Deep Residual Learning for Image Recognition | [arXiv 1512.03385](https://arxiv.org/pdf/1512.03385)
>
> **简单，但有效。**

残差连接是一种跳跃连接（Skip Connection），它将层的输入直接加到输出上（观察架构图中的箭头），对应的公式如下：

$$
\text{Output} = \text{SubLayer}(x) + x
$$

这种连接方式有效缓解了**深层神经网络的梯度消失**问题。



















## 🚀 快速了解Transformer架构的方法

### 1. **先宏观后微观**
- **第1步**：理解Transformer的整体架构图（编码器-解码器结构）
- **第2步**：逐个攻破核心组件（位置编码，多头注意力机制，Add&Norm 和FFN这4部分 ）
- **第3步**：理解数据流动过程

### 2. **实践学习方法**
```python
# 建议的学习顺序：
1. 先实现一个完整的Transformer层
2. 单独测试每个组件（位置编码、注意力等）
3. 用小型数据集进行训练测试
4. 可视化注意力权重
```

### 3. **推荐学习资源**
- **视频**：Jay Alammar的"Illustrated Transformer"
- **代码**：Harvard的"Annotated Transformer"
- **论文**：原始论文"Attention Is All You Need"

### 4. **调试和可视化技巧**
```python
# 调试注意力权重
def visualize_attention(attention_weights, sentence):
  plt.figure(figsize=(10, 8))
  sns.heatmap(attention_weights[0].detach().numpy(), 
              xticklabels=sentence, 
              yticklabels=sentence)
  plt.show()

# 测试单个组件
def test_component():
  # 测试位置编码
  pe = PositionalEncoding(512)
  x = torch.randn(1, 10, 512)
  print("输入形状:", x.shape)
  print("输出形状:", pe(x).shape)
```

## 📝 学习计划建议

### 第1天：位置编码 + 自注意力机制
- 理解为什么需要位置信息
- 实现基础的注意力机制

### 第2天：多头注意力 + Add&Norm
- 实现多头并行
- 理解残差连接的作用

### 第3天：FFN + 整体架构
- 完成前馈网络
- 组装完整的Transformer层

### 第4天：实战训练
- 在小数据集上训练
- 可视化分析

这样的学习路径可以让你在4天内快速掌握Transformer的核心机制，然后你可以进一步学习BERT和GPT的变体。


## 完整可运行的Transformer组件代码

```python
import torch
import torch.nn as nn
import torch.nn.functional as F
import math
import numpy as np
import matplotlib.pyplot as plt
from typing import Optional

# 设置随机种子保证可复现
torch.manual_seed(42)

class PositionalEncoding(nn.Module):
    """位置编码实现"""
  def __init__(self, d_model: int, max_len: int = 5000):
    super().__init__()
    
    # 创建位置编码矩阵
    pe = torch.zeros(max_len, d_model)
    position = torch.arange(0, max_len, dtype=torch.float).unsqueeze(1)
    div_term = torch.exp(torch.arange(0, d_model, 2).float() * 
                        (-math.log(10000.0) / d_model))
    
    # 正弦余弦交替编码
    pe[:, 0::2] = torch.sin(position * div_term)  # 偶数位置
    pe[:, 1::2] = torch.cos(position * div_term)  # 奇数位置
    
    # 注册为buffer（不参与训练）
    self.register_buffer('pe', pe.unsqueeze(0))
      
  def forward(self, x: torch.Tensor) -> torch.Tensor:
    """
    x: [batch_size, seq_len, d_model]
    """
    return x + self.pe[:, :x.size(1)]

class ScaledDotProductAttention(nn.Module):
    """缩放点积注意力"""
  def __init__(self, dropout: float = 0.1):
    super().__init__()
    self.dropout = nn.Dropout(dropout)
      
  def forward(self, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor, 
              mask: Optional[torch.Tensor] = None) -> torch.Tensor:
    """
    q, k, v: [batch_size, num_heads, seq_len, head_dim]
    mask: [batch_size, 1, seq_len, seq_len]
    """
    # 计算注意力分数
    attn_scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(k.size(-1))
    
    # 应用mask（如果有）
    if mask is not None:
        attn_scores = attn_scores.masked_fill(mask == 0, -1e9)
        
    # Softmax得到注意力权重
    attn_weights = F.softmax(attn_scores, dim=-1)
    attn_weights = self.dropout(attn_weights)
    
    # 加权求和
    output = torch.matmul(attn_weights, v)
    return output, attn_weights

class MultiHeadAttention(nn.Module):
  """多头注意力机制"""
  def __init__(self, d_model: int, num_heads: int, dropout: float = 0.1):
    super().__init__()
    assert d_model % num_heads == 0, "d_model必须能被num_heads整除"
    
    self.d_model = d_model
    self.num_heads = num_heads
    self.head_dim = d_model // num_heads
    
    # 线性变换层
    self.w_q = nn.Linear(d_model, d_model)
    self.w_k = nn.Linear(d_model, d_model)
    self.w_v = nn.Linear(d_model, d_model)
    self.w_o = nn.Linear(d_model, d_model)
    
    self.attention = ScaledDotProductAttention(dropout)
    self.dropout = nn.Dropout(dropout)
      
  def forward(self, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor, 
              mask: Optional[torch.Tensor] = None) -> torch.Tensor:
    """
    q, k, v: [batch_size, seq_len, d_model]
    """
    batch_size = q.size(0)
    
    # 线性变换并分头
    Q = self.w_q(q).view(batch_size, -1, self.num_heads, self.head_dim).transpose(1, 2)
    K = self.w_k(k).view(batch_size, -1, self.num_heads, self.head_dim).transpose(1, 2)
    V = self.w_v(v).view(batch_size, -1, self.num_heads, self.head_dim).transpose(1, 2)
    
    # 计算注意力
    attn_output, attn_weights = self.attention(Q, K, V, mask)
    
    # 拼接多头输出
    attn_output = attn_output.transpose(1, 2).contiguous().view(
        batch_size, -1, self.d_model)
    
    # 输出线性变换
    output = self.w_o(attn_output)
    return output, attn_weights

class FeedForward(nn.Module):
  """前馈神经网络"""
  def __init__(self, d_model: int, d_ff: int = 2048, dropout: float = 0.1):
      super().__init__()
      self.linear1 = nn.Linear(d_model, d_ff)
      self.linear2 = nn.Linear(d_ff, d_model)
      self.dropout = nn.Dropout(dropout)
      self.activation = nn.GELU()  # 或者使用ReLU
      
  def forward(self, x: torch.Tensor) -> torch.Tensor:
      """
      x: [batch_size, seq_len, d_model]
      """
      return self.linear2(self.dropout(self.activation(self.linear1(x))))

class AddNorm(nn.Module):
  """残差连接和层归一化"""
  def __init__(self, d_model: int, dropout: float = 0.1):
      super().__init__()
      self.norm = nn.LayerNorm(d_model)
      self.dropout = nn.Dropout(dropout)
      
  def forward(self, x: torch.Tensor, sublayer_output: torch.Tensor) -> torch.Tensor:
      """
      x: 原始输入
      sublayer_output: 子层输出
      """
      return self.norm(x + self.dropout(sublayer_output))

class TransformerEncoderLayer(nn.Module):
  """Transformer编码器层"""
  def __init__(self, d_model: int, num_heads: int, d_ff: int = 2048, 
                dropout: float = 0.1):
      super().__init__()
      self.self_attn = MultiHeadAttention(d_model, num_heads, dropout)
      self.feed_forward = FeedForward(d_model, d_ff, dropout)
      self.add_norm1 = AddNorm(d_model, dropout)
      self.add_norm2 = AddNorm(d_model, dropout)
      
  def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor] = None):
      # 自注意力子层
      attn_output, attn_weights = self.self_attn(x, x, x, mask)
      x = self.add_norm1(x, attn_output)
      
      # 前馈网络子层
      ff_output = self.feed_forward(x)
      x = self.add_norm2(x, ff_output)
      
      return x, attn_weights

# 测试代码
def test_components():
  print("=== 测试Transformer核心组件 ===")
  
  # 参数设置
  batch_size, seq_len, d_model = 2, 10, 512
  num_heads = 8
  
  # 创建测试数据
  x = torch.randn(batch_size, seq_len, d_model)
  print(f"输入形状: {x.shape}")
  
  # 测试位置编码
  print("\n1. 测试位置编码:")
  pos_encoder = PositionalEncoding(d_model)
  x_pos = pos_encoder(x)
  print(f"位置编码后形状: {x_pos.shape}")
  
  # 测试多头注意力
  print("\n2. 测试多头注意力:")
  mha = MultiHeadAttention(d_model, num_heads)
  attn_output, attn_weights = mha(x_pos, x_pos, x_pos)
  print(f"注意力输出形状: {attn_output.shape}")
  print(f"注意力权重形状: {attn_weights.shape}")
  
  # 测试FFN
  print("\n3. 测试前馈网络:")
  ffn = FeedForward(d_model)
  ffn_output = ffn(attn_output)
  print(f"FFN输出形状: {ffn_output.shape}")
  
  # 测试Add&Norm
  print("\n4. 测试Add&Norm:")
  add_norm = AddNorm(d_model)
  norm_output = add_norm(x, ffn_output)
  print(f"Add&Norm输出形状: {norm_output.shape}")
  
  # 测试完整编码器层
  print("\n5. 测试完整编码器层:")
  encoder_layer = TransformerEncoderLayer(d_model, num_heads)
  encoder_output, attn_weights = encoder_layer(x)
  print(f"编码器输出形状: {encoder_output.shape}")
  print(f"编码器注意力权重形状: {attn_weights.shape}")

def visualize_attention():
  """可视化注意力权重"""
  d_model, num_heads = 64, 4
  seq_len = 8
  batch_size = 1
  
  # 创建测试数据
  x = torch.randn(batch_size, seq_len, d_model)
  
  # 创建多头注意力
  mha = MultiHeadAttention(d_model, num_heads)
  _, attn_weights = mha(x, x, x)
  
  # 可视化第一个头的注意力权重
  plt.figure(figsize=(10, 8))
  plt.imshow(attn_weights[0, 0].detach().numpy(), cmap='hot', interpolation='nearest')
  plt.colorbar()
  plt.title("多头注意力权重可视化 (第一个头)")
  plt.xlabel("Key位置")
  plt.ylabel("Query位置")
  plt.show()

if __name__ == "__main__":
  # 运行测试
  test_components()
  
  # 可视化注意力
  print("\n=== 可视化注意力权重 ===")
  visualize_attention()
  
  print("\n✅ 所有组件测试完成！")
```
