## python Web 框架

是的，**FastAPI 是一款现代化的高性能 Python Web 框架**，专门用于构建 API 接口，自 2018 年发布以来迅速成为 `Python` 生态中主流的 Web 框架之一。

### 核心特点
1. **高性能**：基于 Starlette（异步 Web 框架）和 Pydantic（数据验证库）构建，性能接近 Node.js 和 Go 级别，远超传统的 Flask/Django（同步框架）。
2. **类型提示优先**：深度结合 Python 类型注解，自动生成：
   - 交互式 API 文档（Swagger UI / ReDoc）；
   - 数据校验（无需手动写校验逻辑）；
   - 接口参数/返回值的类型提示。
3. **异步支持**：原生支持异步/await 语法，适合高并发、I/O 密集型场景（如微服务、数据接口）。
4. **轻量且易扩展**：核心简洁，同时支持中间件、依赖注入、认证、CORS、WebSocket 等丰富功能。
5. **兼容性**：兼容 Python 3.8+，可与现有 Python 生态（如 SQLAlchemy、Pydantic v2、FastAPI-Users 等）无缝集成。

### 与其他 Python Web 框架的对比
| 框架       | 定位                | 核心优势                  | 适用场景                  |
|------------|---------------------|---------------------------|---------------------------|
| FastAPI    | 高性能 API 框架     | 异步、自动文档、类型校验  | 微服务、API 接口、高并发  |
| Flask      | 轻量同步 Web 框架   | 灵活、生态丰富            | 小型网站、简单接口        |
| Django     | 全栈同步 Web 框架   | 内置 ORM、Admin、安全机制 | 完整网站、后台系统        |

### 极简示例一
```python
# 同时安装 FastAPI 和 Uvicorn
# pip install fastapi uvicorn

# 编写 FastAPI 代码（示例：main.py）
from fastapi import FastAPI

# 创建FastAPI应用
app = FastAPI()

# 同步接口
@app.get("/")
def read_root():
    return {"message": "Hello FastAPI + Uvicorn"}

# 异步接口
@app.get("/async")
async def read_async():
    return {"message": "Hello Async FastAPI"}

# post 方式
@app.post("/intent-server/v1")
async def inference(request: Request):
    json_info = await request.json()
    # ......
```
#### 用 Uvicorn 启动服务
```py
# 基础启动（开发环境，自动重载）
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 生产环境（禁用重载，指定工作进程数）
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```


### 极简示例二
```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 数据模型（自动校验）
class Item(BaseModel):
    name: str
    price: float
    is_offer: bool = None

# 路由：GET 请求
@app.get("/")
def read_root():
    return {"Hello": "World"}

# 路由：带参数 + POST 请求
@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    return {"item_id": item_id, "item": item}
```

运行后访问 `http://127.0.0.1:8000/docs` 即可看到自动生成的交互式文档，直接测试接口。

### 总结
FastAPI 是 Python Web 框架的重要分支，**专注于 API 开发场景**，凭借高性能、易用性和现代化特性，成为当下 Python 构建 RESTful API、微服务、后端接口的首选框架之一。


## 如何选型

> 需要结合**大模型应用开发**的业务场景，每个框架适用场景

### 一、核心回答框架（分框架+场景+大模型结合点）
#### 1. FastAPI（大模型应用中最核心/高频）
**核心定位**：这是大模型应用开发的「主力框架」，因为贴合大模型API的核心需求。

**要点分析**：
- 「使用场景」：搭建大模型的推理API、微服务接口（如对话接口、embedding生成接口、文件解析+大模型总结接口）；对接前端/客户端的实时交互接口；集成大模型的多模态接口（图片+文本请求）。
- 「选择原因」：
  - ✅ 异步高性能：大模型推理（尤其是LLM/ChatGLM等）耗时较长，异步框架能同时处理多个请求，避免阻塞，适配高并发的对话场景；
  - ✅ 自动生成API文档：快速对接前端/测试同学，方便联调大模型接口；
  - ✅ 类型注解+Pydantic校验：严格校验请求参数（如prompt格式、temperature取值范围、模型名称），减少大模型调用的异常；
  - ✅ 轻量易扩展：可快速集成大模型生态（如LangChain、FastAPI-WebSocket实现实时对话）。

#### 2. Flask（大模型应用的辅助/快速验证场景）
**核心定位**：快速原型验证、轻量工具类接口。

**要点分析**：
- 「使用场景」：大模型功能的快速POC（比如本地验证prompt模板效果、搭建简单的模型调用demo）；辅助性接口（如日志查询、模型参数配置接口）；
- 「选择原因」：
  - ✅ 极简上手：几行代码就能跑通大模型调用流程，适合快速验证想法；
  - ✅ 生态灵活：容易集成LangChain、OpenAI SDK等，快速拼接大模型调用逻辑；
  - ✅ 缺点：同步框架，高并发场景下性能不足，仅用于非核心的轻量场景。

#### 3. Django（大模型应用的全栈/管理后台场景）
**核心定位**：若涉及大模型应用的“管理后台、数据存储”，补充说明（若无则可简化）。

**要点分析**：
- 「使用场景」：搭建大模型应用的管理后台（如模型调用权限管理、用户对话记录存储/查询、模型版本管理）；需要ORM层对接数据库（存储用户prompt、模型输出、对话上下文）；
- 「选择原因」：
  - ✅ 全栈特性：内置ORM、Admin后台，无需重复开发数据管理功能；
  - ✅ 安全性：适合处理用户鉴权、数据脱敏（大模型应用中用户对话数据需保护）；
  - ✅ 缺点：重框架，不适合纯API场景，仅用于需要完整后台的大模型应用（如企业级大模型助手）。

### 二、结合大模型业务, 进行框架选型
1. 「框架选型思路」：
   “在大模型应用开发中，我会根据场景选框架：核心的推理API用FastAPI保证性能，快速验证用Flask，需要管理后台+数据存储时用Django，三者配合覆盖不同场景。”
2. 「踩坑/优化经验」：
   比如“用FastAPI开发大模型对话接口时，通过异步任务队列（Celery+Redis）处理长耗时的模型推理，避免接口超时；用Pydantic严格校验temperature参数（限制0-2），防止传入非法值导致模型输出异常”。
3. 「生态集成」：
   - 比如`FastAPI+LangChain+WebSocket`实现了实时流式对话接口，**适配大模型的流式输出**；
   - `Flask`快速对接本地部署的LLM模型，验证不同embedding模型的效果。

