## 1. pydantic

### 1. from pydantic import BaseModel, Field

在 Pydantic 库中，BaseModel 和 Field 是两个核心组件，主要用于数据验证、数据建模和设置字段约束，以下是它们的具体作用：
1. BaseModel 的作用
BaseModel 是 Pydantic 中所有数据模型的基类，所有自定义的数据模型都需要继承它。它的核心功能包括：


## 2. sklearn

scikit-learn（简称sklearn）是Python中最流行的机器学习库之一，它建立在NumPy、SciPy和matplotlib等科学计算库之上，提供了一系列简单易用的工具，帮助开发者快速实现各种机器学习算法和数据预处理任务。

它的核心功能包括：

1. **丰富的算法支持**：
   - 分类算法（如逻辑回归、决策树、随机森林、SVM、KNN等）
   - 回归算法（如线性回归、岭回归、Lasso回归、随机森林回归等）
   - 聚类算法（如K-Means、DBSCAN等）
   - 降维算法（如PCA、t-SNE等）

2. **数据预处理工具**：
   - 数据标准化、归一化
   - 缺失值处理
   - 特征选择与转换
   - 数据分割（训练集/测试集拆分）

3. **模型评估工具**：
   - 提供各种评估指标（准确率、精确率、召回率、F1分数、均方误差等）
   - 交叉验证功能
   - 模型调参工具（网格搜索、随机搜索）

4. **实用工具**：
   - 数据集加载（内置多个经典数据集，如鸢尾花、波士顿房价等）
   - 模型持久化（保存和加载训练好的模型）

在你提供的代码中，sklearn被用于：
- 分割训练集和测试集（`train_test_split`）
- 训练随机森林分类器（`RandomForestClassifier`）
- 计算模型准确率（`accuracy_score`）

scikit-learn的优势在于API设计一致、文档完善、易于上手，非常适合机器学习初学者和快速原型开发。它的代码示例通常像这样：

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 分割数据
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# 训练模型
model = RandomForestClassifier()
model.fit(X_train, y_train)

# 预测与评估
y_pred = model.predict(X_test)
print("准确率:", accuracy_score(y_test, y_pred))
```

总之，scikit-learn是机器学习工程中处理经典机器学习任务的必备工具之一。


## 3. pandas 库的使用

### 场景一:
```py
import pandas as pd

file = "./dataset/Fraud_News_Reports/冒充客服诈骗(200).csv"
dataset = pd.read_csv(file)

dataset.head()

* 这个head() 的作用是读取前5条数据
- 默认显示前5行数据

- 包含表头（列名）

- 快速预览数据的结构和内容
```


### 场景二:
```py
import pandas as pd

# 示例数据
rows = [
   ['张三', 25, '北京'],
   ['李四', 30, '上海'], 
   ['王五', 28, '广州']
]

# 第一次写入（带表头）
df1 = pd.DataFrame(rows, columns=['姓名', '年龄', '城市'])
df1.to_csv('data.csv', mode='w', header=True, index=False)
# 文件内容：
# 姓名,年龄,城市
# 张三,25,北京
# 李四,30,上海
# 王五,28,广州

# 追加写入（不带表头）
new_rows = [
   ['赵六', 35, '深圳'],
   ['钱七', 26, '杭州']
]
df2 = pd.DataFrame(new_rows)
df2.to_csv('data.csv', mode='a', header=False, index=False)
# 文件内容：
# 姓名,年龄,城市
# 张三,25,北京
# 李四,30,上海
# 王五,28,广州
# 赵六,35,深圳
# 钱七,26,杭州
```


### 场景三

```py
for i, row in sliced_data.iterrows():
   print(f"循环中的 i={i}")  # 只会输出一次: i=1
   print(f"write dialog count: {i + 1}")  # 输出: write dialog count: 2


# 我还是不明白，这里的 i  为什么是1    不应该是 0 吗
```
这是一个很好的问题！原因在于 `iterrows() 方法`返回的是原始DataFrame的索引，`而不是从0开始的重新编号`。

[可参考](https://www.cnblogs.com/beichengshiqiao/p/18372937)



## 4. json 库的使用
- json.dumps (obj)：Python 对象 → JSON 字符串

```py
import json

json.dumps(obj, indent=4, ensure_ascii=False)



# 1. 检查是否可以序列化为标准 JSON
json_str = json.dumps(test_result, ensure_ascii=False)
print("标准JSON格式:", json_str)


# json.dump (obj, fp)：Python 对象 → 直接写入文件
# 常见场景：直接将 JSON 数据保存到文件（如配置文件、数据集存储），简化文件写入流程。

