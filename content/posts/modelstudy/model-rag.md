## RAG
### 1. 基本概念

> RAG（Retrieval Augmented Generation）- 检索增强⽣成，顾名思义，通过检索外部数据，增强⼤模型的⽣成效果。

- RAG即检索增强⽣成，**为LLM提供了从某些数据源检索到的信息**，并基于此修正⽣成的答案。
- RAG 基本上是`Search + LLM 提示`，可以通过⼤模型回答查询，并将搜索算法所找到的信息作为⼤模型的上下⽂。
- 查询和检索到的上下⽂都会被注⼊到发送到 LLM 的提示语中。

### 2. RAG系统⼯作流程图解

![RAG系统⼯作流程图解](/assets/images/llm/rag/RAG-1.png)


### 3. RAG系统的搭建流程

![RAG系统搭建流程](/assets/images/llm/rag/RAG-2.png)

### 4. RAG 工作流程拆解
#### 索引（Indexing）

- 索引⾸先清理和提取各种格式的原始数据，如 PDF、HTML、 Word 和 Markdown，然后将其转换为统⼀的纯⽂本格式。
- 为了适应语⾔模型的上下⽂限制，⽂本被分割成更⼩的、可消化的块（chunk）。
- 然后`使⽤嵌⼊模型`将块编码成向量表示，`并存储在向量数据库中`。这⼀步对于在随后的检索阶段实现⾼效的相似性搜索⾄关重要。
- 知识库分割成 chunks，并将 chunks 向量化⾄向量库中


#### 检索（Retrieval）

- 在收到⽤户查询（Query）后，RAG 系统采⽤与索引阶段相同的编码模型将查询转换为向量表示，
- 然后计算索引语料库中查询向量与块向量的相似性得分。该系统优先级和检索最⾼ k （Top-K）块，显示最⼤的相似性查询。
- 这些块随后被⽤作 `prompt` 中的扩展上下⽂。Query 向量化，匹配向量空间中相近的 chunks


### 5. RAG具体实现流程

加载⽂件 => 读取⽂本 => ⽂本分割 =>⽂本向量化 => 输⼊问题向量化 => 在⽂本向量中匹配出与问题向量最相似的 top k 个 => 匹配出的⽂本作为上下⽂和问题⼀起添加到 `prompt` 中 => 提交给 LLM ⽣成回答


### 6. 向量与Embeddings的定义

1. 将⽂本转成⼀组浮点数：每个下标 i ，对应⼀个维度
2. 整个数组对应⼀个 n 维空间的⼀个点，即`⽂本向量`⼜叫 Embeddings
3. 向量之间可以计算距离，距离远近对应`语义相似度`⼤⼩

### 7. ⽂档的加载与切割（基于⽂档的LLM回复系统搭建）

![⽂档的加载与切割](/assets/images/llm/rag/RAG-3.png)


## 为什么需要RAG
### 1. 因为LLM的局限性，所以需要RAG来增强模型的能力

> 将⼤模型应⽤于实际业务场景时会发现，通⽤的基础⼤模型基本⽆法满⾜我们的实际业务需求，主要有以下⼏⽅⾯原因:

- LLM的知识不是实时的，不具备知识更新
- LLM可能不知道你私有的领域/业务知识
- LLM有时会在回答中⽣成看似合理但实际上是错误的信息



### 2. 为什么会⽤到RAG?

1. 提⾼准确性: `通过检索相关的信息`，RAG可以提⾼⽣成⽂本的准确性。
2. 减少训练成本：与需要⼤量数据来训练的⼤型⽣成模型相⽐，`RAG可以通过检索机制`来减少所需的训练数据量，从⽽降低训练成本。
3. 适应性强：RAG模型可以适应新的或不断变化的数据。`由于它们能够检索最新的信息`，因此在新数据和事件出现时，它们能够快速适应并⽣成相关的⽂本。


### 3. RAG 和 Fine-tuning 对比

1. RAG（检索增强⽣成）是把内部的⽂档数据先进⾏embedding，**借助检索先获得⼤致的知识范围答案，再结合prompt给到LLM**，让LLM⽣成最终的答案
2. Fine-tuning（微调）**是⽤⼀定量的数据集**对LLM进⾏局部参数的调整，以期望LLM更加理解我们的业务逻辑，有更好的`zero-shot`能⼒。


## RAG 框架或技术点

### 1. Multi-Query(多查询)

- **查询生成 / 改写**：使用 `LLM` 对用户的初始查询进行改写，**生成多个语义相似但表述不同的查询变体**。
- 这些变体从不同角度诠释原始问题，扩大检索覆盖范围。
- 例如，原始查询是 “气候变化的影响”，生成的查询可能包括 “气候变化的经济后果”, “气候变化与公共健康” 等。

