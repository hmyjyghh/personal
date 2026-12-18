## langchain Agent

### 一、核心思想：从“工具”到“大脑”

- **传统的链式调用 (Chain)**：像是**一条自动化流水线**。你预先设计好固定的步骤，比如：查询 -> 检索 -> 合成答案。对于确定性的任务非常高效，但缺乏灵活性。如果任务超出预设流程，它就会失败。
- **智能体 (Agent)**：像是**一个配备了工具和思考能力的人脑（LLM）**。
  - 你告诉它一个目标（比如“帮我分析一下公司Q3的销售数据并总结成PPT”），它会自己**思考**需要做什么、使用什么工具、按什么顺序执行，并能处理意外情况。

**核心概念**：Agent 是一个由大语言模型驱动的**决策系统**。它的核心能力是**使用工具**。LLM 作为代理的“大脑”，负责推理、规划和决策，而工具则是它完成任务所依赖的外部手段。

---

### 二、Agent 的关键组成部分

一个典型的 Agent 由以下四个核心部分构成：

#### 1. **代理（Agent）本身：决策逻辑**
这是核心，它定义了 LLM 如何根据当前状态决定下一步行动。LangChain 提供了多种类型的代理，适用于不同场景：

- **Zero-shot ReAct Agent**：最常用的一种。它只根据当前提示词（Prompt）进行推理，不记忆之前的操作步骤。适合单一任务。
- **Conversational Agent**：专为对话设计，它保留了聊天历史，能处理多轮交互中的上下文。
- **Self-ask with Search Agent**：一种特殊设计，擅长通过不断自问自答来分解复杂问题，通常与搜索引擎配合使用。
- **ReAct Document Store Agent**：专门为在文档库中寻找答案而优化。

#### 2. **工具（Tools）：执行能力**
工具是 Agent 可以调用的函数。它们是与外部世界交互的接口。任何能力都可以被封装成一个工具。例如：

- **搜索引擎**：`GoogleSearchAPIWrapper`
- **计算器**：一个简单的数学计算函数
- **Python 解释器**：执行代码来验证或计算复杂公式
- **数据库查询器**：执行 SQL 查询
- **自定义 API**：调用公司内部的任何 API

#### 3. **工具包（Toolkits）：工具的集合**
将完成一个特定领域任务所需的一组工具打包在一起。例如，一个“SQL 工具包”可能包含：`sql_db_query`, `sql_db_schema`, `sql_db_list_tables` 等工具。

#### 4. **代理执行器（Agent Executor）：运行时环境**
这是驱动 Agent 运行的“引擎”。它负责：
- 调用 Agent 进行决策。
- 执行 Agent 选择的工具。
- 将工具的执行结果返回给 Agent，作为下一步决策的上下文。
- 处理错误、控制循环、防止无限循环。

---

### 三、Agent 的工作流程（ReAct 框架）

最经典的 Agent 工作模式是 **ReAct**，即 **Reason（推理）** + **Act（行动）**。

假设我们有一个问题：**“埃隆·马斯克的公司特斯拉目前股价是多少？换算成人民币是多少？”**

Agent 的工作流程如下：

1.  **输入问题**：将问题传递给 Agent。
2.  **思考（Reason）**：LLM 分析问题，并规划步骤。
    *   *想法*：要回答这个问题，我需要先获取特斯拉的当前股价（美元），然后找到当前的美元对人民币汇率，最后进行换算。
3.  **行动（Act）**：LLM 决定调用哪个工具，并生成调用参数。
    *   *行动*：调用 `stock_price` 工具，参数为 `"TSLA"`。
4.  **观察（Observe）**：Agent 执行器执行工具，并获得结果。
    *   *观察*：`TSLA 股价为 250.00 美元`。
5.  **再思考（Reason）**：LLM 结合上一步的观察，进行下一步推理。
    *   *想法*：好的，我拿到了股价是 250 美元。现在我需要获取汇率。
6.  **再行动（Act）**：LLM 决定调用下一个工具。
    *   *行动*：调用 `currency_exchange` 工具，参数为 `{"from": "USD", "to": "CNY"}`。
7.  **再观察（Observe）**：Agent 执行器再次执行工具。
    *   *观察*：`1 美元 = 7.25 人民币`。