# 2. 检查是否可以保存到文件并读取
with open('test_output.json', 'w', encoding='utf-8') as f:
   json.dump(test_result, f, ensure_ascii=False, indent=2)

with open('test_output.json', 'r', encoding='utf-8') as f:
   file_content = json.load(f)
print("从文件读取的内容:", file_content)
```


### 2. `json.loads()`

- 把字符串格式的JSON数据 → 转换成真正的Python对象

```py
import json
json.loads(cleaned_result)

data = json.loads(cleaned_result)
print(data['result'][0]['speaker'])  # 王强
print(data['result'][0]['is_fraud']) # True


# 转换后
python_dict = json.loads(json_str)
print("Python字典:", python_dict)  # 显示单引号，但这是Python的显示方式
```

- 会把双引号变为单引号
- 会把true/false，变为python 中的 True/False, 注意：true → True


![json.loads()的作用](/assets/images/python/json-loads.png)


**还可以讲生成的json 数据，保存到json文件中**

```py
# 2. 检查是否可以保存到文件并读取
with open('test_output.json', 'w', encoding='utf-8') as f:
   json.dump(result, f, ensure_ascii=False, indent=2)
```


## 5. re 库的使用

```py
def remove_markdown_boundary(text):
  return re.sub(r'^```json\n(.*)\n```$', r'\1', text.strip(), flags=re.DOTALL)
```

- 这个函数的作用

```Text

它做的事情：
1. **识别模式**：找到以 ````json` 开头和以 ```` 结尾的文本块
2. **提取内容**：只保留中间的实际JSON内容
3. **去掉空白**：顺便清理一下前后的空格

## 正则表达式分解

```python
r'^```json\n(.*)\n```$'
```

`re` 是 Python 的**正则表达式（Regular Expression）库**，用于进行**字符串匹配、搜索和替换**等高级文本处理操作。

## re.findall() 函数详解

### 基本语法
```python
re.findall(pattern, string)
```
- 在字符串中查找**所有**匹配正则表达式的部分
- 返回包含所有匹配项的**列表**

### 您的代码分析
```python
all_cites = re.findall("[【](.*?)[】]", response)
```

#### 正则表达式分解：
- `[【]` - 匹配左括号 `【`
- `(.*?)` - **捕获组**：匹配任意字符（除换行外）0次或多次，**非贪婪模式**
- `[】]` - 匹配右括号 `】`

#### 匹配示例：
```python
response = "这是一个例子【引用1】，另一个例子【引用2】，最后【引用3】"
all_cites = re.findall("[【](.*?)[】]", response)
print(all_cites)  # 输出: ['引用1', '引用2', '引用3']
```

## re 库其他常用函数

```python
import re

text = "我的电话是123-4567，另一个电话是890-1234"

# 1. re.search() - 查找第一个匹配
match = re.search(r"\d{3}-\d{4}", text)
if match:
    print(match.group())  # 输出: 123-4567

# 2. re.match() - 从字符串开头匹配
match = re.match(r"\d{3}-\d{4}", text)
print(match)  # 输出: None (因为不是以电话号码开头)

# 3. re.sub() - 替换匹配内容
new_text = re.sub(r"\d{3}-\d{4}", "XXX-XXXX", text)
print(new_text)  # 输出: "我的电话是XXX-XXXX，另一个电话是XXX-XXXX"

# 3.1 re.sub("[{} 【】]", "", cite)

cite = "【Smith2020】"
result = re.sub("[{} 【】]", "", cite)
print(result)  # 输出: "Smith2020"

功能：删除字符串 cite 中所有的花括号、方括号和空格字符。