```py
# 多查询，提示词模版设计

template = """You are an AI language model assistant. Your task is to generate five 
different versions of the given user question to retrieve relevant documents from a vector 
database. By generating multiple perspectives on the user question, your goal is to help
the user overcome some of the limitations of the distance-based similarity search. 
Provide these alternative questions separated by newlines. Original question: {question}"""

# 中文解释：你是一个AI语言模型助手。你的任务是生成N个针对给定用户问题的不同版本，从向量中检索相关文档数据库......
```

### 2. Fusion RAG

RAG Fusion（RAG 融合）

包含 `多查询`  +  `RRF`
- 倒数排名融合

> RRF(Reciprocal Rank Fusion)是一种融合多个检索结果列表的算法，**特别适用于混合检索场景**（如结合稠密向量检索和稀疏词频检索）。

> 使用(RRF) 算法合并所有检索结果, 

#### 融合步骤
- 对每个生成的查询进行基于向量的搜索，形成多路搜索召回的list。

1. 为每个排名列表中的结果分配倒数排名分数，分数按 `1/(rank + k)` 计算，其中 `rank` 是文档在列表中的位置，`k` 是一个常量，通常设置为 `60` 效果最佳。
2. 分数累加(倒数排名分数相加)
3. 获得最终的排序, 提高最相关文档在结果列表顶部出现的可能性。

- **提示调整**：在提示中要求 LLM 更重视原始查询，以缓解多查询可能稀释用户原始意图的问题。

### 3. Decomposition

```py
from langchain.prompts import ChatPromptTemplate

# Decomposition
template = """You are a helpful assistant that generates multiple sub-questions related to an input question. \n
The goal is to break down the input into a set of sub-problems / sub-questions that can be answers in isolation. \n
Generate multiple search queries related to: {question} \n
Output (3 queries):"""

# 你是一个能够根据输入问题生成多个相关子问题的有帮助的助手。目标是将输入分解为一组子问题/子问题，这些子问题可以独立回答。
prompt_decomposition = ChatPromptTemplate.from_template(template)
```

### 4. HyDE
```py
# step1 首先就是定义一个生成假设文档的提示词
# HyDE document generation
# 您可以使用这个文档生成提示, 您可以根据您感兴趣的领域任意调整它。
template = """Please write a scientific paper passage to answer the question
Question: {question}
Passage:"""
prompt_hyde = ChatPromptTemplate.from_template(template)

# step2 调用大模型, 得到与我们的问题相关的假设文档部分。
generate_docs_for_retrieval = (
  prompt_hyde | ChatOpenAI(temperature=0) | StrOutputParser() 
)

# Run
question = "What is task decomposition for LLM agents?"
generate_docs_for_retrieval.invoke({"question":question})


# step3 接下来，就是用那个假设性文档，构成链 去使用, 运行检索
retrieval_chain = generate_docs_for_retrieval | retriever
retrieved_docs = retrieval_chain.invoke({"question":question})
retrieved_docs

# retriever, 我们将从索引中获取与`已嵌入的假设文档`相关的文档。
# 得到了一些与该假设文档相关的检索块。

# step4 最后，我们在这里获取我们定义的检索到的文档以及我们的问题。
# 也就是将，查询到相关片段(eg: 这里的retrieved_docs)作为上下文，再次传送给大模型去检索，答案

# 在这里定义我们检索到的文档  和  要询问的问题
template = """Answer the following question based on this context:

{context}

Question: {question}
"""

prompt = ChatPromptTemplate.from_template(template)

final_rag_chain = (
  prompt
  | llm
  | StrOutputParser()
)

final_rag_chain.invoke({"context":retrieved_docs,"question":question})

```

# 检索过程，可以在LangSmith 平台去查看

### 5. Routing

个人理解：根据不同的问题，导航到不同的向量数据库去查询，以便更精准地进行查询。