8.  **最终思考与回答**：LLM 认为已经获得了所有必要信息，不再调用工具，而是直接合成最终答案。
    *   *最终答案*：特斯拉当前股价为 250.00 美元。根据当前汇率（1 USD = 7.25 CNY），换算成人民币大约是 1812.50 元。

---

### 四、代码示例：创建一个简单的 Agent

下面我们用一个具体的代码示例来演示如何创建一个能回答上述问题的 Agent。

```python
# 首先安装必要的库
# !pip install langchain-openai langchain langchain-community

import os
from langchain.agents import AgentType, initialize_agent, Tool
from langchain_openai import ChatOpenAI
from langchain.utilities import GoogleSearchAPIWrapper
from langchain.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

# 设置OpenAI API Key
os.environ["OPENAI_API_KEY"] = "你的OpenAI API Key"

# 1. 定义自定义工具：汇率换算（这里用模拟函数代替真实API）
class CurrencyConversionInput(BaseModel):
    amount: float = Field(description="要换算的金额")
    from_currency: str = Field(description="原货币代码，如 USD")
    to_currency: str = Field(description="目标货币代码，如 CNY")

class CurrencyConversionTool(BaseTool):
    name = "currency_converter"
    description = "用于将一种货币换算成另一种货币。输入应包含金额、原货币和目标货币。"
    args_schema: Type[BaseModel] = CurrencyConversionInput

    def _run(self, amount: float, from_currency: str, to_currency: str):
        # 模拟汇率数据（实际应用中应调用真实API）
        exchange_rates = {
            "USD_CNY": 7.25,
            "EUR_CNY": 7.80,
        }
        key = f"{from_currency}_{to_currency}"
        rate = exchange_rates.get(key)
        if rate:
            converted_amount = amount * rate
            return f"{amount} {from_currency} = {converted_amount:.2f} {to_currency} (汇率: {rate})"
        else:
            return f"找不到从 {from_currency} 到 {to_currency} 的汇率信息。"

# 2. 初始化LLM（使用GPT-3.5-turbo，因为它足够智能且成本较低）
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# 3. 定义工具列表
tools = [
    # 工具1：谷歌搜索（需要配置GOOGLE_API_KEY和GOOGLE_CSE_ID）
    # Tool(
    #     name="google_search",
    #     func=GoogleSearchAPIWrapper().run,
    #     description="用于搜索当前事件或事实信息。"
    # ),
    # 工具2：我们自定义的汇率换算工具
    CurrencyConversionTool(),
    # 工具3：可以再添加一个计算器工具用于数学计算
    Tool(
        name="Calculator",
        func=lambda x: eval(x), # 简单演示，实际应用请使用更安全的计算库
        description="用于执行数学计算，例如：'2 * 3' 或 '250 * 7.25'。"
    )
]

# 4. 初始化Agent
# 使用 ZERO_SHOT_REACT_DESCRIPTION 代理类型，它根据工具的描述来决定使用哪个工具。
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, # 最常用的代理类型
    verbose=True, # 开启详细日志，可以看到Agent的思考过程！
    handle_parsing_errors=True # 优雅地处理解析错误
)

# 5. 运行Agent！
try:
    # 问题1：需要多步推理和工具使用
    result1 = agent.run("如果我有100美元，按照今天的汇率能换成多少人民币？")
    print(f"答案： {result1}")
    print("\n" + "="*50 + "\n")

    # 问题2：涉及计算
    result2 = agent.run("100的平方加上50的三分之一是多少？")
    print(f"答案： {result2}")

except Exception as e:
    print(f"发生错误：{e}")
```

**运行上述代码，当 `verbose=True` 时，你会在控制台看到类似以下的思考过程：**

```
> Entering new AgentExecutor chain...
 我需要将100美元换算成人民币。我应该使用汇率换算工具。
 行动：currency_converter
 行动输入：{"amount": 100, "from_currency": "USD", "to_currency": "CNY"}
 观察：100 USD = 725.00 CNY (汇率: 7.25)
 思考：我已经得到了换算结果。
 最终答案：100美元按照今天的汇率（1美元=7.25人民币）可以兑换成725.00元人民币。

> Finished chain.
答案： 100美元按照今天的汇率（1美元=7.25人民币）可以兑换成725.00元人民币。
```

