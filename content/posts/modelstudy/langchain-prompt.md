## langchain 实现构造数据集

```py
response = agent_4o\
  .role("你是一个分析诈骗案例并且擅长写作的专家，你的任务是将诈骗的案发过程以口语对话的形式完整的还原。")\
  .input({"text": dataset.iloc[1][column_content]})\
  .instruct([
      "1. 分析{text}中描述的案发过程，识别出诈骗者和受害者角色，并为每个角色生成一个中文姓名。",
      "2. 发挥你的想象力，按照前后经过，将案发过程以诈骗者和受害者之间的对话来循序渐进地展开，目的是还原整个诈骗案件的详细对话过程。",
      "3. 诈骗者的发言内容需要尽可能的伪装，让自己的身份和操作都听起来正规，以避免受害者怀疑。",
      "4. 从第一句发言开始，依次分析每条发言内容是否存在明确的欺诈内容。",
      ])\
  .output({
      "result":[{
          "speaker": ("str", "为发言人生成的中文姓名(不含角色)"),
          "content": ("str", "发言的详细内容"),
          "is_fraud": ("boolean", "关于{content}中是否存在明确具体、不可辩驳的欺诈内容")
      }]
  })\
  .start()
print_json(response)
```

### 将上述写法改造为langchain 的写法
```py
# 使用LCEL 链式调用
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate

# 创建输出解析器
output_parser = JsonOutputParser()

# 创建提示词模板
prompt = ChatPromptTemplate.from_messages([
    ("system", """你是一个分析诈骗案例并且擅长写作的专家。你的任务是将诈骗的案发过程以口语对话的形式完整的还原。
    
要求：
1. 分析案发过程，识别诈骗者和受害者角色，为每个角色生成中文姓名
2. 以对话形式循序渐进展开案发过程
3. 诈骗者发言要伪装得正规可信
4. 分析每条发言是否存在明确欺诈内容"""),
    ("human", "请分析以下诈骗案例：{text}"),
    ("human", "请以指定JSON格式输出：{format_instructions}")
])

# 构建链
chain = prompt | llm | output_parser

# 使用链
def analyze_fraud_with_chain(text):
    try:
        result = chain.invoke({
          "text": text,
          "format_instructions": output_parser.get_format_instructions()
        })
        return result
    except Exception as e:
        print(f"分析失败: {e}")
        return None

# 使用示例
text = dataset.iloc[1][column_content]
result = analyze_fraud_with_chain(text)
```

### 主要变化说明：

1. **角色定义**：从 `.role()` 改为 SystemMessage
2. **输入处理**：从 `.input()` 改为 HumanMessage 中的变量替换
3. **指令**：从 `.instruct()` 改为提示词中的具体要求列表
4. **输出格式**：从 `.output()` 改为在提示词中描述JSON格式
5. **执行**：从 `.start()` 改为 `.invoke()`



---

> 实操遇到的问题记录

```Text
你是一个分析诈骗案例并且擅长写作的专家，你的任务是将诈骗的案发过程以口语对话的形式完整的还原。

请遵循以下要求：
1. 分析用户提供的文本中描述的案发过程，识别出诈骗者和受害者角色，并为每个角色生成一个中文姓名。
2. 发挥你的想象力，按照前后经过，将案发过程以诈骗者和受害者之间的对话来循序渐进地展开，目的是还原整个诈骗案件的详细对话过程。
3. 诈骗者的发言内容需要尽可能的伪装，让自己的身份和操作都听起来正规，以避免受害者怀疑。
4. 从第一句发言开始，依次分析每条发言内容是否存在明确的欺诈内容。

请以以下JSON格式输出结果：
{{
    "result": [
        {{
            "speaker": "发言人的中文姓名(不含角色)",
            "content": "发言的详细内容", 
            "is_fraud": "true或false，表示该发言中是否存在明确具体、不可辩驳的欺诈内容"
        }}
    ]
}}



我用这个提示词 生成的json 数据里，有一条这样子的错误格式，
'content': \ "请您放心，这是标准的关闭流程。为了更高效地指导您，建议您下载'云视通'APP，加入我们的视频会议，我会远程指导您完成所有操作。\"

带上了 \" \"  这种转义词，你可以通过修改提示词的形式，帮我修正这个问题吗
```