```py
# step1 
# 假设我们有三个不同的文档,例如Python文档、JS文档、Golang文档
# Data model
class RouteQuery(BaseModel):
  """Route a user query to the most relevant datasource."""

  datasource: Literal["python_docs", "js_docs", "golang_docs"] = Field(
    ...,
    description="Given a user question choose which datasource would be most relevant for answering their question",
  )

# LLM with function call 
llm = ChatOpenAI(model="gpt-3.5-turbo-0125", temperature=0)
structured_llm = llm.with_structured_output(RouteQuery)

# 拥有3个文档源，然后与LLM进行绑定
# 因此, 您可以看到我们对结构化输出所做的工作,基本上是在幕后。即采用对象定义,转换为函数模式并将该函数模式绑定到我们的LLM。


# step2 然后我们调用 Prompt
# Prompt 
system = """You are an expert at routing a user question to the appropriate data source.

Based on the programming language the question is referring to, route it to the relevant data source."""

# 提示词翻译
"""您是将用户问题路由到适当数据源的专家。

根据问题所指的编程语言，将其路由到相关数据源。"""
prompt = ChatPromptTemplate.from_messages(
  [
    ("system", system),
    ("human", "{question}"),
  ]
)

# Define router 
router = prompt | structured_llm

# 因此, 您基本上可以将这个问题与不同的链挂钩,例如,Python的检索器链一, JS的检索器链二, 等等。
# step3 
def choose_route(result):
  if "python_docs" in result.datasource.lower():
    ### Logic here 
    return "chain for python_docs"
  elif "js_docs" in result.datasource.lower():
    ### Logic here 
    return "chain for js_docs"
  else:
    ### Logic here 
    return "golang_docs"

# 所有这有点像路由机制
# 但这实际上是在承担输入问题并将其转换为结构化对象的繁重工作,该结构化对象将输出限制为我们在路由问题中关心的几种输出类型之一。

# 所以,这确实是这一切结合在一起的方式。

# step4
```


## Ragas 评估

**数据准备**：输入 question、contexts、answer，可选 ground truth。
```py
eval_data = [
    {
        "question": "Ragas 的核心指标有哪些？",
        "contexts": ["Ragas 包含 context precision、context recall、faithfulness、answer relevancy 等指标..."],
        "answer": "Ragas 的核心指标包括上下文精确率、上下文召回率、忠实度和答案相关性。",
        "ground_truth": "Ragas 的核心指标包括上下文精确率、上下文召回率、忠实度和答案相关性。"
    }
]
```

### 核心定位与设计理念
- **面向 RAG 全流程**：聚焦检索质量与生成质量两大维度，指标可直接映射到系统组件的优化方向。
- **无参考评估**：减少对人工标注 ground truth 的依赖，通过 LLM 与嵌入模型实现自动验证。
- **可操作**：每个指标都有明确计算逻辑与优化建议，便于落地迭代。

---

### 核心指标体系（0–1 分，越高越好）

| 维度 | 指标 | 定义与计算逻辑 | 优化方向 | 理想阈值 |
| :--- | :--- | :--- | :--- | :--- |
| 检索质量 | Context Precision（上下文精确率） | 检索到的上下文是否均为回答必需，过滤冗余 | 提升检索相关性、去重、过滤噪声 | ≥0.8 |
| 检索质量 | Context Recall（上下文召回率） | 是否完整召回回答所需关键信息 | 优化检索策略、调整 top-k、分块与重排 | ≥0.9 |
| 检索质量 | Context Entity Recall（上下文实体召回率） | 关键实体的召回完整性 | 增强实体抽取、优化向量/关键词检索 | ≥0.9 |
| 生成质量 | Faithfulness（忠实度） | 答案陈述是否可从上下文推断，检测幻觉 | 优化提示词、增加引用、限制幻觉 | ≥0.85 |
| 生成质量 | Answer Relevancy（答案相关性） | 答案对问题的响应程度，是否切题 | 优化提示词、增强问题理解、控制冗余 | ≥0.85 |
| 生成质量 | Answer Correctness（答案正确性） | 与 ground truth 的事实匹配程度（需参考） | 提升检索召回与生成忠实度 | ≥0.8 |
| 综合 | Ragas Score | 综合上述指标的加权得分（可自定义权重） | 全链路协同优化 | ≥0.8 |


### ragas 评估指标

- context_precision: 上下文精确率
- context_recall: 上下文召回率
- faithfulness: 忠实度
- answer_relevancy: 答案相关性

### 评估流程与实现原理
1. **数据准备**：输入 question、contexts、answer，可选 ground truth。
2. **指标计算**：
   - 检索指标：通过嵌入相似度与 LLM 验证上下文相关性与召回完整性。
   - 生成指标：将答案分解为原子陈述，由 LLM 验证是否可从上下文推导（Faithfulness）；通过语义相似度评估 Answer Relevancy。
3. **结果分析**：生成各指标分数与综合 Ragas Score，定位检索或生成环节的瓶颈。

---

### 与传统评估方法的对比
| 特性 | 传统方法（BLEU/ROUGE） | Ragas |
| :--- | :--- | :--- |
| 评估标准 | 文本表面相似度 | 语义理解 + 事实一致性 |
| 参考依赖 | 必须 ground truth | 支持无参考评估 |
| 覆盖维度 | 单一 | 检索—生成全链路多维指标 |
| RAG 适用性 | 低（无法评估检索质量） | 高（针对性设计） |
