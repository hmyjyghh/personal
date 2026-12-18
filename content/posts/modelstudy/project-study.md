## 混合检索

混合检索的优势：将 BM25 的稀疏向量、BGE-M3 的稀疏向量与 Qwen3 Embedding 的稠密检索相结合，可以充分发挥各自的优势。

- BM25 的稀疏向量基于统计信息，具有较好的可解释性，能快速定位关键词。
- BGE-M3 的稀疏向量利用神经网络捕捉语义，对上下文相关性的理解更深入。
- Qwen3 Embedding 的稠密向量则能从整体语义层面进行精准匹配。

三者结合可以在不同层面上理解文本，提高检索的准确性和召回率，适用于各种复杂的信息检索场景。

## 根据简历去学习

1. Milvus 向量数据库, 检索原理，聚类算法
2. BM25、Dense(稠密)、Sparse(稀疏) 检索或召回
3. RAG 技术点使用 +  评测框架(RAGAS) 框架的使用
4. vLLM 框架 使用 + 原理
5. 阶段4，作业题
6. 简历
- LLM
- Function Calling
- 多轮对话
- Agent 或者  MCP协议，利用MCP完成对第三方内容服务，eg: 音乐、天气、数据库等调用

7. MCP、Function Calling
8. Agent
9. RRF算法


TTS 是 Text-to-Speech（文本转语音）的缩写，指将文字信息转换为语音的技术。在这个场景中，就是依据工具调用获取的结果（如音乐、天气、数据库等信息），把文字内容转化为语音形式进行回复，实现从文本到语音的输出，让用户可以通过听觉接收信息。


MCP, 是模型上下文协议，简单来说，MCP就是AI大模型的标准化工具箱


大模型可以利用这些工具与外界互动、获取信息并且完成具体任务

MCP则通过标准化的协议，自动化了这一步骤

MCP服务作为AI与外部工具的中间层
代替人类访问并且操作外部工具

MCP Server, 通常就是运行在本地的一段nodejs 或者 python 程序

大模型通过操作系统的stdio， 也就是标准输入通道调用某个MCP Server， MCP Server接到这些请求之后，通过自己的代码功能或者 使用 API 请求，访问外部工具、完成任务。



MCP协议与function call非常的相似

MCP的优点，在于整合了：之前各家大模型不同的function call的标准， 整合成了一个统一的标准协议

市面上几乎所有的大模型 都可以接入 MCP


1:48, 实战演示：


### 11-04

```py
from sentence_transformers import SentenceTransformer
from sklearn.cluster import AgglomerativeClustering
```

#### 你可以给我讲讲：SentenceTransformer   和  AgglomerativeClustering  这2个函数的用法吗

> 它们通常一起用于文本聚类任务。

## SentenceTransformer

### 基本介绍
SentenceTransformer 是一个专门用于将句子、段落或文档转换为向量表示的模型。

### 基本用法
```python
from sentence_transformers import SentenceTransformer

# 加载预训练模型
model = SentenceTransformer('all-MiniLM-L6-v2')

# 将句子转换为向量
sentences = ["这是一个测试句子", "这是另一个句子"]
embeddings = model.encode(sentences)

print(embeddings.shape)  # (2, 384) - 2个句子，每个384维向量
```

### 常用参数
```python
# 更多编码选项
embeddings = model.encode(
    sentences,
    batch_size=32,           # 批处理大小
    show_progress_bar=True,   # 显示进度条
    convert_to_tensor=True,   # 转换为tensor
    normalize_embeddings=True # 归一化向量
)
```

### 常用预训练模型
- `all-MiniLM-L6-v2`: 轻量级，平衡性能与速度
- `paraphrase-multilingual-MiniLM-L12-v2`: 多语言支持
- `all-mpnet-base-v2`: 高质量，计算量较大

## AgglomerativeClustering

### 基本介绍
层次聚类算法，通过自底向上合并相似的数据点形成聚类。

### 基本用法
```python
from sklearn.cluster import AgglomerativeClustering

# 创建聚类器
clustering = AgglomerativeClustering(
    n_clusters=3,        # 聚类数量
    affinity='cosine',   # 距离度量
    linkage='average'    # 链接方式
)

# 执行聚类
labels = clustering.fit_predict(embeddings)
```

#### scikit-learn 版本变化说明

- **旧版 (<1.4.0)**: 使用 `affinity` 参数
- **新版 (≥1.4.0)**: 使用 `metric` 参数，`affinity` 被弃用

### 主要参数
- `n_clusters`: 聚类数量（如果不确定，可设为None）
- `affinity`: 距离度量方法
  - `cosine`: 余弦距离（适合文本）
  - `euclidean`: 欧氏距离
  - `manhattan`: 曼哈顿距离
- `linkage`: 链接策略
  - `ward`: 最小化方差（只适用于欧氏距离）
  - `average`: 平均距离
  - `complete`: 最大距离
  - `single`: 最小距离

### 自动确定聚类数量
```python
# 不指定聚类数量，通过距离阈值确定
clustering = AgglomerativeClustering(
    n_clusters=None,
    distance_threshold=0.5,  # 距离阈值
    affinity='cosine',
    linkage='average'
)
```

## 完整示例：文本聚类

```python
from sentence_transformers import SentenceTransformer
from sklearn.cluster import AgglomerativeClustering
import numpy as np

# 示例文本数据
documents = [
    "我喜欢吃苹果和香蕉",
    "今天天气真好，适合出去玩",
    "水果对健康很有好处",
    "明天可能要下雨，记得带伞",
    "苹果和香蕉都是常见的水果",
    "户外活动让人心情愉悦",
    "天气预报说今天晴朗",
    "多吃水果可以补充维生素"
]

# 1. 将文本转换为向量
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
embeddings = model.encode(documents)

# 2. 执行层次聚类
clustering = AgglomerativeClustering(
    n_clusters=3,
    affinity='cosine',
    linkage='average'
)

cluster_labels = clustering.fit_predict(embeddings)

# 3. 查看结果
for i, (doc, label) in enumerate(zip(documents, cluster_labels)):
    print(f"聚类 {label}: {doc}")

# 4. 统计每个聚类的文档数量
unique_labels = np.unique(cluster_labels)
for label in unique_labels:
    count = np.sum(cluster_labels == label)
    print(f"聚类 {label} 有 {count} 个文档")
```

## 可视化聚类结果

```python
import matplotlib.pyplot as plt
from sklearn.manifold import TSNE

# 使用t-SNE降维可视化
tsne = TSNE(n_components=2, random_state=42)
embeddings_2d = tsne.fit_transform(embeddings)

plt.figure(figsize=(10, 8))
scatter = plt.scatter(embeddings_2d[:, 0], embeddings_2d[:, 1], 
                     c=cluster_labels, cmap='viridis')
plt.colorbar(scatter)
plt.title('文本聚类可视化')
plt.show()
```

## 应用场景

1. **文档分类**: 将相似文档自动分组
2. **话题发现**: 从大量文本中发现主要话题
3. **推荐系统**: 找到相似内容的项目
4. **数据清洗**: 识别和合并相似的文本条目

这种组合特别适合处理文本数据，因为SentenceTransformer能很好地捕捉语义信息，而层次聚类不需要预先指定聚类数量，可以发现数据中自然的分组结构。