# 4. re.split() - 按模式分割
parts = re.split(r"\d+", "a1b22c333d")
print(parts)  # 输出: ['a', 'b', 'c', 'd']
```

## 在您代码中的应用场景

您的代码很可能是用于**提取引用或标注**：
```python
# 从文本中提取所有被【】括起来的内容
response = "根据研究【Smith2020】，这个方法很有效。另外【Johnson2019】也支持这个观点。"
citations = re.findall("[【](.*?)[】]", response)
print(citations)  # 输出: ['Smith2020', 'Johnson2019']
```

## 正则表达式符号说明

- `.` - 匹配任意字符（除换行）
- `*` - 前一个字符0次或多次
- `*?` - **非贪婪模式**，匹配尽可能少的字符
- `[ ]` - 字符集，匹配括号内任意字符
- `( )` - 捕获组，提取匹配的内容

您的代码高效地从文本中提取了所有被 `【】` 包围的引用内容！



### 注意，优先练习大模型应用开发中常用到的，其他的后面再慢慢学



## 5. tqdm

`tqdm` 是一个 Python 库，用于在程序运行过程中显示进度条，直观地展示任务的执行进度，让用户了解任务完成的程度以及预估剩余时间等信息。它适用于各种迭代操作，如循环遍历列表、读取文件、执行多步计算任务等场景。

### 主要特点
1. **使用简单**：只需对普通的迭代对象（如 `list`、`range` 等）进行简单的包装，就能自动生成进度条。
2. **多种模式**：支持多种迭代场景，不仅可以用于普通的 `for` 循环，还能与 `pandas`、`numpy` 等库配合使用，以及在多线程、多进程任务中展示进度。
3. **自定义性强**：可以自定义进度条的颜色、格式、显示内容等，以满足不同的需求。
4. **跨平台**：兼容 Windows、Linux、macOS 等主流操作系统。

### 常见用法示例
1. **基本使用**：在普通的 `for` 循环中显示进度条。
```python
from tqdm import tqdm
import time

# 模拟一个耗时任务，循环 10 次
for i in tqdm(range(10)):
    time.sleep(1)  # 模拟每次循环耗时 1 秒
```
运行上述代码，在控制台会看到一个动态更新的进度条，显示任务的完成百分比、已用时间、预计剩余时间等信息。

2. **结合列表遍历**：
```python
from tqdm import tqdm
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for element in tqdm(my_list):
    # 这里可以执行对 element 的操作，比如打印
    print(element)
```
这样在遍历列表的过程中，会实时显示进度条，帮助了解列表遍历的进度情况。

3. **自定义进度条格式**：
```python
from tqdm import tqdm
import time

# 自定义进度条格式，只显示完成百分比和剩余时间
for i in tqdm(range(10), bar_format='{percentage:3.0f}%|{bar}| {remaining}'):
    time.sleep(1)
```
通过 `bar_format` 参数，可以灵活定制进度条显示的内容，比如显示已处理的数量、总数量、进度条的长度等。

4. **在多线程或多进程任务中使用**：`tqdm` 也可以与 `concurrent.futures` 库配合，在多线程或多进程任务中展示进度条。以下是多线程的示例：
```python
import concurrent.futures
from tqdm import tqdm
import time

def task(x):
    time.sleep(1)
    return x * x

with concurrent.futures.ThreadPoolExecutor() as executor:
    results = list(tqdm(executor.map(task, range(10)), total=10))
```
在多线程执行任务时，通过 `tqdm` 可以实时看到任务的整体完成进度。

### 应用场景
1. **数据处理**：在处理大量数据（如读取大文件、清洗数据、特征工程等）时，显示处理进度，避免用户长时间等待却不知道程序是否在正常运行。
2. **机器学习训练**：在训练模型的过程中，展示训练轮次的进度，帮助开发者了解模型训练的状态。
3. **网络请求**：当需要发送大量网络请求（如爬取网页数据）时，使用 `tqdm` 可以实时看到请求的完成情况。


## 6. pickle 库的主要作用


核心功能：保存 Python 对象到文件，以及从文件恢复 Python 对象。


`pickle` 是 Python 的**对象序列化库**，用于将 Python 对象转换为字节流（序列化）和从字节流重建对象（反序列化）。

### pickle 库的主要作用

**核心功能**：保存 Python 对象到文件，以及从文件恢复 Python 对象。

## dump() 函数 - 序列化（保存）

```python
pickle.dump(raw_docs, open(raw_docs_path, "wb"))
```

**作用**：将 Python 对象序列化并写入文件

**参数**：
- `raw_docs`：要保存的 Python 对象（可以是任何类型）
- `open(raw_docs_path, "wb")`：以二进制写入模式打开的文件对象

**等效写法**（推荐）：
```python
# 使用 with 语句更安全（自动关闭文件）
with open(raw_docs_path, "wb") as f:
    pickle.dump(raw_docs, f)
```

### load() 函数 - 反序列化（加载）

```python
pickle.load(open(raw_docs_path, "rb"))
```

**作用**：从文件中读取并反序列化 Python 对象

**参数**：
- `open(raw_docs_path, "rb")`：以二进制读取模式打开的文件对象

**等效写法**（推荐）：
```python
with open(raw_docs_path, "rb") as f:
    loaded_docs = pickle.load(f)
```

### 实际应用示例

```python
import pickle

# 示例数据
raw_docs = [
    {"id": 1, "content": "文档内容1", "metadata": {"author": "Alice"}},
    {"id": 2, "content": "文档内容2", "metadata": {"author": "Bob"}},
    ["列表", "也可以保存"],
    {"set", "集合", "同样支持"}
]

