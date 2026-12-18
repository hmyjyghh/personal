`numpy` 是 Python 科学计算的基石库，尤其在 NLP 和机器学习领域无处不在。它提供了高性能的多维数组对象和大量的数学函数库。

## 核心概念：ndarray

`numpy` 的核心是 `ndarray`（N-dimensional array）对象，这是一个快速、灵活的大数据容器。

### 1. 创建数组

```python
import numpy as np

# 从列表创建
arr1 = np.array([1, 2, 3, 4, 5])          # 一维数组
arr2 = np.array([[1, 2, 3], [4, 5, 6]])   # 二维数组

# 特殊数组创建
zeros = np.zeros((3, 4))          # 3x4的全0数组
ones = np.ones((2, 3))            # 2x3的全1数组  
empty = np.empty((2, 2))          # 2x2的未初始化数组
full = np.full((2, 2), 7)         # 2x2的全7数组

# 序列数组
range_arr = np.arange(0, 10, 2)   # [0, 2, 4, 6, 8]
lin_arr = np.linspace(0, 1, 5)    # [0.0, 0.25, 0.5, 0.75, 1.0]

# 随机数组
random_arr = np.random.rand(3, 3) # 3x3的[0,1)均匀分布
normal_arr = np.random.randn(3, 3) # 3x3的标准正态分布
```

### 2. 数组属性

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print("数组形状:", arr.shape)      # (2, 3)
print("数组维度:", arr.ndim)       # 2
print("元素总数:", arr.size)       # 6
print("数据类型:", arr.dtype)      # int64
```

### 3. 数组索引和切片

```python
arr = np.array([[1, 2, 3, 4], 
                [5, 6, 7, 8], 
                [9, 10, 11, 12]])

# 基本索引
print(arr[0, 1])      # 2
print(arr[1])         # [5, 6, 7, 8] - 第二行

# 切片
print(arr[:2, 1:3])   # [[2, 3], [6, 7]] - 前两行，第2-3列

# 布尔索引
mask = arr > 5
print(arr[mask])      # [6, 7, 8, 9, 10, 11, 12]

# 花式索引
print(arr[[0, 2], :]) # 第1和第3行
```

## 在 NLP 和机器学习中的关键应用

### 1. 词向量和嵌入表示

```python
# 假设我们有3个词的词向量，每个向量维度为4
word_embeddings = np.array([
    [0.1, 0.2, 0.3, 0.4],   # 词1的嵌入
    [0.5, 0.6, 0.7, 0.8],   # 词2的嵌入  
    [0.9, 1.0, 1.1, 1.2]    # 词3的嵌入
])

print("嵌入矩阵形状:", word_embeddings.shape)  # (3, 4)
```

### 2. 批量数据处理

```python
# 批量文本数据（batch_size=3, sequence_length=5）
batch_data = np.array([
    [1, 2, 3, 4, 5],    # 第一个样本
    [6, 7, 8, 9, 10],   # 第二个样本
    [11, 12, 13, 14, 15] # 第三个样本
])

# 批量操作 - 计算每个样本的平均值
batch_mean = np.mean(batch_data, axis=1)
print("批量平均值:", batch_mean)  # [3. 8. 13.]
```

### 3. 数学运算

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# 元素级运算
print("加法:", a + b)           # [5, 7, 9]
print("乘法:", a * b)           # [4, 10, 18] - 元素相乘
print("点积:", np.dot(a, b))    # 32 - 矩阵乘法

# 广播机制 - 不同形状数组的运算
print("广播加法:", a + 10)      # [11, 12, 13]
```

### 4. 矩阵运算

```python
# 神经网络中的线性变换: y = xW + b
x = np.random.randn(10, 5)    # 输入: 10个样本，每个样本5维特征
W = np.random.randn(5, 3)     # 权重矩阵: 5x3
b = np.random.randn(3)        # 偏置: 3维

y = np.dot(x, W) + b          # 输出: 10x3
print("线性变换结果形状:", y.shape)
```

### 5. 统计计算

```python
scores = np.array([0.8, 0.6, 0.9, 0.7, 0.5])

print("最大值:", np.max(scores))
print("最小值:", np.min(scores)) 
print("平均值:", np.mean(scores))
print("标准差:", np.std(scores))
print("求和:", np.sum(scores))
```

### 6. 形状操作

```python
# 改变数组形状 - 非常重要于调整数据格式以适应模型输入
arr = np.arange(12)
reshaped = arr.reshape(3, 4)  # 改为3x4矩阵
flattened = arr.flatten()     # 展平为一维

# 拼接数组
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6]])
concatenated = np.concatenate([a, b], axis=0)  # 沿行方向拼接
```