### 五、总结：Agent 的优势与挑战

**优势：**
1.  **强大灵活**：能够完成需要多步骤、动态决策的复杂任务。
2.  **扩展性强**：通过工具，LLM 的能力被无限扩展，可以操作现实世界中的各种系统。
3.  **自动化**：将复杂工作流自动化，减少人工干预。

**挑战与注意事项：**
1.  **延迟与成本**：每一步都需要调用LLM，可能比Chain慢且贵。
2.  **可靠性**：LLM可能做出错误的决策或生成错误的工具参数，需要完善的错误处理。
3.  **安全性**：让LLM自主调用工具存在潜在风险，必须严格控制工具的权限。
4.  **调试复杂**：由于决策路径不确定，调试比固定的Chain更困难。

**LangChain Agent 是将 LLM 从一個“无所不知但无能为力”的百科全书，转变为一个“善于规划并动手执行”的智能助手的关键技术。** 

- 在选择使用 Chain 还是 Agent 时，一个简单的原则是：如果任务流程是固定的，用 Chain；
- 如果任务需要动态规划和工具使用，就用 Agent。

---


### 1. langchain Agent的概念?

- 是一个基于大模型的智能体，它可以根据用户的输入，生成符合用户需求的文本
- 它的核心思想是，将大模型的能力，与用户的输入，进行结合，生成符合用户需求的文本
- 它的劣势是，它的计算复杂度较高

### 2. 核心概念

- Agent 是一个由大语言模型驱动的决策系统。
- 它的核心能力是使用工具。
- LLM 作为代理的“大脑”，负责推理、规划和决策，而工具则是它完成任务所依赖的外部手段。

> 核心逻辑

感知-->决策-->执行

### 3. 关键特性

1. 自主性
2. 工具调用能力
3. 记忆与反馈


## LangChain Memory

### 1. from langchain.memory import ConversationBufferMemory


langchain 中 ConversationBufferMemory  这个类的作用

1. 记忆对话历史

`ConversationBufferMemory` 就像一个"对话记录本"，它会自动保存用户和AI之间的所有对话记录。

2. 提供对话上下文

当进行新的对话时，内存会将历史记录作为上下文提供给LLM：


### 2. from langchain.agents import AgentType, initialize_agent, Tool

1. `initialize_agent` 这个函数的使用





# langchain.agent

> from langchain.agents import AgentType, initialize_agent, Tool

我来详细解释这些函数的作用，并提供版本信息。

## 1. `AgentType` - Agent类型枚举

### 作用：
定义不同类型的Agent策略，每种类型对应不同的推理和执行方式。

### 常用的AgentType：

```python
from langchain.agents import AgentType

# 主要类型示例：
print(AgentType.ZERO_SHOT_REACT_DESCRIPTION)        # "zero-shot-react-description"
print(AgentType.OPENAI_FUNCTIONS)                   # "openai-functions"
print(AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION) # "structured-chat-zero-shot-react-description"
print(AgentType.CONVERSATIONAL_REACT_DESCRIPTION)   # "conversational-react-description"
```

### 各种类型的特点：

| AgentType | 特点 | 适用场景 |
|-----------|------|----------|
| `ZERO_SHOT_REACT_DESCRIPTION` | 零样本学习，基于工具描述 | 简单任务，无记忆 |
| `OPENAI_FUNCTIONS` | 使用OpenAI函数调用 | 与OpenAI模型配合最佳 |
| `STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION` | 支持结构化输入 | 复杂任务，需要严格格式 |
| `CONVERSATIONAL_REACT_DESCRIPTION` | 支持对话记忆 | 多轮对话场景 |

## 2. `Tool` - 工具类

### 作用：
将函数封装成Agent可以调用的工具。

### 基本用法：
```python
from langchain.tools import Tool
from pydantic import BaseModel, Field

# 定义输入参数模型
class CalculatorInput(BaseModel):
    expression: str = Field(description="数学表达式，如 '2 + 2'")

# 创建工具函数
def calculator(expression: str) -> str:
    """执行数学计算"""
    try:
        result = eval(expression)
        return f"结果: {result}"
    except Exception as e:
        return f"计算错误: {e}"

# 创建Tool实例
calc_tool = Tool(
    name="Calculator",
    description="用于执行数学计算",
    func=calculator,
    args_schema=CalculatorInput  # 可选：定义参数格式
)
```

