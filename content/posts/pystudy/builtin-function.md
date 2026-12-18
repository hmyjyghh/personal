## 基础内置函数列举

### Python内置函数(BIFs)

- id()
- list()
- tuple()
- str()
- min()
- max()
- sum()
- sorted()
- reversed()
- all()
- any()
- enumerate()

### 字符串方法大合集

# 字符串方法列表

## 字符串操作方法

> 涵盖了，拆分 和 拼接字符串

- **capitalize()** - 返回一个首字母大写版本的新字符串（新字符串的首字母变为大写，其它字母变为小写）
- **casefold()** - 返回一个小写版本的新字符串（新字符串的所有字母变为小写）
- **center(width, fillchar='')** - 返回一个字符居中的新字符串（width <= 字符串长度，新字符串 = 原字符串；width > 字符串宽度，所有字符居中，左右使用fillchar 参数指定的字符填充）
- **count(sub[, start[, end]])** - 返回 sub 在字符串中不重叠的出现次数，可选参数 start 和 end 用于指定起始和结束位置
- **encode(encoding='utf-8', errors='strict')** - 以 encoding 参数指定的编码格式对字符串进行编码。errors 参数指定编码出现错误时的解决方案：默认的 'strict' 表示如果出错，将抛出一个 UnicodeEncodeError 的异常，其它可用的参数值是 'ignore', 'replace' 和 Xmlcharrer(replace')
- **endswith(suffix[, start[, end]])** - 如果字符串是以 suffix 指定的子字符串为结尾，那么返回 True，否则返回 False；可选参数 start 和 end 用于指定起始和结束位置；suffix 参数允许以无缝的形式提供多个子字符串
- **expandtabs([tabsize=8])** - 返回一个使用空格替换制表符的新字符串，如果没有指定 tabsize 参数，那么默认 1 个制表符 = 8 个空格
- **find(sub[, start[, end]])** - 在字符串中查找 sub 子字符串，返回匹配的最低索引值；可选参数 start 和 end 用于指定起始和结束位置；如果未能匹配子字符串，返回 -1
- **format(*args, **kwargs)** - 返回一个格式化的新字符串；使用位置参数 (args) 和关键字参数 (kwargs) 进行替换
- **format_map(mapping)** - 返回一个格式化的新字符串；使用映射参数 (mapping) 进行替换
- **index(sub[, start[, end]])** - 在字符串中查找 sub 子字符串，返回匹配的最低索引值；可选参数 start 和 end 用于指定起始和结束位置；如果未能匹配子字符串，抛出 ValueError 异常
- **isahum()** - 如果字符串中至少有一个字符串且所有字符都是字母或数字则返回 True，否则返回 False
- **isalpha()** - 如果字符串中至少有一个字符串且所有字符都是字母则返回 True，否则返回 False
- **isascii()** - 如果字符串中所有字符都是 ASCII 则返回 True，否则返回 False；ASCII 字符编码范围是 U+0000 ~ U+007F，空字符串也是 ASCII
- **isdecimal()** - 如果字符串中至少有一个字符串且所有字符都是十进制数字则返回 True，否则返回 False


## 内置函数的使用  

zip  和 enumerate

`zip()` 和 `enumerate()` 都是用于处理可迭代对象的内置函数，但它们的功能和使用场景有明显区别：
### 1. `zip()` 函数
**功能**：将多个可迭代对象（如列表、元组）中对应位置的元素打包成一个个元组，返回一个迭代器。  
**特点**：
- 接收多个可迭代对象作为参数（至少1个）。
- 返回的迭代器中，每个元素是由所有输入对象对应位置元素组成的元组。
- 当输入对象长度不一致时，以最短的对象为准，超出部分会被忽略。
- 如需查看结果，可转换为列表（`list()`）或元组（`tuple()`）。

**示例**：
```python
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']

# 打包两个列表的对应元素
zipped = zip(list1, list2)
print(list(zipped))  # 输出：[(1, 'a'), (2, 'b'), (3, 'c')]

# 处理长度不一致的情况
list3 = [10, 20]
zipped2 = zip(list1, list3)
print(list(zipped2))  # 输出：[(1, 10), (2, 20)]（仅匹配前2个元素）
```


### 2. `enumerate()` 函数
**功能**：为可迭代对象的元素添加一个索引值，返回一个迭代器，其中每个元素是 `(索引, 元素)` 的元组。  
**特点**：
- 接收一个可迭代对象作为参数，还可指定索引的起始值（默认从0开始）。
- 常用于需要同时获取元素及其位置（索引）的场景（如循环遍历）。

**示例**：
```python
fruits = ['apple', 'banana', 'cherry']

# 默认从0开始索引
for index, fruit in enumerate(fruits):
    print(index, fruit)
# 输出：
# 0 apple
# 1 banana
# 2 cherry

# 指定索引从1开始
for index, fruit in enumerate(fruits, start=1):
  print(index, fruit)
# 输出：
# 1 apple
# 2 banana
# 3 cherry
```


### 核心区别
| 维度         | `zip()`                          | `enumerate()`                   |
|--------------|----------------------------------|---------------------------------|
| 输入         | 多个可迭代对象                   | 单个可迭代对象                  |
| 输出         | 对应位置元素组成的元组           | `(索引, 元素)` 形式的元组       |
| 用途         | 合并多个序列的对应元素           | 为序列元素添加索引（位置标记）  |


简单说：`zip()` 用于“横向”合并多个序列，`enumerate()` 用于为单个序列“纵向”添加索引。


### 3. strip() 函数
在文本处理中至关重要的基础方法。

`line.strip()` 是 Python 字符串方法 `str.strip()` 的一个非常典型的应用场景。它的核心作用是：**移除字符串 `line` 首尾的特定字符（默认是空白字符），并返回处理后的新字符串。**

---

### 1. 核心作用详解

假设我们从文件或网络中读取了一行文本，它通常看起来像这样：
`"  \t Hello, World! \n "`

`line.strip()` 会：
1.  **移除首部空白**：开头的空格和制表符 `\t` 被移除。
2.  **移除尾部空白**：末尾的回车换行符 `\n` 和空格被移除。
3.  **保留中间部分**：字符串中间的任何空白字符（包括空格、制表符）都会被完整保留。
4.  **返回新字符串**：它**不会**修改原始字符串 `line`，而是返回一个处理后的新字符串。

所以，处理结果是：`"Hello, World!"`

### 2. 为什么在 NLP 和数据预处理中至关重要？

在处理文本数据（尤其是读取文件或处理网络响应）时，`strip()` 几乎是必不可少的步骤。主要原因如下：

*   **清理换行符**：从文件（如 `.txt`, `.csv`）中按行读取（`for line in file:`）时，每一行的末尾通常都带有不可见的换行符 `\n` 或 `\r\n`。如果不处理，这些字符会成为你文本数据的一部分，导致后续处理（如分词、模型输入）出错。
*   **去除无意义的空白**：文本开头和结尾的空格、制表符通常不包含任何语义信息，只是格式化的产物。去除它们可以使数据更干净、一致。
*   **避免空行干扰**：一个常见的空行可能只包含一个 `\n`，即 `"\n"`。对其使用 `strip()` 后会得到一个空字符串 `""`，这样我们就可以轻松地用 `if line.strip():` 来过滤掉这些无意义的空行。
*   **为后续任务做准备**：干净的数据是分词、构建词表、模型训练和评估的基础。杂乱的空白字符会导致同一个词（如 "word" 和 "word "）被识别为两个不同的 token，严重影响模型性能。

### 3. 参数：自定义要移除的字符

`strip()` 方法可以接受一个可选的 `chars` 参数，用于指定想要移除的特定字符，而不是默认的空白符。

*   `line.strip()`：默认行为，移除首尾所有空白字符（包括空格、`\t`, `\n`, `\r`, `\v`, `\f` 等）。
*   `line.strip(‘.,!? ')`：移除首尾的句点、逗号、感叹号、问号和空格。**注意**：字符的顺序不重要，它代表一个字符集合。

**示例：**
```python
line = “...!!这是一条示例文本?!., ”
cleaned_line = line.strip(‘.,!? ’)
print(cleaned_line) # 输出： “这是一条示例文本”
# 开头的 “...!!” 和 结尾的 “?!., ” 都被移除了
```

### 4. 相关方法：`rstrip()` 和 `lstrip()`

有时你只需要处理一端：
*   `line.rstrip()`：只移除字符串**末尾**的空白字符。这在处理行数据时非常常用，因为它只去掉换行符而保留行首的缩进（比如代码文件）。
*   `line.lstrip()`：只移除字符串**开头**的空白字符。

### 5. 一个典型的 NLP 数据处理示例

假设我们有一个 `corpus.txt` 文件，内容如下：
```
  今天是晴天。

  
外面在下雨。  
我们需要处理文本。
```

我们使用以下代码读取并清洗数据：

```python
cleaned_lines = []
with open('corpus.txt', 'r', encoding='utf-8') as f:
    for line in f:
        # 1. 先strip去除首尾空白和换行符
        stripped_line = line.strip()
        # 2. 检查是否不是空行（过滤掉strip后为""的行）
        if stripped_line:
            cleaned_lines.append(stripped_line)

print(cleaned_lines)
# 输出： ['今天是晴天。', '外面在下雨。', '我们需要处理文本。']

# 后续就可以对 cleaned_lines 进行分词、训练等操作了
```

### 总结

| 方法 | 作用 | 应用场景 |
| :--- | :--- | :--- |
| `line.strip()` | 移除字符串**首尾**的**所有空白字符**（默认）或指定字符集。 | **最常用**，用于通用文本清洗，去除首尾无用空白和换行符。 |
| `line.strip(‘chars’)` | 移除字符串**首尾**的**指定字符集**中的任何字符。 | 清理特定标点符号或无用字符。 |
| `line.rstrip()` | 只移除字符串**末尾**的空白或指定字符。 | 保留行首缩进，只去除行尾换行符。 |
| `line.lstrip()` | 只移除字符串**开头**的空白或指定字符。 | 较少用，用于处理特定格式的字符串。 |

在处理任何文本数据流时，养成第一时间使用 `strip()` 来规范化输入的习惯，是保证数据质量的关键第一步。


### 4.json.loads()

```py
# json.loads(line.strip())

# 作用：接受一个合法的JSON格式的字符串作为输入，并将其反序列化（deserialize）为对应的Python数据结构。

# 输入：一个字符串，例如 '{"name": "Alice", "age": 30}'。

# 输出：一个Python对象，例如字典 {"name": "Alice", "age": 30}
```

### 5. input.items() 是Python字典的一个方法，它返回一个包含字典所有(键, 值)对的视图对象。

**跟js 里面的 Object.entries() 类似**

```python
input = {"tokens": tensor1, "mask": tensor2, "labels": tensor3}

# input.items() 返回：
# dict_items([('tokens', tensor1), ('mask', tensor2), ('labels', tensor3)])
```

这行代码是深度学习中非常常见的模式，尤其在多GPU训练或需要显式管理设备内存时。

#### 代码解析

```python
input = {k: v.to("cuda") for k, v in input.items()}
```

这行代码的作用是：**将一个字典中的所有张量（Tensor）从当前设备（通常是CPU）移动到CUDA设备（GPU）上。**

---

#### 1. `input.items()` 的作用

`input.items()` 是Python字典的一个方法，它返回一个包含字典所有`(键, 值)`对的视图对象。

**示例：**
```python
input = {"tokens": tensor1, "mask": tensor2, "labels": tensor3}

# input.items() 返回：
# dict_items([('tokens', tensor1), ('mask', tensor2), ('labels', tensor3)])
```

#### 2. `for k, v in input.items()` 的作用

这是一个字典遍历的语法，它：
- **`k`**：获取每个键（key），如 `"tokens"`, `"mask"`, `"labels"`
- **`v`**：获取每个值（value），即对应的张量 `tensor1`, `tensor2`, `tensor3`

#### 3. `.to("cuda")` 的作用

这是PyTorch张量的方法，用于将张量移动到指定的设备：
- `"cuda"`：移动到GPU
- `"cpu"`：移动到CPU

#### 4. 字典推导式 `{k: v.to("cuda") for k, v in input.items()}`

将上述操作组合起来：
- 对于字典中的每个键值对
- 保持键 `k` 不变
- 将值 `v`（张量）移动到GPU
- 构建一个新的字典

---

## 6. 在NLP和深度学习中的实际应用场景

### 场景1：模型训练前的数据准备

```python
import torch

# 假设我们有一个包含多个张量的输入字典
input = {
  "input_ids": torch.tensor([[101, 2023, 2003, 1037, 2164, 102]]),      # token IDs
  "attention_mask": torch.tensor([[1, 1, 1, 1, 1, 1]]),                # 注意力掩码
  "labels": torch.tensor([1])                                           # 标签
}

print("移动前设备:", input["input_ids"].device)  # cpu

# 关键操作：将所有张量移动到GPU
input = {k: v.to("cuda") for k, v in input.items()}

print("移动后设备:", input["input_ids"].device)  # cuda:0
```

### 场景2：与模型配合使用

```python
# 假设模型已经在GPU上
model = MyTransformerModel().to("cuda")

# 训练循环中
for batch in dataloader:
  # 将批次数据移动到GPU
  batch = {k: v.to("cuda") for k, v in batch.items()}
  
  # 前向传播（现在所有数据都在GPU上，效率最高）
  outputs = model(**batch)
  loss = outputs.loss
  
  # 反向传播等...
```

---

## 为什么需要这样的操作？

### 1. **设备一致性要求**
PyTorch要求所有参与运算的张量必须在同一个设备上。如果模型在GPU上而数据在CPU上，会报错。

### 2. **性能优化**
GPU计算比CPU快得多，但需要数据在GPU内存中。

### 3. **批量处理**
可以一次性处理整个字典的所有张量，代码更简洁。

---

## 更健壮的写法

在实际项目中，我们通常会写得更健壮：

```python
# 方法1：指定具体设备
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
input = {k: v.to(device) for k, v in input.items()}

# 方法2：处理非张量值（避免报错）
input = {k: v.to(device) if torch.is_tensor(v) else v for k, v in input.items()}

# 方法3：使用getattr避免属性错误
input = {k: v.to(device) if hasattr(v, 'to') else v for k, v in input.items()}
```

---

## 类似的应用模式

这种模式在深度学习中非常常见：

```python
# 将模型移动到设备
model = model.to(device)

# 将优化器状态移动到设备（如果优化器在模型之后创建，通常不需要）
for state in optimizer.state.values():
  for k, v in state.items():
    if torch.is_tensor(v):
      state[k] = v.to(device)
```

---

## 总结

| 代码部分 | 作用 | 重要性 |
| :--- | :--- | :--- |
| `input.items()` | 获取字典的所有键值对 | 遍历字典内容 |
| `for k, v in` | 解包键和值 | 分别处理键和值 |
| `v.to("cuda")` | 将张量移动到GPU | 确保设备一致性 |
| 字典推导式 | 构建新字典 | 代码简洁高效 |

**这行代码的核心价值**：确保输入数据与模型在同一设备上，这是深度学习训练中避免设备不匹配错误的标准做法，对于实现高效的GPU计算至关重要。

在实际的NLP项目中，这种模式几乎出现在每一个训练循环的数据加载步骤中。


## 7. e for e in examples 的用法
```python
# e for e in examples
# 作用：遍历examples中的每一个元素，并将每个元素赋值给e

# 输入：一个列表或任何可迭代对象，例如 [1, 2, 3, 4, 5]。

# 输出：依次将列表中的每个元素赋值给e，并执行相应的操作。

examples = [
  {"content": "这是第一段内容。"},
  {"content": "这是第二段内容。"}
]

contents = ["摘要生成: \n" + e["content"] for e in examples]
print(f"contents: {contents}")
```


## 8. python 中的列表推导式

- 要学习列表推导式，首先需要了解Python中的列表（List）和for循环。
- 可迭代对象（比如列表）可以用于for循环，列表推导式就是利用for循环来创建列表的一种简洁方式。

```python
# 模拟你的工具对象
class MockTool:
  def __init__(self, name):
    self.name = name

tools = [MockTool(tool)]

'or'.join([tool.name for tool in tools])


# 完整示例

# 模拟你的工具对象
class MockTool:
  def __init__(self, name):
    self.name = name

# 创建模拟工具列表
tools = [MockTool('tavily_search'), MockTool('calculator'), MockTool('weather')]

# 你的原始代码
tool_names = 'or'.join([tool.name for tool in tools])
print(f'当前结果: {tool_names}')  # 输出: tavily_searchorcalculatororweather

# 更合理的写法
tool_names_better = ' or '.join([tool.name for tool in tools])
print(f'改进结果: {tool_names_better}')  # 输出: tavily_search or calculator or weather

# 或者用逗号分隔，最后用or
if len(tools) > 1:
  tool_names_optimal = ', '.join([tool.name for tool in tools[:-1]]) + ' or ' + tools[-1].name
else:
  tool_names_optimal = tools[0].name if tools else ''
print(f'最优结果: {tool_names_optimal}')  # 输出: tavily_search, calculator or weather
```


## 9. with.open

```python
with open(data_file, 'rt', encoding='utf-8') as f:
```
- 'rt'
  - `r`表示读取(read)，`t`表示文本模式(text)
  - `encoding='utf-8'`表示以utf-8编码读取文件



## 10. python 中 items() 作用
```python
# 字典的 items() 方法
# 作用：返回字典的键值对视图对象
# 输出：一个包含所有键值对的视图对象，每个元素都是一个元组 (key, value)

id2label = {0: 'O', 1: 'B-LOC', 2: 'I-LOC'}

# 调用 items() 方法
items_view = id2label.items()

# 转换为列表查看
list(items_view)

# [(0, 'O'), (1, 'B-LOC'), (2, 'I-LOC')]
```

## 11. python 中 `字典推导式`
```python
# 字典的 items() 方法
# 作用：返回字典的键值对视图对象
# 输出：一个包含所有键值对的视图对象，每个元素都是一个元组 (key, value)

id2label = {0: 'O', 1: 'B-LOC', 2: 'I-LOC'}

# 调用 items() 方法
items_view = id2label.items()

# 转换为列表查看
list(items_view)

# [(0, 'O'), (1, 'B-LOC'), (2, 'I-LOC')]

label2id = {v: k for k, v in id2label.items()}

# {'O': 0, 'B-LOC': 1, 'I-LOC': 2}

可见，原元组中的 `(k, v)` 确实被交换为了新字典中的 `(v, k)`。
```

## 12. python 中 `列表推导式` 和 `字典推导式`

1. 列表推导式
语法：[表达式 for 变量 in 可迭代对象 if 条件]

2. 字典推导式

语法：{表达式 for 变量 in 可迭代对象 if 条件}

3. 集合推导式

- 用于创建集合（自动去重），语法与列表推导式类似，但用` {} `包裹。
语法：{表达式 for 变量 in 可迭代对象 if 条件}


### 总结

> 四种推导式的核心作用都是`简化集合类数据的创建`，区别在于返回类型：

- 列表推导式 → 列表（list）
- 字典推导式 → 字典（dict）
- 集合推导式 → 集合（set）
- 生成器推导式 → 生成器（generator）


## 13. entities_true.setdefault()

`entities_true.setdefault()` 是字典的一个非常有用的方法，它的作用是：**获取指定键的值，如果键不存在，则设置默认值并返回。**

```py
value = dict.setdefault(key, default_value)
```

### 与普通赋值的区别

```py
entities_true = {'name': 'Alice'}

# 传统方式：需要先检查键是否存在
if 'age' not in entities_true:
    entities_true['age'] = 0
    age = 0
else:
    age = entities_true['age']

# 使用 setdefault：一行代码完成
age = entities_true.setdefault('age', 0)
```

## 14. true_ent.extend() 


- 是列表的一个方法，用于将另一个`可迭代对象`中的所有元素添加到列表末尾。

> 注意: 可迭代对象有: list, 元组, 字符串

```py
# true_ent = []
# python 里面叫 list, js 里叫数组, 其实就是  push
list.extend(iterable)
```

- **扩展列表**：将传入的可迭代对象中的每个元素逐个添加到原列表末尾

- **不创建新列表**：在原列表上直接修改（原地操作）

- **返回 None**：方法本身返回 None，所以不要赋值给变量

### eg:

```py
# 初始列表
true_ent = ['apple', 'banana']

# 使用 extend 添加多个元素
true_ent.extend(['orange', 'grape'])
print(true_ent)  # 输出: ['apple', 'banana', 'orange', 'grape']

# 添加元组
true_ent.extend(('kiwi', 'melon'))
print(true_ent)  # 输出: ['apple', 'banana', 'orange', 'grape', 'kiwi', 'melon']

# 添加字符串（字符串是可迭代的）
true_ent.extend('abc')
print(true_ent)  # 输出: ['apple', 'banana', 'orange', 'grape', 'kiwi', 'melon', 'a', 'b', 'c']
```


## 15. 列表推导式 + if + and 使用

```py
rerank_train = [item for item in rerank_train if len(item["query"]) > 0 and len(item["content"]) > 0]
```

## 16. python open 函数使用

```py
rerank_train_handler = open("./data/rerank_data/train.json", "w")

for item in rerank_train:
    rerank_train_handler.write(json.dumps(item, ensure_ascii=False) + "\n")
```


## 17. 字典解包运算符

在 Python 中，`**` 是字典解包运算符，它的作用是将一个字典中的键值对 “拆解” 出来，作为独立的键值对添加到另一个字典中。

```py
f1_scores = {'临床表现': 0.0, '中医诊断': 0.0, '西医治疗': 0.0, '中药': 0.0, '中医证候': 0.0, '其他治疗': 0.0, '中医治则': 0.0, '中医治疗': 0.0, '西医诊断': 0.0, '方剂': 0.0}

result = {
    'eval_macro_f1': 0.90,
    'eval_micro_f1': 0.80,
    **{f'eval_{k}_f1': v for k, v in f1_scores.items()}
}
result
```


```
{'eval_macro_f1': 0.9,
 'eval_micro_f1': 0.8,
 'eval_临床表现_f1': 0.0,
 'eval_中医诊断_f1': 0.0,
 'eval_西医治疗_f1': 0.0,
 'eval_中药_f1': 0.0,
 'eval_中医证候_f1': 0.0,
 'eval_其他治疗_f1': 0.0,
 'eval_中医治则_f1': 0.0,
 'eval_中医治疗_f1': 0.0,
 'eval_西医诊断_f1': 0.0,
 'eval_方剂_f1': 0.0}
```



### globals()

> `globals()` 是 Python 内置函数，返回当前全局命名空间的字典，包含所有全局变量/函数/类；

1. 在使用场景中，`'get_weather' in globals()` 是检查 `get_weather` 这个核心 Agent/函数是否已全局定义，是创建 Agent Team 前的“依赖校验”；
2. 这种写法能避免因关键 Agent 未初始化而导致的运行时错误，保证 Agent Team 创建的前提条件满足。

