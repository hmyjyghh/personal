## 不同的算法知识

### 1. 有效的括号

力扣示例: https://leetcode-cn.com/problems/valid-parentheses/solution/you-xiao-de-gua-hao-by-leetcode-solution/

- 通过以上例子， 先出现的左括号 后匹配 适合用栈
- 把待匹配的推入栈， 匹配的过程就是出栈的过程

```js
var isValid = function (s) {
  let map = {
    '{': '}',
    '(': ')',
    '[': ']',
  }
  let stack = []
  for (let i = 0, len = s.length; i < len; i++) {
    if (map[s[i]]) {
      stack.push(s[i])
    } else if (s[i] !== map[stack.pop()]) {
      // pop() 方法用于删除数组的最后一个元素并返回删除的元素。
      return false
    }
  }
  return stack.length === 0
}

// 验证示例
console.log(isValid('()[]{}'))
console.log(isValid('()'))
console.log(isValid('[]'))
console.log(isValid('{[]}'))
console.log(isValid('(]'))
```

#### 解法二

```js
let isValid = function (s) {
  let stack = [],
    length = s.length
  if (length % 2) return false
  for (let item of s) {
    console.log(item)
    switch (item) {
      case '{':
      case '[':
      case '(':
        stack.push(item)
        break
      case '}':
        if (stack.pop() !== '{') return false
        break
      case ']':
        if (stack.pop() !== '[') return false
        break
      case ')':
        if (stack.pop() !== '(') return false
        break
    }
  }
  return !stack.length
}
```

### 2. 得到一个升序且不重复的数组

已知如下数组，编写一个程序将数组扁平化去并除其中重复部分数据，最终得到一个升序且不重复的数组

```js
var arr = [
	[1, 2, 2],
	[3, 4, 5, 5],
	[6, 7, 8, 9, [11, 12, [12, 13, [14]]]], 10
];

// 使用Set方法去重， flat(Infinity) 扁平化
const newArr = Array.from(new Set(arr.flat(Infinity))).sort((a, b) => {
	return a - b
})
console.log("newArr",newArr)
//newArr (14) [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
```

### 3. 给定一些时间段，要求写一个程序合并有重叠的时间段。

时间段使用二元组 `[a, b]` 表示，其中 `a` 是开始时间，`b` 是结束时间。 `a < b`。

```js
// example 1
// 输入
const intervals = [[1,3],[2,6],[8,10],[15,18]]
// 输出
const res= [[1,6],[8,10],[15,18]]
// 因为 [1, 3] 与 [2, 6]有重叠，他们被合并成 [1, 6].

const merge = function(intervals) {
  if (intervals.length <= 1) return intervals;
  
  // 按开始时间排序
  intervals.sort((a, b) => a[0] - b[0]);
  
  const result = [intervals[0]];
  
  for (let i = 1; i < intervals.length; i++) {
    const current = intervals[i];
    const lastMerged = result[result.length - 1];
    
    // 如果当前区间与最后合并的区间重叠，则合并它们
    if (current[0] <= lastMerged[1]) {
      // 更新最后合并区间的结束时间为两者的最大值
      lastMerged[1] = Math.max(lastMerged[1], current[1]);
    } else {
      // 不重叠，添加到结果数组
      result.push(current);
    }
  }
  
  return result;
};

// 示例测试
const intervals = [[1,3],[2,6],[8,10],[15,18]];
console.log(merge(intervals)); // 输出 [[1,6],[8,10],[15,18]]   
```


### 个人解题小技巧

1. 双层for 循环
```js
for (let i = 0; i < arr.length; i++) {
  for (let j = i + 1; j < arr.length; j++) {
    
  }
}

for (let i=0; i<len; i++) {
  for(j=0; j<len-i-1; j++) {
      
  }
}
```

2. 借助一个临时变量，交换2者的值

```js
let temp = arr[j + 1];
arr[j + 1] = arr[j];
arr[j] = temp;
// 可用解构的写法去替换
[arr[j], arr[j+1]] = [arr[j+1], arr[j]]
```

3. 字符串排序  字符串由 ASCII 码

- 考虑特殊符号
- charCodeAt()，substring(), trim(), split(' ') 使用
- 存索引，特殊符号在字符串中的索引位置， 和 这个特殊符号

```js

let s = []
while(line = await readline()){
  // let s = line.split(' ');
  s.push(line)
  tokens = line.trim().split(' ').map((item)=>Number(item))
}

```