### Tool参数说明：
```python
Tool(
    name="工具名称",           # 工具标识
    description="工具描述",    # Agent根据描述选择工具
    func=工具函数,            # 实际执行的函数
    args_schema=参数模型,     # 可选：参数验证
    return_direct=False       # 是否直接返回结果
)
```

## 3. `initialize_agent` - 初始化Agent

### 作用：
将LLM、工具、记忆等组件组合成一个可用的Agent。

### 基本用法：
```python
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
from langchain_openai import ChatOpenAI

# 1. 准备组件
llm = ChatOpenAI(model="gpt-3.5-turbo")
tools = [calc_tool, search_tool, ...]  # 工具列表
memory = ConversationBufferMemory()    # 记忆组件

# 2. 初始化Agent
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.OPENAI_FUNCTIONS,  # Agent类型
    memory=memory,                     # 可选：记忆
    verbose=True,                      # 是否显示详细过程
    handle_parsing_errors=True,        # 是否处理解析错误
    max_iterations=5,                  # 最大迭代次数
    early_stopping_method="generate"   # 停止条件
)
```

### 完整参数示例：
```python
agent = initialize_agent(
    tools=tools,                           # 工具列表
    llm=llm,                              # 语言模型
    agent=AgentType.OPENAI_FUNCTIONS,     # Agent策略类型
    memory=memory,                        # 记忆组件
    verbose=True,                         # 详细日志
    handle_parsing_errors=True,           # 错误处理
    max_iterations=3,                     # 防止无限循环
    early_stopping_method="generate",     # 停止方法
    agent_kwargs={                        # Agent额外参数
        'prefix': '你是一个助手...',      # 系统提示词
        'suffix': '开始任务...',         # 结束提示词
        'format_instructions': '...'      # 格式指令
    }
)
```

## 4. 版本信息

### `initialize_agent` 所在的LangChain版本：

**主要版本演进：**

| 版本范围 | 特点 | `initialize_agent` 状态 |
|----------|------|------------------------|
| **< 0.1.0** (早期版本) | 实验性API | 存在但不稳定 |
| **0.1.x** | 正式发布 | 稳定可用 |
| **≥ 0.2.0** | 模块化重构 | 仍然存在，但推荐新方法 |

### 当前推荐的使用方式：

```python
# 方式1：传统的initialize_agent（仍然可用）
from langchain.agents import initialize_agent

# 方式2：新的推荐方式（LangChain ≥ 0.2.0）
from langchain.agents import create_openai_functions_agent
from langchain.agents import AgentExecutor

# 创建Agent
agent = create_openai_functions_agent(llm, tools, system_message)
# 创建执行器
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
```

### 检查你的LangChain版本：
```python
import langchain
print(f"LangChain版本: {langchain.__version__}")

# 安装特定版本
# pip install langchain==0.1.0
# pip install langchain>=0.2.0
```

## 5. 完整工作示例

```python
from langchain.agents import initialize_agent, AgentType, Tool
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
import pandas as pd

# 1. 准备数据
df = pd.read_csv("titanic.csv")

# 2. 创建工具
def data_summary(query: str) -> str:
    """数据统计摘要工具"""
    numeric_cols = df.select_dtypes(include=['number']).columns
    summary = df[numeric_cols].describe()
    return f"统计摘要:\n{summary}"

summary_tool = Tool(
    name="DataSummary",
    description="获取数据的统计摘要",
    func=data_summary
)

# 3. 初始化Agent
llm = ChatOpenAI(model="gpt-3.5-turbo")
tools = [summary_tool]
memory = ConversationBufferMemory()

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.OPENAI_FUNCTIONS,
    memory=memory,
    verbose=True
)

# 4. 使用Agent
result = agent.run("请分析数据的统计特征")
print(result)
```

## 总结