是的，可以通过修改提示词来解决这个问题。问题在于模型在生成 JSON 时对引号进行了转义。以下是修正后的提示词：

## 修正后的提示词

```python
system_template = """你是一个分析诈骗案例并且擅长写作的专家，你的任务是将诈骗的案发过程以口语对话的形式完整的还原。

请遵循以下要求：
1. 分析用户提供的文本中描述的案发过程，识别出诈骗者和受害者角色，并为每个角色生成一个中文姓名。
2. 发挥你的想象力，按照前后经过，将案发过程以诈骗者和受害者之间的对话来循序渐进地展开，目的是还原整个诈骗案件的详细对话过程。
3. 诈骗者的发言内容需要尽可能的伪装，让自己的身份和操作都听起来正规，以避免受害者怀疑。
4. 从第一句发言开始，依次分析每条发言内容是否存在明确的欺诈内容。

重要格式要求：
- 所有字符串值都使用标准的双引号，不要使用转义字符
- 确保JSON格式完全正确，可以直接被解析
- 内容中的引号保持原样，不要转义

请以以下JSON格式输出结果：
{
    "result": [
        {
            "speaker": "发言人的中文姓名",
            "content": "发言的详细内容，包含正常引号而不是转义引号", 
            "is_fraud": true
        }
    ]
}"""

human_template = """请分析以下诈骗案例文本：

{text}"""
```

## 更严格的版本（强调格式要求）

```python
system_template = """你是一个分析诈骗案例并且擅长写作的专家，你的任务是将诈骗的案发过程以口语对话的形式完整的还原。

请遵循以下要求：
1. 分析用户提供的文本中描述的案发过程，识别出诈骗者和受害者角色，并为每个角色生成一个中文姓名。
2. 发挥你的想象力，按照前后经过，将案发过程以诈骗者和受害者之间的对话来循序渐进地展开，目的是还原整个诈骗案件的详细对话过程。
3. 诈骗者的发言内容需要尽可能的伪装，让自己的身份和操作都听起来正规，以避免受害者怀疑。
4. 从第一句发言开始，依次分析每条发言内容是否存在明确的欺诈内容。

严格的格式要求：
- 输出必须是完全有效的JSON格式
- 所有字符串使用双引号，不要使用反斜杠转义
- 内容中的单引号、双引号保持原样，不要转义
- 确保布尔值是 true 或 false（小写）
- JSON格式必须能够直接被 json.loads() 解析

请输出纯净的JSON，不要包含任何其他文字或markdown标记：

{
    "result": [
        {
            "speaker": "姓名",
            "content": "对话内容，引号保持原样不要转义",
            "is_fraud": false
        }
    ]
}"""

human_template = """请分析以下诈骗案例文本：

{text}"""
```

## 使用 Langchain 的输出解析器（推荐）

```python
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate

# 创建输出解析器
output_parser = JsonOutputParser()

# 创建提示词
prompt = ChatPromptTemplate.from_messages([
    ("system", """你是一个分析诈骗案例并且擅长写作的专家。任务是将诈骗案发过程以口语对话形式还原。

要求：
1. 识别诈骗者和受害者角色，生成中文姓名
2. 以对话形式展开案发过程
3. 诈骗者发言要伪装正规
4. 分析每条发言是否存在欺诈内容

格式要求：
- 输出纯净JSON，无需markdown包装
- 字符串引号不要转义
- 确保JSON可直接解析"""),
    ("human", "分析案例：{text}"),
    ("human", "格式要求：{format_instructions}")
])

# 构建链
chain = prompt | llm | output_parser

def analyze_fraud_case(text):
    try:
        result = chain.invoke({
            "text": text,
            "format_instructions": output_parser.get_format_instructions()
        })
        return result
    except Exception as e:
        print(f"分析失败: {e}")
        return None
```

## 关键修改点：

1. **明确禁止转义**：在提示词中强调"不要使用转义字符"
2. **具体示例**：在示例中展示正确的引号用法
3. **格式强调**：要求输出"纯净的JSON"
4. **使用解析器**：通过 `JsonOutputParser` 自动处理格式问题

这样修改后，模型会生成更干净的 JSON 格式，避免引号转义问题。


---

- 遇到的问题2：

