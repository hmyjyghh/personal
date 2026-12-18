# 统一的工程化管理

- Prompt
- Rules

> 好的工程化体系

- AI Agent 需要分层架构


## ADK Trace

- 自定义写入 DB

[adk trace](https://adk.wiki/observability/traces/#kotlin)

### 步骤

1. 自定义实现`DBSpanExporter`
2.

```bash
# 自定义的 exporter
val exporter = DBSpanExporter(database)

// ---- 0.1 初始化 OpenTelemetry SDK(必须在 AdkWebServer 构造之前) ----
TelemetryInitializer.init(otlpEndpoint, exporter)
```

- 为什么要加Trace、Log 等

从用户Query ~ 中间过程  ~  模型最终的输出


```python
from langchain.agents import create_agent

llm = ChatOpenAI()

agent = create_agent(
    model=llm,
    tools=[get_weather],
    middlewares=[]
)
```

- 创建agent
- skill、tool
- 中间件
- 安全沙箱(在沙箱中执行)、安全隔离
- 子agent, 任务派发
- 