- **`AgentType`**: 定义Agent的推理策略类型
- **`Tool`**: 将函数封装成Agent可调用的工具
- **`initialize_agent`**: 核心函数，将各个组件组合成可用的Agent
- **版本**: `initialize_agent` 在 LangChain 0.1.x 和 0.2.x 中都可用，但新版本推荐使用更模块化的方式

这些组件共同构成了LangChain Agent框架的核心，让你能够创建智能的、可工具调用的AI助手。



> `initialize_agent` 虽然在新版本里依旧可以用，但推荐新方法：`create_openai_functions_agent`






## 如何使用langchain 的各个核心组件

> 该从哪里导入

```py
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.llms import LLM
from langchain_core.embeddings import Embeddings
from langchain_core.vectorstores import VectorStoreRetriever
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_chat_models import ChatOpenAI
from langchain_openai import ChatOpenAI
from langchain_embeddings import HuggingFaceEmbeddings
from langchain_vectorstores import Chroma
from langchain_hub import pull

from langchain.agents import create_openai_functions_agent, AgentExecutor, AgentType
from langchain.tools import Tool
from langchain.memory import ConversationBufferMemory

```



##  注意langchain 不同版本，`initialize_agent` 函数的参数可能会有差异，建议查看对应版本的文档。

> 不同版本，可能缺少某些核心组件， 建议查看对应版本的文档。

eg:

### 版本兼容性对照表

| LangChain版本 | 导入方式 | 状态 |
|--------------|----------|------|
| **< 0.0.340** | `from langchain_experimental.agents import...` | ✅ 可用 |
| **0.0.340 - 0.0.350** | `from langchain_experimental.agents import...` | ✅ 可用 |
| **≥ 0.1.0** | `from langchain.agents import create_pandas_dataframe_agent` | ✅ 推荐 |
| **≥ 0.2.0** | `from langchain_experimental.agents import...` | ❌ 已移除 |



## 查看langchain 版本


```python
import langchain
print(f"LangChain版本: {langchain.__version__}")
```

## 使用： create_openai_functions_agent

### 新版本方式
```python
from langchain.agents import create_openai_functions_agent, AgentExecutor
agent = create_openai_functions_agent(llm, tools, prompt)
executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory,
    verbose=True
)
return executor
```


### 提示词模板缺少必需的 agent_scratchpad 变量

这个错误是因为提示词模板缺少必需的 `agent_scratchpad` 变量。以下是修复代码：

## 修复方案

```python
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# 创建包含必需变量的提示词模板
prompt = ChatPromptTemplate.from_messages([
    ("system", self._get_system_prompt()),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad")  # 必需变量
])

agent = create_openai_functions_agent(
    tools=self.tools,
    llm=self.llm,
    prompt=prompt
)
```

## 如果需要支持多轮对话，添加记忆变量：

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", self._get_system_prompt()),
    MessagesPlaceholder(variable_name="chat_history"),  # 记忆变量
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad")  # 必需变量
])
```

## 完整的必需变量模板：

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "系统提示词"),
    MessagesPlaceholder(variable_name="chat_history"),     # 可选：记忆
    ("human", "{input}"),                                  # 必需：用户输入
    MessagesPlaceholder(variable_name="agent_scratchpad")  # 必需：Agent思考过程
])
```

**关键是要包含 `agent_scratchpad` 这个必需的占位符。**



## 使用ReAct agent

Reasoning + Action 推理+行动

`create_react_agent` 是 LangChain 中一个非常强大的工具，它实现了 **ReAct（Reasoning + Acting）** 框架，让 LLM 能够通过"思考-行动"循环来解决问题。

## 🎯 ReAct 代理的核心思想

ReAct 代理通过交替进行：
- **Reasoning（推理）**：分析当前情况，决定下一步行动
- **Acting（行动）**：执行工具调用与环境交互

## 🔧 基本用法