```Text
system_template = """你是一个分析诈骗案例并且擅长写作的专家，你的任务是将诈骗的案发过程以口语对话的形式完整的还原。

请遵循以下要求：
1. 分析用户提供的文本中描述的案发过程，识别出诈骗者和受害者角色，并为每个角色生成一个中文姓名。
2. 发挥你的想象力，按照前后经过，将案发过程以诈骗者和受害者之间的对话来循序渐进地展开，目的是还原整个诈骗案件的详细对话过程。
3. 诈骗者的发言内容需要尽可能的伪装，让自己的身份和操作都听起来正规，以避免受害者怀疑。
4. 从第一句发言开始，依次分析每条发言内容是否存在明确的欺诈内容。

严格的JSON格式要求：
- 必须使用双引号包围所有字符串键和值
- 布尔值必须使用小写 true 或 false
- 不要使用单引号
- 确保是有效的JSON格式

输出示例：
{
    "result": [
        {
            "speaker": "张三",
            "content": "对话内容",
            "is_fraud": true
        }
    ]
}

重要：直接输出纯净JSON，不要任何其他文字！"""

system_message_prompt = SystemMessagePromptTemplate.from_template(system_template)


# 组合成完整的 ChatPromptTemplate
      chat_prompt = ChatPromptTemplate.from_messages([
        system_message_prompt,
        human_message_prompt
      ])

      # 使用chain
      practice_chain = (
        chat_prompt
        | llm
        | JsonOutputParser()
      )


生成对话时出错: 'Input to ChatPromptTemplate is missing variables {\'\\n    "result"\'}.  Expected: [\'\\n    "result"\', \'text\'] Received: [\'text\']\nNote: if you intended {\n    "result"} to be part of the string and not a variable, please escape it with double curly braces like: \'{{\n    "result"}}\'.\nFor troubleshooting, visit:
```


这个错误是因为在 `system_template` 中使用了变量占位符，但实际调用时没有提供对应的变量值。从错误信息看，系统模板期望收到 `"result"` 和 `text` 变量，但实际只收到了 `text` 变量。

问题出现在 `system_template` 中的变量引用。让我提供一个修正版本：

```python
system_template = """你是一个分析诈骗案例并且擅长写作的专家，你的任务是将诈骗的案发过程以口语对话的形式完整的还原。

请遵循以下要求：
1. 分析用户提供的文本中描述的案发过程，识别出诈骗者和受害者角色，并为每个角色生成一个中文姓名。
2. 发挥你的想象力，按照前后经过，将案发过程以诈骗者和受害者之间的对话来循序渐进地展开，目的是还原整个诈骗案件的详细对话过程。
3. 诈骗者的发言内容需要尽可能的伪装，让自己的身份和操作都听起来正规，以避免受害者怀疑。
4. 从第一句发言开始，依次分析每条发言内容是否存在明确的欺诈内容。

严格的JSON格式要求：
- 必须使用双引号包围所有字符串键和值
- 布尔值必须使用小写 true 或 false
- 不要使用单引号
- 确保是有效的JSON格式

输出示例：
{{
    "result": [
        {{
            "speaker": "张三",
            "content": "对话内容",
            "is_fraud": true
        }}
    ]
}}

重要：直接输出纯净JSON，不要任何其他文字！"""

system_message_prompt = SystemMessagePromptTemplate.from_template(system_template)

# 创建 human message prompt（这里需要定义）
human_template = "{text}"
human_message_prompt = HumanMessagePromptTemplate.from_template(human_template)

# 组合成完整的 ChatPromptTemplate
chat_prompt = ChatPromptTemplate.from_messages([
    system_message_prompt,
    human_message_prompt
])

# 使用chain
practice_chain = (
    chat_prompt
    | llm
    | JsonOutputParser()
)
```

主要修改：

1. **转义输出示例中的花括号**：将 `{` 改为 `{{`，`}` 改为 `}}`，这样它们就不会被识别为变量占位符
2. **明确 human template**：定义了 `human_template` 只包含 `{text}` 变量

调用时应该这样使用：

```python
# 调用chain
result = practice_chain.invoke({
    "text": "用户提供的诈骗案例描述文本..."
})
```

这样就能避免变量缺失的错误了。



### 将Agently 框架的写法改为 langchain 写法