# 保存对象
with open("documents.pkl", "wb") as f:
    pickle.dump(raw_docs, f)

# 加载对象
with open("documents.pkl", "rb") as f:
    loaded_docs = pickle.load(f)

print(loaded_docs)  # 与原始 raw_docs 完全一致
```

### 可以 pickle 的对象类型

几乎所有的 Python 对象都可以被 pickle：
- ✅ 基本类型：`int`, `float`, `str`, `list`, `dict`, `set`, `tuple`
- ✅ 自定义类和对象
- ✅ 函数和类定义（需要满足特定条件）
- ✅ NumPy 数组、Pandas DataFrame 等

## 在您代码中的应用

在您的 RAG 系统中，pickle 用于：
```python
# 保存原始文档集合
pickle.dump(raw_docs, open(raw_docs_path, "wb"))

# 后续直接加载，无需重新处理
raw_docs = pickle.load(open(raw_docs_path, "rb"))
```

## 优点 vs 缺点

**优点**：
- 使用简单，一行代码保存复杂对象
- 保持对象完整结构和类型
- Python 原生支持，无需额外依赖

**缺点**：
- **安全风险**：可能执行恶意代码
- **版本兼容性**：不同 Python 版本可能不兼容
- **仅限 Python**：其他语言无法读取

## 安全提醒 ⚠️

**只加载来自可信源的 pickle 文件**：
```python
# 危险：不要加载不受信任的 pickle 文件
with open("untrusted.pkl", "rb") as f:
    data = pickle.load(f)  # 可能执行恶意代码
```

pickle 让数据持久化变得非常简单，是机器学习中常用的模型保存方式！


## 7. itertools 库的使用

```py
import itertools

chunk_size=50000
chunk = list(itertools.islice(reader, chunk_size))
```

1. **`itertools`**：Python 内置的工具库，专门提供高效处理迭代器/可迭代对象的函数（无需自己写循环截取数据）。
2. **`islice`**：全称「iterator slice」（迭代器切片），功能是对**可迭代对象做“惰性切片”**（不会提前加载所有数据到内存）。
3. **`reader`**：这里是 `jsonlines.Reader` 对象（读取 JSONL 文件的迭代器），特点是**逐行读取数据**（每次迭代返回 JSONL 中的一行，解析为字典）。
4. **`chunk_size`**：截取的“块大小”（比如你设的 1000），表示每次从 `reader` 中取 `chunk_size` 条数据。
   
`itertools.islice(reader, chunk_size)` 的核心作用是 **从可迭代对象（这里是 `jsonlines.Reader`）中，按指定长度截取“一块数据”**，避免一次性加载全部数据（尤其适合你 31GB 的超大文件）。

```python
chunk = list(itertools.islice(reader, chunk_size))
```

等价于「从 `jsonlines` 读取器中，一次性取 `chunk_size` 条数据（比如 1000 条），转为列表 `chunk`」，但核心优势是 **惰性读取**：

- 不会把 31GB 文件的所有数据都加载到内存，只加载当前块的 1000 条；
- 读完一块处理完后，再读下一块，内存占用始终控制在小范围（这是处理超大文件的关键）。

### 对比：不用 `islice` 会怎么样？
如果直接写 `for obj in reader:`，会逐行读取所有数据，但你需要“按块处理”（比如每处理 1000 条打印一次进度），就需要自己写计数、判断逻辑：
```python
# 不用 islice 的等效写法（更繁琐）
chunk = []
for obj in reader:
    chunk.append(obj)
    if len(chunk) == chunk_size:
        break  # 凑够一块就停止
```
而 `itertools.islice` 帮你封装了这个“截取指定长度数据”的逻辑，代码更简洁、效率更高（底层是 C 实现，比纯 Python 循环快）。



- 控制内存占用：**每次只加载 1000 条数据，避免内存爆炸；**
- 提升处理效率：批量读取 + 批量处理，比逐行处理（边读边写）更快；
- 简化代码：不用自己写计数、中断逻辑，直接截取块数据。


## 8. sinan

> `Sinan` 是一个**中文友好的智能日期解析工具类**，核心作用是将用户输入的非标准化日期（自然语言 / 模糊格式）**转换为程序可处理的标准化日期**，常用于对话系统、智能表单等需要提取用户日期输入的场景。

```py
from sinan import Sinan

# 测试不同输入的解析结果
test_dates = ["今天", "明天", "下周一", "2025/12/03", "12月3号", "", "3天后"]
for date_str in test_dates:
    result = Sinan(date_str).parse()
    print(f"输入: {date_str} → 输出: {result} (类型: {type(result)})")