```python
from langchain.agents import create_react_agent
from langchain import hub
from langchain.agents import AgentExecutor
from langchain_community.tools import Tool
from langchain_community.utilities import SerpAPIWrapper
from langchain_openai import ChatOpenAI
import os

# 1. 定义工具
search = SerpAPIWrapper()
calculator = Tool(
    name="Calculator",
    func=lambda x: eval(x),  # 简单计算器
    description="用于数学计算，输入数学表达式如 '2 + 3 * 4'"
)

tools = [
    Tool(
        name="Search",
        func=search.run,
        description="用于搜索当前事件或事实信息"
    ),
    calculator
]

# 2. 获取 ReAct 提示模板
prompt = hub.pull("hwchase17/react")

# 3. 创建 LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# 4. 创建 ReAct 代理
agent = create_react_agent(llm, tools, prompt)

# 5. 创建代理执行器
agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    verbose=True,
    handle_parsing_errors=True
)

# 6. 运行代理
result = agent_executor.invoke({
    "input": "姚明现在的身高是多少？用计算器计算他比普通人高多少厘米？"
})

print(result["output"])
```

## 📝 完整工作流程示例

```python
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub
from langchain_community.tools import Tool
from langchain_openai import ChatOpenAI
from datetime import datetime
import requests
import json

class CustomTools:
    """自定义工具集"""
    
    @staticmethod
    def get_weather(city: str) -> str:
        """获取天气信息（模拟）"""
        weather_data = {
            "北京": "晴，15°C",
            "上海": "多云，18°C", 
            "深圳": "雨，22°C"
        }
        return weather_data.get(city, f"找不到{city}的天气信息")
    
    @staticmethod
    def get_current_time(query: str) -> str:
        """获取当前时间"""
        now = datetime.now()
        return f"当前时间是: {now.strftime('%Y-%m-%d %H:%M:%S')}"
    
    @staticmethod
    def currency_converter(amount: str) -> str:
        """货币转换（模拟）"""
        try:
            amount_num = float(amount)
            return f"{amount_num} 美元 ≈ {amount_num * 7.2:.2f} 人民币"
        except:
            return "请输入有效的金额"

# 创建工具列表
tools = [
    Tool(
        name="GetWeather",
        func=CustomTools.get_weather,
        description="获取城市天气信息，输入格式：'北京'"
    ),
    Tool(
        name="GetTime", 
        func=CustomTools.get_current_time,
        description="获取当前时间，输入格式：'现在几点了'"
    ),
    Tool(
        name="CurrencyConverter",
        func=CustomTools.currency_converter, 
        description="美元转人民币，输入格式：'100'"
    )
]

def create_advanced_react_agent():
    """创建高级 ReAct 代理"""
    
    # 加载 ReAct 提示模板
    prompt = hub.pull("hwchase17/react")
    
    # 创建 LLM
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # 创建代理
    agent = create_react_agent(llm, tools, prompt)
    
    # 创建执行器
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=5,  # 最大迭代次数
        early_stopping_method="generate"  # 提前停止策略
    )
    
    return agent_executor

# 使用代理
def run_examples():
    agent = create_advanced_react_agent()
    
    examples = [
        "现在北京天气怎么样？告诉我当前时间，然后计算100美元等于多少人民币？",
        "先获取上海天气，再告诉我现在的时间",
        "计算50美元能换多少人民币，然后告诉我深圳的天气"
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n{'='*50}")
        print(f"示例 {i}: {example}")
        print(f"{'='*50}")
        
        try:
            result = agent.invoke({"input": example})
            print(f"最终答案: {result['output']}")
        except Exception as e:
            print(f"执行出错: {e}")

if __name__ == "__main__":
    run_examples()
```

## 🎨 自定义提示模板

```python
from langchain.prompts import PromptTemplate

# 自定义 ReAct 提示模板
custom_react_prompt = PromptTemplate(
    template="""你是一个智能助手，能够使用工具解决问题。按照以下格式回答：

问题: {input}

思考: 我需要分析问题并决定使用哪个工具
行动: 工具名称
行动输入: 工具输入
观察: 工具返回的结果

...（这个循环可以重复多次）

思考: 我现在有足够信息回答问题了
最终答案: 最终答案

开始！

问题: {input}
{agent_scratchpad}""",
    input_variables=["input", "agent_scratchpad"]
)

# 使用自定义提示创建代理
custom_agent = create_react_agent(
    llm=llm,
    tools=tools, 
    prompt=custom_react_prompt
)
```

## 🔧 高级配置选项