## 性能优势示例

```python
import time

# 传统Python列表 vs numpy数组性能对比
size = 1000000

# 列表操作
py_list1 = list(range(size))
py_list2 = list(range(size))
start = time.time()
result = [x + y for x, y in zip(py_list1, py_list2)]
py_time = time.time() - start

# numpy操作
np_arr1 = np.arange(size)
np_arr2 = np.arange(size)
start = time.time()
result = np_arr1 + np_arr2
np_time = time.time() - start

print(f"Python列表耗时: {py_time:.4f}秒")
print(f"NumPy数组耗时: {np_time:.4f}秒")
print(f"NumPy比Python快 {py_time/np_time:.1f}倍")
```

## 实际NLP应用案例

```python
# 情感分析中的特征处理
def preprocess_text_features(texts, max_length=50, embedding_dim=300):
    """
    将文本列表转换为模型输入格式
    """
    # 假设已有词向量映射
    embeddings = []
    for text in texts:
        # 将文本转换为词向量序列
        word_vectors = [get_word_vector(word) for word in text.split()[:max_length]]
        # 填充或截断到固定长度
        if len(word_vectors) < max_length:
            padding = [np.zeros(embedding_dim)] * (max_length - len(word_vectors))
            word_vectors.extend(padding)
        else:
            word_vectors = word_vectors[:max_length]
        embeddings.append(np.array(word_vectors))
    
    return np.array(embeddings)

# 使用示例
texts = ["I love this movie", "This is terrible"]
X = preprocess_text_features(texts)
print("输入数据形状:", X.shape)  # (2, 50, 300)
```

## 总结

`numpy` 在NLP和机器学习中的核心价值：

1. **高性能计算**：底层用C实现，比纯Python快几个数量级
2. **向量化操作**：避免循环，一次性处理整个数组
3. **广播机制**：智能处理不同形状数组的运算
4. **丰富的数学函数**：线性代数、统计、随机数生成等
5. **内存效率**：连续内存存储，支持大规模数据处理
6. **与其他库完美集成**：是pandas、scikit-learn、TensorFlow/PyTorch的基础

掌握 `numpy` 是进行高效数据科学和机器学习开发的必备技能！

## 更多资源

### 1. np.where

1. 基本用法：np.where(condition, [x, y])

```py
np.where(condition, x, y)
# condition：布尔数组或条件表达式
# x：当条件为 True 时选择的元素
# y：当条件为 False 时选择的元素
```

2. 示例:

```py
import numpy as np

# 基本示例
arr = np.array([1, 2, 3, 4, 5])
result = np.where(arr > 3, arr, 0)
print(result)  # 输出: [0 0 0 4 5]

# 使用两个数组
x = np.array([10, 20, 30, 40, 50])
y = np.array([1, 2, 3, 4, 5])
result = np.where(arr > 3, x, y)
print(result)  # 输出: [1 2 3 40 50]
```

3. 仅带条件参数的用法：`np.where(condition)`

- 返回满足条件的元素的索引。

```py
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
indices = np.where(arr > 3)
print(indices)  # 输出: (array([3, 4]),)
```


4. 多维数组中的应用

```py
# 二维数组示例
arr_2d = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])

# 找到所有大于5的元素的位置
rows, cols = np.where(arr_2d > 5)
print("行索引:", rows)    # 输出: [1 2 2 2]
print("列索引:", cols)    # 输出: [2 0 1 2]

# 获取对应的值
values = arr_2d[rows, cols]
print("值:", values)      # 输出: [6 7 8 9]
```


好的，我用图解的方式详细解释这个例子：

## 二维数组结构图解

```
行索引: 0 → [1, 2, 3]
行索引: 1 → [4, 5, 6]  
行索引: 2 → [7, 8, 9]

列索引:   0   1   2
```

## 条件判断：`arr_2d > 5`

让我们逐个元素检查是否大于5：

```
位置 (0,0): 1 > 5? ❌ False
位置 (0,1): 2 > 5? ❌ False  
位置 (0,2): 3 > 5? ❌ False

位置 (1,0): 4 > 5? ❌ False
位置 (1,1): 5 > 5? ❌ False
位置 (1,2): 6 > 5? ✅ True   ← 第一个满足条件的

位置 (2,0): 7 > 5? ✅ True   ← 第二个满足条件的
位置 (2,1): 8 > 5? ✅ True   ← 第三个满足条件的  
位置 (2,2): 9 > 5? ✅ True   ← 第四个满足条件的
```



> 下一部分

## 1. 实际应用案例