```

## 9. uvicorn

用 Uvicorn（一个高性能的 ASGI 服务器）启动 Python Web 应用（通常是 FastAPI 或 Starlette 框架开发的应用）的核心启动命令。

```py
if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8009, workers=1)
```
### FastAPI

```py
# main.py（你的应用主文件）
from fastapi import FastAPI

# 创建 app 实例（就是 uvicorn.run() 中传入的 app）
app = FastAPI()

# 定义接口示例
@app.get("/")
async def root():
    return {"message": "Hello World"}
```


### typing

```py
# usage 1
from typing import Optional

def say_hello(name: Optional[str] = None) -> str:
    return None

# usage 2
from typing import Dict, Any, Optional

task_store: Dict[str, Dict[str, Any]] = {}

class TaskStatus(BaseModel):
    task_id: str
    status: str
    result: Optional[float] = None
    error: Optional[str] = None
```

### pydantic

```py
from pydantic import BaseModel

# BaseModel 常用于返回结构化数据的类的定义中
class TaskStatus(BaseModel):
    task_id: str
    status: str
    result: Optional[float] = None
    error: Optional[str] = None

# --------------------------
# 3. JSON-RPC 2.0接口实现（A2A通信层）
# --------------------------
class RPCRequest(BaseModel):
    jsonrpc: str = "2.0"
    method: str
    params: Dict[str, Any]
    id: Optional[str] = None

class RPCResponse(BaseModel):
    jsonrpc: str = "2.0"
    result: Optional[Any] = None
    error: Optional[Dict[str, Any]] = None
    id: Optional[str] = None


# --- 2. Define Schemas ---

# Input schema used by both agents
class CountryInput(BaseModel):
    country: str = Field(description="The country to get information about.")

# Output schema ONLY for the second agent
class CapitalInfoOutput(BaseModel):
    capital: str = Field(description="The capital city of the country.")
    # Note: Population is illustrative; the LLM will infer or estimate this
    # as it cannot use tools when output_schema is set.
    population_estimate: str = Field(description="An estimated population of the capital city.")
```

### logging

```py
import logging

# 配置日志（方便看到回调执行）
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


logger.info("=== 触发 before_tool_callback 工具护栏 ===")
logger.info(f"即将调用工具: {tool.name}")
```


### asyncio

> 这是学习异步编程的一个核心知识点。

```py
import asyncio

async def call_agent_async():
    return None

# asyncio.run() 的参数，是传入一个函数，并加()，代表自动执行里面的异步函数
asyncio.run(call_agent_async())


# 简单示例一:
import asyncio

# 定义一个异步函数
async def main():
    print("开始执行异步任务")
    await asyncio.sleep(1)  # 模拟耗时操作（非阻塞）
    print("异步任务执行完成")

# 启动异步程序的主入口
asyncio.run(main())
```

#### 总结
1. `asyncio.run()` 是异步程序的**主入口函数**，负责启动并管理事件循环的完整生命周期。
2. 它简化了异步编程流程，替代了 Python 3.7 前手动创建/运行/关闭事件循环的繁琐操作。
3. 核心规则：一个程序中通常只调用一次，传入协程对象，可通过普通 `try/except` 捕获异步代码中的异常。




### dotenv 使用

> 该包的核心作用是从 `.env` 文件加载环境变量，避免硬编码敏感信息。

```py
# !pip install python-dotenv
from dotenv import load_dotenv
load_dotenv()
```


### uvicorn

```py
import uvicorn
# 运行在localhost:8000，生产环境需配置HTTPS
uvicorn.run(app, host="0.0.0.0", port=8000)
```

### fastAPI

```py
from fastapi import FastAPI

app = FastAPI()
```

### 异步，async await

```py
async def call_agent_async(query):
    return None

async def main():
    await call_agent_async("Calculate the value of (5 + 7) * 3")
    await call_agent_async("What is 10 factorial?")

# Execute the main async function
try:
    asyncio.run(main())
except RuntimeError as e:
    print(e)
```


### json

```py
# 用于打印字典格式的输出
import json

{json.dumps(CapitalInfoOutput.model_json_schema(), indent=2)}

try:
    # Attempt to parse and pretty print if it's JSON
    parsed_output = json.loads(stored_output)
    print(json.dumps(parsed_output, indent=2))
except (json.JSONDecodeError, TypeError):
        # Otherwise, print as string
    print(stored_output)
print("-" * 30)
```

- 个人总结，很多操作，需要用到 try except 自动捕获异常