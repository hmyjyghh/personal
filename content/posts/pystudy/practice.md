## enumrate

### 枚举

```py
# f.read().split('\n\n')
df = f.read().split('\n\n')

for idx, line in enumerate(df):
    print(line)
    sentence, labels = '', []
    for i, item in enumerate(line.split('\n')):
        print(item, '------------')
        char, tag = item.split(' ')
        sentence += char
        # sentence 是词，tag 是标签
        labels.append(tag) 
"""
['海 O\n钓 O\n比 O\n赛 O\n地 O\n点 O\n在 O\n厦 B-LOC\n门 I-LOC\n与 O\n金 B-LOC\n门 I-LOC\n之 O\n间 O\n的 O\n海 O\n域 O\n。 O', '这 O\n座 O\n依 O\n山 O\n傍 O\n水 O\n的 O\n博 O\n物 O\n馆 O\n由 O\n国 O\n内 O\n一 O\n流 O\n的 O\n设 O\n计 O\n师 O\n主 O\n持 O\n设 O\n计 O\n， O\n整 O\n个 O\n建 O\n筑 O\n群 O\n精 O\n美 O\n而 O\n恢 O\n宏 O\n。 O', '但 O\n作 O\n为 O\n一 O\n个 O\n共 O\n产 O\n党 O\n员 O\n、 O\n人 O\n民 O\n公 O\n仆 O\n， O\n应 O\n当 O\n胸 O\n怀 O\n宽 O\n阔 O\n， O\n真 O\n正 O\n做 O\n到 O\n“ O\n先 O\n天 O\n下 O\n之 O\n忧 O\n而 O\n忧 O\n， O\n后 O\n天 O\n下 O\n之 O\n乐 O\n而 O\n乐 O\n” O\n， O\n淡 O\n化 O\n个 O\n人 O\n的 O\n名 O\n利 O\n得 O\n失 O\n和 O\n宠 O\n辱 O\n悲 O\n喜 O\n， O\n把 O\n改 O\n革 O\n大 O\n业 O\n摆 O\n在 O\n首 O\n位 O\n， O\n这 O\n样 O\n才 O\n能 O\n超 O\n越 O\n自 O\n我 O\n， O\n摆 O\n脱 O\n世 O\n俗 O\n， O\n有 O\n所 O\n作 O\n为 O\n。 O']
"""
# line 的输出结果

"""
钓 O
比 O
赛 O
地 O
点 O
在 O
厦 B-LOC
门 I-LOC
与 O
金 B-LOC
门 I-LOC
之 O
间 O
的 O
海 O
域 O
。 O
"""


```



```js
{
    0: {'sentence': '海钓比赛地点在厦门与金门之间的海域。', 'labels': [[7, 8, '厦门', 'LOC'], [10, 11, '金门', 'LOC']]}, 
    1: {'sentence': '这座依山傍水的博物馆由国内一流的设计师主持设计，整个建筑群精美而恢宏。', 'labels': []}, 
    2: {'sentence': '但作为一个共产党员、人民公仆，应当胸怀宽阔，真正做到“先天下之忧而忧，后天下之乐而乐”，淡化个人的名利得失和宠辱悲喜，把改革大业摆在首位，这样才能超越自我，摆脱世俗，有所作为。', 'labels': []}
}
```



```python
class PeopleDaily:
    def __init__(self, data_file):
        self.data = self.load_data(data_file)
    
    def load_data(self, data_file):
        data = []
        with open(data_file, 'r', encoding='utf-8') as f:
            content = f.read()
            # 按空行分割成不同的句子
            sentences = content.split('\n\n')
            
            for sent in sentences:
                sentence = []
                labels = []
                # 按行分割每个字符和标签
                for line in sent.split('\n'):
                    # 跳过空行或格式不正确的行
                    if not line.strip() or ' ' not in line:
                        continue
                    # 分割字符和标签
                    char, tag = line.split(' ', 1)  # 限制只分割一次，防止标签中包含空格
                    sentence.append(char)
                    labels.append(tag)
                
                if sentence:  # 只添加非空句子
                    data.append((sentence, labels))
        
        return data
```

```py
tag = 'B-LOC'
tag.startswith('B')
# 提取标签的实体类型
# Remove the B- or I-
tag[2:]  'LOC'

```

