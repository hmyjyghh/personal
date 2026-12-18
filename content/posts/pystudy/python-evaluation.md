### Top1 精准意图匹配

> 这段代码的核心逻辑是仅验证排名第一的预测结果是否命中真实标签，因此计算的是 Top-1 准确率

```py
if __name__ == '__main__':
    fd = open("../train/data/intent/test.txt")
    right = 0
    total = 0
    data = fd.readlines()
    for index in tqdm(range(len(data))):
        line = data[index]
        text, label = line.strip().split("\t")
        label = int(label)
        response = get_completion(text)
        # 这段代码的核心逻辑是仅验证排名第一的预测结果是否命中真实标签，因此计算的是 Top-1 准确率，而非 Top-5。
        if int(response["data"].split(",")[0]) == label:
            right += 1
        total += 1
    print("test avg acc@1:", right/total)
```

#### 关键判断逻辑
```python
if int(response["data"].split(",")[0]) == label:
    right += 1
```
- 代码只取 `response["data"]` 按逗号分割后的**第一个元素**（索引0），将其转为整数后与真实标签 `label` 比较；
- 只有当**第一个预测结果**与真实标签完全一致时，才判定为“正确（right +=1）”；
- Top-1 准确率的定义正是「模型排名第一的预测结果命中真实标签的比例」，这与代码逻辑完全匹配。

### Top5 召回意图准确率

Top-5 准确率需要满足：**真实标签出现在模型返回的前5个预测结果中**，代码需具备以下特征（当前代码均无）：
- 读取模型返回的前5个预测结果（如 `response["data"].split(",")[:5]`）；
- 判断真实标签是否在这5个结果中（如 `if label in [int(x) for x in 前5个结果]`）；
- 只要命中前5个中的任意一个，即判定为正确。


- 如果要改为 Top-5 准确率，需修改判断逻辑：

```python
# 示例：Top-5 准确率修改
pred_list = [int(x) for x in response["data"].split(",")[:5]]  # 取前5个预测结果
if label in pred_list:  # 真实标签在前五中即正确
    right += 1
```

#### 修改后完整代码

```py
if __name__ == '__main__':
    fd = open("../train/data/intent/test.txt")
    right = 0
    total = 0
    data = fd.readlines()
    for index in tqdm(range(len(data))):
        line = data[index]
        text, label = line.strip().split("\t")
        label = int(label)
        response = get_completion(text)
        # print(text, response)
        # if int(response["data"].split(",")[0]) == label:
        #     right += 1
        # total += 1
        # 示例：Top-5 准确率修改
        pred_list = [int(x) for x in response["data"].split(",")[:5]]  # 取前5个预测结果
        if label in pred_list:  # 真实标签在前五中即正确
            right += 1
        total += 1
    print("test avg acc@1:", right/total)
```