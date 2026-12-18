要计算出**问答准确率提升 3.7%** 这个量化结果，

> 核心是通过对比实验：在「数据优化前」和「数据优化后」

1. 分别测试**相同的问答测试集**，
2. 统计准确率，
3. 再计算差值

一、核心逻辑

1. **准备标注好的测试集**：包含若干条真实用户 Query + 标准答案（Ground Truth），这是计算准确率的基准。
2. **定义准确率计算规则**：明确 “回答正确” 的判定标准（如完全匹配、语义匹配、关键词匹配）。
3. **对比实验**：
    - 实验组：使用「Query 纠错 + 改写 + 扩展 + PDF 数据 DeepSeek 清洗」后的 RAG 系统；
    - 对照组：**使用原始未优化数据的 RAG 系统**。
4. **统计并计算提升率**：(实验组准确率 - 对照组准确率) = 提升百分比（如 3.7%）。


二、关键前提

1. **测试集要求**

- 数量：**建议≥100 条**（样本太少会导致结果波动大）；
- 覆盖度：包含`常见 Query`、`边缘 Case`、`易解析错误的 PDF 相关 Query`；
- 标注：每条 Query 对应明确的 “标准答案”（可是文本、关键词列表、答案区间）。

2. **准确率判定规则（可选其一，按需调整）**

| 判定方式 | 适用场景                | 示例                                  |
| :------- | :---------------------- | :------------------------------------ |
| 完全匹配 | 答案固定（如事实性问题）| 回答文本与 Ground Truth 完全一致      |
| 语义匹配 | 答案灵活（如解释类问题）| 用 CosEmbedding/BERT 计算语义相似度≥0.8 |
| 关键词匹配 | 答案包含核心信息        | 回答包含 Ground Truth 中 80% 以上关键词 |


三、代码实现框架

1. 安装依赖

```py
# 基础依赖
pip install pandas numpy scikit-learn
# 语义匹配可选（如用BERT计算相似度）
pip install sentence-transformers
```

2. 核心代码
```py
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer, util

# ===================== 1. 配置参数 =====================
# 加载语义匹配模型（用于语义级准确率判定）
semantic_model = SentenceTransformer('all-MiniLM-L6-v2')
# 测试集路径（需提前准备，格式：query, ground_truth）
TEST_SET_PATH = "qa_test_set.csv"
# 准确率判定阈值（语义匹配时使用）
SEMANTIC_THRESHOLD = 0.8

# ===================== 2. 加载测试集 =====================
def load_test_set(path):
    """加载标注好的问答测试集"""
    df = pd.read_csv(path)
    # 去重、过滤空值
    df = df.dropna(subset=['query', 'ground_truth']).drop_duplicates(subset=['query'])
    return df.to_dict('records')

test_set = load_test_set(TEST_SET_PATH)
print(f"测试集加载完成，共{len(test_set)}条样本")

# ===================== 3. 定义准确率判定函数 =====================
def is_answer_correct(pred_answer, ground_truth, judge_type="semantic"):
    """
    判断回答是否正确
    :param pred_answer: RAG系统生成的回答
    :param ground_truth: 标准答案
    :param judge_type: 判定类型：exact（完全匹配）/ semantic（语义匹配）/ keyword（关键词匹配）
    :return: True/False
    """
    if pd.isna(pred_answer) or pred_answer.strip() == "":
        return False
    
    # 1. 完全匹配
    if judge_type == "exact":
        return pred_answer.strip() == ground_truth.strip()
    
    # 2. 语义匹配（推荐）
    elif judge_type == "semantic":
        # 计算语义相似度
        emb1 = semantic_model.encode(pred_answer, convert_to_tensor=True)
        emb2 = semantic_model.encode(ground_truth, convert_to_tensor=True)
        similarity = util.cos_sim(emb1, emb2).item()
        return similarity >= SEMANTIC_THRESHOLD
    
    # 3. 关键词匹配
    elif judge_type == "keyword":
        # 提取关键词（可自定义分词/去停用词）
        pred_keywords = set(pred_answer.strip().split())
        gt_keywords = set(ground_truth.strip().split())
        # 计算关键词覆盖率
        coverage = len(pred_keywords & gt_keywords) / len(gt_keywords) if len(gt_keywords) > 0 else 0
        return coverage >= 0.8

# ===================== 4. 定义RAG问答函数（核心：区分优化前/后） =====================
def rag_answer(query, use_optimized_data=True):
    """
    RAG系统问答逻辑
    :param query: 用户问题
    :param use_optimized_data: 是否使用优化后的数据（True=实验组，False=对照组）
    :return: 生成的回答
    """
    # ---------------- 步骤1：Query处理（优化前/后） ----------------
    if use_optimized_data:
        # 优化后：Query纠错 + 改写 + 扩展（替换为你的实际逻辑）
        corrected_query = correct_query(query)  # 纠错
        rewritten_query = rewrite_query(corrected_query)  # 改写
        expanded_query = expand_query(rewritten_query)  # 扩展
        final_query = expanded_query
    else:
        # 优化前：原始Query
        final_query = query
    
    # ---------------- 步骤2：文档检索（优化前/后） ----------------
    if use_optimized_data:
        # 优化后：使用DeepSeek清洗后的PDF文档库检索
        retrieved_docs = retrieve_docs(final_query, doc_lib="optimized_pdf_lib")
    else:
        # 优化前：使用原始PDF文档库检索
        retrieved_docs = retrieve_docs(final_query, doc_lib="original_pdf_lib")
    
    # ---------------- 步骤3：回答生成 ----------------
    answer = generate_answer(final_query, retrieved_docs)  # 替换为你的LLM生成逻辑
    return answer

# ===================== 5. 替换为你的实际业务函数（需自定义） =====================
def correct_query(query):
    """Query纠错（如基于DeepSeek/拼写检查）"""
    # 示例：替换为你的实际纠错逻辑
    return query  # 临时占位，需替换

def rewrite_query(query):
    """Query改写（如更清晰、更完整）"""
    return query  # 临时占位，需替换

def expand_query(query):
    """Query扩展（如同义词、相关问题）"""
    return query  # 临时占位，需替换

def retrieve_docs(query, doc_lib):
    """文档检索（替换为你的向量库检索逻辑）"""
    return []  # 临时占位，需替换

def generate_answer(query, docs):
    """LLM生成回答（替换为你的LLM调用逻辑）"""
    return ""  # 临时占位，需替换

# ===================== 6. 对比实验：计算准确率 =====================
def calculate_accuracy(use_optimized_data):
    """计算指定模式下的问答准确率"""
    correct_count = 0
    total_count = len(test_set)
    
    for sample in test_set:
        query = sample['query']
        ground_truth = sample['ground_truth']
        
        # 调用RAG获取回答
        pred_answer = rag_answer(query, use_optimized_data=use_optimized_data)
        
        # 判断是否正确
        if is_answer_correct(pred_answer, ground_truth, judge_type="semantic"):
            correct_count += 1
    
    accuracy = (correct_count / total_count) * 100  # 转为百分比
    return accuracy

# 计算优化前准确率（对照组）
accuracy_before = calculate_accuracy(use_optimized_data=False)
# 计算优化后准确率（实验组）
accuracy_after = calculate_accuracy(use_optimized_data=True)

# 计算提升率
accuracy_improvement = accuracy_after - accuracy_before

# ===================== 7. 输出结果 =====================
print(f"优化前问答准确率：{accuracy_before:.2f}%")
print(f"优化后问答准确率：{accuracy_after:.2f}%")
print(f"问答准确率提升：{accuracy_improvement:.2f}%")  # 最终得到3.7%这类结果
```