```js
// 厦 B-LOC B-开始
// 门 I-LOC I-中间
// 金 B-LOC B-开始
// 门 I-LOC I-中间
{0: {'sentence': '海钓比赛地点在厦门与金门之间的海域。', 'labels': [[7, 8, '厦门', 'LOC'], [10, 11, '金门', 'LOC']]}}
// 数据集中包含的实体类型有：{'LOC'}
```


```Text
现在看到完整代码后就清楚了！
问题的关键在于 elif tag.startswith('I') 
分支中的逻辑：当遇到以 I- 开头的标签时，
代码会更新最后一个标签的结束索引（labels[-1][1] = i），
同时拼接字符（labels[-1][2] += char）。
```


```py
# 临时用

str = '钓 O'
# char, tag = str.split(' ')
# print(char, tag)

# for i, item in enumerate(str.split('\n')):
#     print(i, 'item', item)
#     char, tag = item.split(' ')
#     print(char, tag)

# tag = 'B-LOC'
# tag.startswith('B')
# tag[2:]
# 'LOC'

labels = [[7, 7, '厦', 'LOC']]

labels[-1]
# [7, 7, '厦', 'LOC']
```




```py
class PeopleDaily(Dataset):
    def __init__(self, data_file):
        self.data = self.load_data(data_file)
    
    def load_data(self, data_file):
        Data = {}
        categories = set()
        with open(data_file, 'rt', encoding='utf-8') as f:
            # print('start------', f.read().split('\n\n'))
            df = f.read().split('\n\n')
            for idx, line in enumerate(df):
                # print('=' * 10, line)
                if not line:
                    break
                sentence, labels = '', [] 
                for i, item in enumerate(line.split('\n')):
                    # print(item, '------------') 海 O
                    char, tag = item.split(' ')
                    sentence += char
                    # print(char, tag)
                    if tag.startswith('B'):
                        print(char, tag, 'B-开始', i, i)
                        labels.append([i, i, char, tag[2:]]) # Remove the B- or I-
                        categories.add(tag[2:])
                    elif tag.startswith('I'):
                        # i = 8, 门  I-LOC
                        print(char, tag, 'I-中间') 
                        # labels = [[7, 7, '厦', 'LOC']]
                        labels[-1][1] = i
                        labels[-1][2] += char
                Data[idx] = {
                    'sentence': sentence, 
                    'labels': labels
                }
            print(Data)
            print(f'数据集中包含的实体类型有：{categories}')
        return Data

"""
厦 B-LOC B-开始 7 7
门 I-LOC I-中间
金 B-LOC B-开始 10 10
门 I-LOC I-中间
{0: {'sentence': '海钓比赛地点在厦门与金门之间的海域。', 'labels': [[7, 8, '厦门', 'LOC'], [10, 11, '金门', 'LOC']]}}
数据集中包含的实体类型有：{'LOC'}
"""
```


```py
# 临时用，先别删除，多练习python 使用

categories = set()
categories.add('PER')
categories.add('LOC')
categories.add('ORG')
categories

# {'LOC', 'ORG', 'PER'}

# labels = ['B-LOC', 'I-LOC', 'B-LOC', 'I-LOC']
categories = set([label[2:] for label in labels])
```

```py
categories = {'LOC'}
# set集合 转换为列表
list(categories)

# ['LOC']
# 既然是List, 就可以遍历
for c in list(sorted(categories)):
```


```python
# js里面的对象  和  python的字典，有什么区别，是不是很相似

# id2label = {0:'O'}
id2label = {0: 'O', 1: 'B-LOC', 2: 'I-LOC'}

# 字典的话，就有 items() 方法
for k, v in id2label.items():
    print(k, v)

# 0 O
# 1 B-LOC
# 2 I-LOC

```



```python
# 临时用

categories = {'LOC'}
list(categories)

id2label = {0: 'O', 1: 'B-LOC', 2: 'I-LOC'}

id2label.items()

# dict_items([(0, 'O'), (1, 'B-LOC'), (2, 'I-LOC')])

label2id = {v: k for k, v in id2label.items()}
label2id
```


### python 中的`//`

> 最常见于「找数组中间位置」，比如：

```py
# 示例：取数组中间元素
arr = [1, 2, 3, 4, 5]
mid_index = len(arr) // 2  # 5//2=2（索引从0开始，对应元素3）
print(arr[mid_index])  # 输出：3

arr2 = [1, 2, 3, 4]
mid_index2 = len(arr2) // 2  # 4//2=2（对应元素3）
print(arr2[mid_index2])  # 输出：3
```

#### 核心特性：向下取整