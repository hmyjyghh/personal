## 有效的括号

- 这个问题可以通过使用栈来解决。
- 遍历字符串时,如果遇到开括号,则将其推入栈中;如果遇到闭括号,则检查栈顶元素是否是对应的开括号。
- 如果不是,则序列无效; 如果是,则弹出栈顶元素。
- 最终,如果栈为空,则序列有效,否则无效。

```python
class solution:
    def isValid(self, s: str) -> bool:
    # 创建一个栈来存储开括号
    stack = []
    # 创建一个字典来存储括号对
    bracket_map = {')': '(','}': '{',']': '['}

    # 遍历字符串中的每一个字符
    for char in s:
        if char in bracket_map:
        # 如果字符是闭括号，检查栈顶元素是否是对应的开括号
        top_element = stack.pop() if stack else '#'
        if bracket_map[char] != top_element:
            return False
        else:
            # 如果字符是开括号，将其推入栈中
            stack.append(char)

    # 如果栈为空，则所有的括号匹配
    return not stack
```