四、关键细节说明

1. 如何确保结果可信？

- **多次实验取平均**：单次实验可能受随机因素（如检索 TopK、LLM 随机性）影响，建议重复 3-5 次，取准确率平均值；
- **控制变量**：除了「数据优化」外，其他参数（如检索 TopK、LLM 温度、向量模型）保持一致；
- **分层统计**：可按 Query 类型（如事实类、推理类）、PDF 解析难度（如乱码、格式复杂）分层计算提升率，更精准。

2. 若没有标注好的测试集？
- 手动标注：选取 100-200 条真实用户 Query，`人工标注标准答案`；
- 自动标注（简易版）：对事实性问题，用权威文档中的答案作为 `Ground Truth`；
- 众包标注：通过平台获取标注数据（如 LabelStudio、百度众测）。

3. DeepSeek 数据清洗的代码集成

```py
def clean_pdf_docs_with_deepseek(raw_docs):
    """使用DeepSeek清洗PDF解析后的杂乱文档"""
    cleaned_docs = []
    deepseek_api_key = "你的DeepSeek API密钥"
    for doc in raw_docs:
        # 构造清洗提示词
        prompt = f"""请清洗以下PDF解析后的文本，要求：
        1. 修正解析错误（如乱码、错位、重复内容）；
        2. 整理语句通顺性，删除无意义字符；
        3. 保留核心信息，不丢失关键内容；
        4. 输出清洗后的文本即可。
        
        待清洗文本：{doc}"""
        
        # 调用DeepSeek API
        response = requests.post(
            url="https://api.deepseek.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {deepseek_api_key}"},
            json={
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.1  # 低温度保证稳定性
            }
        )
        cleaned_doc = response.json()["choices"][0]["message"]["content"]
        cleaned_docs.append(cleaned_doc)
    return cleaned_docs
```

五、最终结果验证

假设你的实验结果为：

- 优化前准确率：85.0%
- 优化后准确率：88.7%
- 提升率：3.7%

这就是「问答准确率提升 3.7%」的计算过程，核心是**对比实验** + **标准化的准确率统计**。



总结：核心是**控制变量的对比实验** + **明确的准确率判定规则**，

> 代码中需重点落地「Query 优化」「文档清洗」「准确率统计」三个环节，最终通过差值得到提升比例。