## requests

```py
import random
import requests
import pickle

data = pickle.load(open("data/processed_docs/clean_docs.pkl", "rb"))
index = random.sample(range(len(data)), 10)

# requests 发起post 请求， 跟 axios 差不多
response = requests.post(
    URL,
    headers=headers,
    data=payload
)
res = response.json()
```

## zip()

![zip()使用](/assets/images/python/zip-use.png)

### enumerate 和 zip 结合使用， 一般是为了取索引

```py
for i, (doc, label) in enumerate(zip(documents, labels)):
    print(f"文档{i+1}: '{doc}' -> 聚类{label}")
```

## pd.DataFrame

```py
import pandas as pd

# 创建一个包含两列的DataFrame：
df = pd.DataFrame({"sentence": split_docs, "label": labels})
```

![pd.DataFrame使用](/assets/images/python/pd-DataFrame.png)

```py
df = pd.DataFrame({'A': [1, 2, 3, 4, 5]})
```

![pd.DataFrame使用](/assets/images/python/pd-DataFrame-2.png)

```py
df['B'] = np.where(df['A'] > 3, 'High', 'Low')
```

![pd.DataFrame使用](/assets/images/python/pd-DataFrame-3.png)

## groupBy 分组

```py
result = (df.groupby("label", sort=True)['sentence']
          .agg(lambda x: " ".join(x))
          .to_dict())
```

分解步骤：

```Text
1. df.groupby("label", sort=True): 按聚类标签分组

- sort=True: 对分组结果按标签排序

2. ['sentence']: 选择要操作的列
3. .agg(lambda x: " ".join(x)): 对每个分组应用聚合函数

- lambda x: " ".join(x): 将每个分组中的所有句子用空格连接成一个字符串

4. .to_dict(): 将结果转换为字典格式
```

**总结：这两行代码的作用是将聚类后的句子按标签分组，并将同一聚类中的句子合并成完整的文本段落，便于后续处理或分析。**


## range(start, stop, step)` 有三个参数：

```py
for i in range(1, 3):
    print(i)
```