### 案例1：数据清洗
```python
# 将数组中的负值替换为0
data = np.array([1, -2, 3, -4, 5])
cleaned = np.where(data < 0, 0, data)
print(cleaned)  # 输出: [1 0 3 0 5]
```

### 案例2：条件赋值
```python
# 根据条件选择不同的值
temperature = np.array([25, 30, 15, 35, 10]) // ["Moderate", "Moderate", "Cold", "Moderate", "Cold"]
status = np.where(temperature > 25, "Hot", np.where(temperature < 20, "Cold", "Moderate"))
print(status)  # 输出: ['Moderate', 'Hot', 'Cold', 'Hot', 'Cold']
```

### 案例3：图像处理中的阈值处理
```python
# 模拟图像二值化
image = np.random.rand(5, 5)  # 随机生成5x5图像
binary_image = np.where(image > 0.5, 255, 0)  # 大于0.5的设为255，否则为0
print(binary_image)
```

## 5. 注意事项

1. **广播规则**：`x` 和 `y` 必须能够广播到相同的形状
2. **性能**：`np.where()` 通常比使用循环快得多
3. **替代方案**：对于简单条件，也可以使用布尔索引
   ```python
   # 这两种方式等价
   result1 = np.where(arr > 3, arr, 0)
   result2 = arr.copy()
   result2[arr <= 3] = 0
   ```

## 6. 与 pandas 的对比

```python
# 在 pandas 中的类似功能
import pandas as pd

df = pd.DataFrame({'A': [1, 2, 3, 4, 5]})
df['B'] = np.where(df['A'] > 3, 'High', 'Low')
```

`np.where()` 是 NumPy 中进行条件元素选择的强大工具，特别适合处理大型数值数组的条件操作。


### 7. python 中，pe[:, 0::2]  这个写法的作用是什么

`pe[:, 0::2]` 是NumPy/PyTorch等数组库中的高级索引操作，它的作用是：

## 语法解析

- `pe`：一个多维数组（通常是2维或更高维）
- `:`：第一个维度选择所有元素
- `0::2`：第二个维度从索引0开始，每隔2个取一个元素

## 具体作用

### 1. 对于2维数组（矩阵）
```python
import numpy as np

# 创建一个示例数组
pe = np.array([[1, 2, 3, 4, 5, 6],
               [7, 8, 9, 10, 11, 12],
               [13, 14, 15, 16, 17, 18]])

result = pe[:, 0::2]
print(result)
```

输出：
```
[[ 1  3  5]
 [ 7  9 11]
 [13 15 17]]
```

### 2. 对于3维数组
```python
pe_3d = np.random.rand(2, 4, 6)  # 形状: (2, 4, 6)
result = pe_3d[:, 0::2]  # 形状: (2, 2, 6) - 第二个维度减半
```

## 等价写法

`pe[:, 0::2]` 等价于：
- `pe[:, 0:None:2]`
- 选择所有行，列索引为：0, 2, 4, 6, ...

## 常见应用场景

### 1. 位置编码（Positional Encoding）
在Transformer中常见这种用法：
```python
# 提取位置编码的奇数列（sin部分）
pe_sin = pe[:, 0::2]  # 获取所有位置，偶数列（索引0,2,4...）

# 提取位置编码的偶数列（cos部分）  
pe_cos = pe[:, 1::2]  # 获取所有位置，奇数列（索引1,3,5...）
```

### 2. 特征交错选择
```python
# 假设特征按 [特征1, 特征2, 特征3, 特征4, ...] 排列
# 选择所有奇数特征
odd_features = data[:, 0::2]

# 选择所有偶数特征
even_features = data[:, 1::2]
```

### 3. 下采样
```python
# 将宽度减半
half_width = image[:, 0::2]  # 每隔一列采样
```

## 扩展用法

```python
# 从索引1开始，每隔2个取一个
pe[:, 1::2]  # 索引: 1, 3, 5, ...

# 从索引0开始，每隔3个取一个  
pe[:, 0::3]  # 索引: 0, 3, 6, ...

# 反向每隔2个取一个
pe[:, ::-2]  # 索引: 最后一个, 倒数第3个, 倒数第5个, ...
```

## 实际例子

```python
import torch

# 在PyTorch中同样适用
pe = torch.randn(10, 20)  # 10个样本，20个特征
selected = pe[:, 0::2]    # 10个样本，10个特征（选择偶数列）
print(f"原始形状: {pe.shape}")
print(f"选择后形状: {selected.shape}")
```

输出：
```
原始形状: torch.Size([10, 20])
选择后形状: torch.Size([10, 10])
```

这种索引方式在深度学习中非常常见，特别是在处理序列数据和特征选择时。