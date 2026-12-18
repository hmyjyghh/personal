## 前置知识

### JSON Schema

- JSON Schema 是一个用于描述 JSON 数据格式和结构的元数据标准。
- 它用于验证、注释以及操控 JSON 文档。
- JSON Schema 本身是用 JSON 格式表示的，提供了一种灵活的方式来校验数据的结构，包括对象属性的类型、数组长度、数字和字符串的值范围等等。

## 1. Function Calling

- 大模型在面对实时性问题、数学计算等问题时可能效果不佳。
- Function Calling 通过引入外部工具，让大模型可以回答原本无法解决的问题。
- 用 JSON 描述函数。可以定义多个。由大模型决定调用谁。

## 2. Function Calling 核心代码

```py
# step1 定义工具列表
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "description": "当你想查询指定城市的天气时非常有用。",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "城市或县区，比如北京市、杭州市、余杭区等。",
                    }
                },
                "required": ["location"],
            },
        },
    },
]


# step2 封装模型响应函数
def get_response(messages):
    completion = client.chat.completions.create(
        model="qwen-plus",
        messages=messages,
        tools=tools,
    )
    return completion
```

## 3. 以天气查询为例，代码实现

```py
from openai import OpenAI
from datetime import datetime
import json
import os
import random


# 初始化客户端
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
# 模拟用户问题
USER_QUESTION = "北京天气咋样"
# 定义工具列表
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "description": "当你想查询指定城市的天气时非常有用。",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "城市或县区，比如北京市、杭州市、余杭区等。",
                    }
                },
                "required": ["location"],
            },
        },
    },
]


# 模拟天气查询工具
def get_current_weather(arguments):
    weather_conditions = ["晴天", "多云", "雨天"]
    random_weather = random.choice(weather_conditions)
    location = arguments["location"]
    return f"{location}今天是{random_weather}。"


# 封装模型响应函数
def get_response(messages):
    completion = client.chat.completions.create(
        model="qwen-plus",
        messages=messages,
        tools=tools,
    )
    return completion


messages = [{"role": "user", "content": USER_QUESTION}]
response = get_response(messages)
assistant_output = response.choices[0].message
if assistant_output.content is None:
    assistant_output.content = ""
messages.append(assistant_output)
# 如果不需要调用工具，直接输出内容
if assistant_output.tool_calls is None:
    print(f"无需调用天气查询工具，直接回复：{assistant_output.content}")
else:
    # 进入工具调用循环
    while assistant_output.tool_calls is not None:
        tool_call = assistant_output.tool_calls[0]
        tool_call_id = tool_call.id
        func_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)
        print(f"正在调用工具 [{func_name}]，参数：{arguments}")
        # 执行工具
        tool_result = get_current_weather(arguments)
        # 构造工具返回信息
        tool_message = {
            "role": "tool",
            "tool_call_id": tool_call_id,
            "content": tool_result,  # 保持原始工具输出
        }
        print(f"工具返回：{tool_message['content']}")
        messages.append(tool_message)
        # 再次调用模型，获取总结后的自然语言回复
        response = get_response(messages)
        assistant_output = response.choices[0].message
        if assistant_output.content is None:
            assistant_output.content = ""
        messages.append(assistant_output)
    print(f"助手最终回复：{assistant_output.content}")
```

## 4. 多 Function 的调用

**以查询某个地点附近某些信息的需求为例。**

### 1. 定义本地函数

- get_location_coordinate 用于查询某个地点的地理坐标。
- search_nearby_pois 用于查询地理坐标附近的某些信息（取决于用户输入的 Keyword）

```py
def get_location_coordinate(location, city="北京"):
    url = f"https://restapi.amap.com/v5/place/text?key={amap_key}&keywords={location}&region={city}"
    print(url)
    r = requests.get(url)
    result = r.json()
    if "pois" in result and result["pois"]:
        return result["pois"][0]
    return None


def search_nearby_pois(longitude, latitude, keyword):
    url = f"https://restapi.amap.com/v5/place/around?key={amap_key}&keywords={keyword}&location={longitude},{latitude}"
    print(url)
    r = requests.get(url)
    result = r.json()
    ans = ""
    if "pois" in result and result["pois"]:
        for i in range(min(3, len(result["pois"]))):
            name = result["pois"][i]["name"]
            address = result["pois"][i]["address"]
            distance = result["pois"][i]["distance"]
            ans += f"{name}\n{address}\n距离：{distance}米\n\n"
    return ans


# 告诉大模型这两个函数的存在

tools=[{
    "type": "function",
    "function": {
        "name": "get_location_coordinate",
        "description": "根据POI名称，获得POI的经纬度坐标",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "POI名称，必须是中文",
                },
                "city": {
                    "type": "string",
                    "description": "POI所在的城市名，必须是中文",
                }
            },
            "required": ["location", "city"],
        }
    }
},
{
    "type": "function",
    "function": {
        "name": "search_nearby_pois",
        "description": "搜索给定坐标附近的poi",
        "parameters": {
            "type": "object",
            "properties": {
                "longitude": {
                    "type": "string",
                    "description": "中心点的经度",
                },
                "latitude": {
                    "type": "string",
                    "description": "中心点的纬度",
                },
                "keyword": {
                    "type": "string",
                    "description": "目标poi的关键字",
                }
            },
            "required": ["longitude", "latitude", "keyword"],
        }
    }
}]

## 处理多个函数的调用

for tool_call in response.tool_calls:
    args = json.loads(tool_call.function.arguments)
    print(args)

    if (tool_call.function.name == "get_location_coordinate"):
        print("Call: get_location_coordinate")
        result = get_location_coordinate(**args)
    elif (tool_call.function.name == "search_nearby_pois"):
        print("Call: search_nearby_pois")
        result = search_nearby_pois(**args)

    print("=====函数返回=====")
    print(result)
```