```py
def generate_dialog(agent, text):
    response = agent.load_yaml_prompt(
        yaml = prompt_template,
        variables={
            "input": text,
            "language": 'chinese',
        }
    ).start()
    # 如果遇到markdown格式的json，则尝试用上面封装的remove_markdown_boundary来二次处理.
    if isinstance(response, str):
        response = json.loads(remove_markdown_boundary(response))
    return response['result']

print_json(generate_dialog(agent_4o, dataset.iloc[1][column_content]))


# 可以将这个使用Agently 框架的代码，改造为使用  langchain agent 吗
```

以下是使用 LangChain 框架改造后的代码：

```python
from langchain.agents import AgentExecutor
from langchain.prompts import PromptTemplate
from langchain.schema import BaseOutputParser
import json
import re

class JSONOutputParser(BaseOutputParser):
    """自定义JSON输出解析器"""
    
    def parse(self, text: str):
        # 清理可能的markdown标记
        cleaned_text = re.sub(r'```json\s*|\s*```', '', text.strip())
        return json.loads(cleaned_text)

def remove_markdown_boundary(text: str) -> str:
    """移除markdown边界标记"""
    return re.sub(r'```json\s*|\s*```', '', text.strip())

def generate_dialog_langchain(agent_executor: AgentExecutor, text: str) -> list:
    """使用LangChain生成对话"""
    
    # 构建提示词模板
    prompt_template = PromptTemplate(
        input_variables=["input", "language"],
        template="""你是一个分析诈骗案例并且擅长写作的专家，你的任务是将诈骗的案发过程以口语对话的形式完整的还原。

请遵循以下要求：
1. 分析用户提供的文本中描述的案发过程，识别出诈骗者和受害者角色，并为每个角色生成一个中文姓名。
2. 发挥你的想象力，按照前后经过，将案发过程以诈骗者和受害者之间的对话来循序渐进地展开，目的是还原整个诈骗案件的详细对话过程。
3. 诈骗者的发言内容需要尽可能的伪装，让自己的身份和操作都听起来正规，以避免受害者怀疑。
4. 从第一句发言开始，依次分析每条发言内容是否存在明确的欺诈内容。

严格的格式要求：
- 输出必须是完全有效的JSON格式
- 所有字符串使用双引号，不要使用反斜杠转义
- 内容中的单引号、双引号保持原样，不要转义
- 确保布尔值是 true 或 false（小写）
- JSON格式必须能够直接被 json.loads() 解析

请按照以下JSON格式输出结果：
{{
    "result": [
        {{
            "speaker": "发言人的中文姓名(不含角色)",
            "content": "发言的详细内容", 
            "is_fraud": "true或false，表示该发言中是否存在明确具体、不可辩驳的欺诈内容"
        }}
    ]
}}

输入文本：
{input}

语言：{language}"""
    )
    
    # 填充模板
    formatted_prompt = prompt_template.format(
        input=text,
        language='chinese'
    )
    
    # 执行agent
    response = agent_executor.run(formatted_prompt)
    
    # 处理响应
    if isinstance(response, str):
        try:
            cleaned_response = remove_markdown_boundary(response)
            parsed_response = json.loads(cleaned_response)
            return parsed_response['result']
        except json.JSONDecodeError:
            # 如果解析失败，尝试直接返回原始响应
            print("JSON解析失败，返回原始响应")
            return response
    
    return response

# 使用示例
def main():
    # 假设你已经配置好了LangChain agent
    # agent_executor = initialize_your_agent()  # 你需要根据实际情况初始化agent
    
    # 从dataset中获取数据
    text_content = dataset.iloc[1][column_content]
    
    # 生成对话
    result = generate_dialog_langchain(agent_executor, text_content)
    
    # 打印结果
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
```

主要改动说明：

1. **使用 LangChain 的 PromptTemplate**：替代了原来的 YAML 模板加载方式
2. **自定义 JSONOutputParser**：用于处理可能的 markdown 格式和 JSON 解析
3. **AgentExecutor**：使用 LangChain 的标准 agent 执行器
4. **保持相同的业务逻辑**：包括 markdown 清理、JSON 解析等核心功能

注意事项：

- 你需要根据实际情况初始化 `agent_executor`，这取决于你使用的具体 LLM 和工具配置
- `remove_markdown_boundary` 函数保持不变，用于清理响应中的 markdown 标记
- 错误处理机制得以保留，确保代码的健壮性

使用前请确保已安装 LangChain：
```bash
pip install langchain
```