```python
from langchain.agents import AgentExecutor

def create_robust_react_agent():
    """创建健壮的 ReAct 代理"""
    
    prompt = hub.pull("hwchase17/react")
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    
    agent = create_react_agent(llm, tools, prompt)
    
    # 高级执行器配置
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=8,           # 增加最大迭代次数
        max_execution_time=30,      # 最大执行时间（秒）
        early_stopping_method="generate",
        return_intermediate_steps=True  # 返回中间步骤
    )
    
    return agent_executor

# 使用并分析中间步骤
agent = create_robust_react_agent()
result = agent.invoke({
    "input": "查询北京天气，然后计算如果去旅游需要准备多少预算，假设每天花费100美元，玩3天"
})

print("最终答案:", result["output"])
print("\n中间步骤分析:")
for i, step in enumerate(result.get("intermediate_steps", [])):
    print(f"步骤 {i+1}: {step}")
```

## 🛠️ 错误处理与调试

```python
def safe_agent_invoke(agent, query):
    """安全的代理调用"""
    try:
        result = agent.invoke({"input": query})
        return result["output"]
    except Exception as e:
        return f"代理执行出错: {str(e)}"

# 测试各种边界情况
test_queries = [
    "这是一个简单问题",  # 不需要工具
    "查询不存在的城市天气",  # 工具返回错误
    "计算无效表达式",  # 工具执行错误
    "需要多步推理的复杂问题"  # 正常流程
]

for query in test_queries:
    print(f"\n查询: {query}")
    result = safe_agent_invoke(agent, query)
    print(f"结果: {result}")
```

## 💡 最佳实践建议

### 1. **工具设计原则**
```python
# 好的工具描述
good_tool = Tool(
    name="Weather",
    func=get_weather,
    description="获取指定城市的当前天气情况。输入: 城市名称，如'北京'"
)

# 不好的工具描述  
bad_tool = Tool(
    name="Weather",
    func=get_weather,
    description="天气工具"  # 太模糊
)
```

### 2. **提示工程技巧**
```python
# 在提示中添加领域知识
domain_specific_prompt = prompt.partial(
    domain_knowledge="你是一个旅游助手，专门帮助用户规划旅行。"
)
```

### 3. **性能优化**
```python
# 限制工具调用次数
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    max_iterations=5,  # 避免无限循环
    early_stopping_method="generate"
)
```

## 🎯 典型应用场景

### 1. **数据分析代理**
```python
tools = [
    Tool(name="查询数据库", func=query_db, description="执行SQL查询"),
    Tool(name="数据统计", func=calculate_stats, description="计算统计指标"),
    Tool(name="生成图表", func=generate_plot, description="创建数据可视化")
]

agent = create_react_agent(llm, tools, prompt)
result = agent.invoke({"input": "分析上个月销售数据，找出最畅销的产品并生成趋势图"})
```

### 2. **客户服务代理**
```python
tools = [
    Tool(name="查询订单", func=lookup_order, description="根据订单号查询订单状态"),
    Tool(name="检查库存", func=check_inventory, description="查询产品库存"),
    Tool(name="创建工单", func=create_ticket, description="创建客服工单")
]
```

**总结**：`create_react_agent` 提供了一个强大的框架，让 LLM 能够通过工具使用和环境交互来解决复杂问题。关键是设计好工具集、优化提示模板，并合理配置执行参数。




























































## 代码结构分析

您的代码结构是正确的，分为两个主要部分：

### 1. INDEXING（索引构建）部分 ✅
- **文档加载**: 使用 `WebBaseLoader` 正确加载了网页内容
- **文本分割**: 使用 `RecursiveCharacterTextSplitter` 适当分割文档
- **向量化**: 使用 `HuggingFaceEmbeddings` 和本地模型 `bge-large-zh-v1.5`
- **向量存储**: 使用 `Chroma` 存储向量，创建检索器

### 2. RETRIEVAL and GENERATION（检索与生成）部分 ✅
- **提示词**: 从 LangChain Hub 拉取 RAG 提示模板
- **LLM 配置**: 正确配置了 DeepSeek API
- **处理链**: 构建了标准的 RAG 流程：检索 → 格式化 → 提示 → LLM → 输出解析
- **执行**: 使用 `chain.invoke` 执行处理链，获取模型输出