## 5. auto_functions

**auto_functions 是⼀个⾃动帮我们⽣成 tools ⼯具描述的⽅法**

```py
from typing import List, Callable
import inspect


def auto_functions(func_list: List[Callable]) -> List[dict]:
  tools_description = []
  for func in func_list:
    # 获取函数的签名信息
    sig = inspect.signature(func)
    func_params = sig.parameters
    # 函数的参数描述
    parameters = {
      'type': 'object',
      'properties': {},
      'required': []
    }
    for param_name, param in func_params.items():
      # 添加参数描述和类型
      parameters['properties'][param_name] = {
        'description': param.annotation.__doc__ if param.annotation is not inspect._empty else "",
        'type': str(param.annotation) if param.annotation != param
        .empty else 'Any'
      }
      # 如果参数有默认值，那么它不是必须的
      if param.default != param.empty:
        parameters['required'].append(param_name)
      # 函数描述字典
      func_dict = {
        "type": "function",
        "function": {
          "name": func.__name__,
          "description": func.__doc__.strip(),
          "parameters": parameters
        }
      }
    tools_description.append(func_dict)
  return tools_description
```

> 测试这个方法
```py
def machine_learning_1():
    """
    解释机器学习是什么
    """
    answer = """机器学习是⼈⼯智能的⼀个分⽀，研究计算机如何⾃动从数据中学习，提升性能 并做出预测。\
 它通过算法让计算机提炼知识，优化任务执⾏，⽽⽆需明确编程。"""
    return answer


def check_tick(date, start, end):
    """
    查询是否可以订票
    :param date: ⽇期
    :param start: 出发站
    :param end: 终点站
    :return: 可以预定的⻋次信息
    """
    content = "xxxx"
    return content


functions_list = [machine_learning_1, check_tick]
tools = auto_functions(functions_list)
print(tools)
```

> 输出结果

```js
const data = [{
	'type': 'function',
	'function': {
		'name': 'machine_learning_1',
		'description': '解释机器学习是什么',
		'parameters': {
			'type': 'object',
			'properties': {},
			'required': []
		}
	}
}, {
	'type': 'function',
	'function': {
		'name': 'check_tick',
		'description': '查询是否可以订票\n:param date: ⽇期\n:param start: 出发站\n:param end: 终点站\n:return: 可以预定的⻋次信息',
		'parameters': {
			'type': 'object',
			'properties': {
				'date': {
					'description': '',
					'type': 'Any'
				},
				'start': {
					'description': '',
					'type': 'Any'
				},
				'end': {
					'description': '',
					'type': 'Any'
				}
			},
			'required': []
		}
	}
}]
```

## 6. Function Calling 连接数据库

```py
from openai import OpenAI
import os
import mysql.connector # pip install mysql-connector-python
import json
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

database_schema_string = """
-- 创建一个商品goods数据表
create table goods(
    id int unsigned primary key auto_increment not null,
    name varchar(150) not null,
    cate_name varchar(40) not null,
    brand_name varchar(40) not null,
    price decimal(10,3) not null default 0,
    is_show bit not null default 1,
    is_saleoff bit not null default 0
);
"""

# 建立连接
connection = mysql.connector.connect(
    host='127.0.0.1',  # 例如 'localhost'
    port=3306,  # MySQL默认端口号
    user='root',  # MySQL用户名
    passwd='root',  # MySQL用户密码
    database='func'  # 要连接的数据库名
)
cursor = connection.cursor()
```

## 6. 支持 Function Calling 的国产大模型

1. 百度文心大模型
2. ChatGLM3-6B
3. deepseek 的 deepseek-chat 模型
