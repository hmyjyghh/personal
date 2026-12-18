# AI Agent 工程实践

- Harness 架构
    - 多agent
    - 子agent 派发
    - 沙箱管理
    - 上下文管理
    - 中间件
    - skills & tools
    - Human-in-the-loop(人工干预)
    - 持久化记忆

- 超时、重试、可观测(日志、指标、事件(trace))
- provider(不同模型供应商适配)


```Text
app/
  api/          # 对外接口契约
  agent/        # Agent 定义（提示词 + 工具清单 + 行为边界）
  runtime/      # 一次执行的完整生命周期
  memory/       # 记忆读写抽象
  providers/    # 模型抽象层
  tools/        # 具体工具 + 权限 + schema
  models/       # 数据模型 / 持久化
  config/       # 配置（环境变量、模型路由表）
  infra/        # 基础设施连接（DB / 队列 / 缓存）
```

## 1. https://zhuanlan.zhihu.com/p/2066920826620973765

```Text
your_project/
├── app/
│   ├── api/              # 对外 HTTP 接口（FastAPI/路由）
│   │   ├── chat.py       # POST /chat 入口，只做协议转换
│   │   └── schemas.py    # 请求/响应 Pydantic 模型（接口契约）
│   ├── agent/            # Agent 定义（不写编排逻辑）
│   │   ├── customer_agent.py   # 系统提示 + 工具清单 + 行为边界
│   │   └── registry.py         # 有哪些 Agent，按名字取
│   ├── runtime/          # 编排一次执行的完整生命周期
│   │   ├── orchestrator.py     # 调 LLM、循环、状态机
│   │   └── loop.py             # ReAct / Plan-Execute 循环
│   ├── memory/           # 记忆读写抽象
│   │   ├── store.py            # 短期/长期记忆接口
│   │   └── backends/           # redis / qdrant / sqlite 实现
│   ├── providers/        # 模型抽象层
│   │   ├── base.py             # LLMProvider 抽象基类
│   │   ├── deepseek.py         # DeepSeek 实现
│   │   └── claude.py           # Claude 实现
│   ├── tools/            # 具体工具 + 权限 + schema
│   │   ├── registry.py         # 工具注册表
│   │   ├── email.py            # 发邮件（带权限校验）
│   │   └── schemas.py          # 每个工具的 input schema
│   ├── models/           # 数据模型 / ORM
│   │   └── session.py          # 会话、消息等持久化结构
│   ├── config/           # 配置收口
│   │   ├── settings.py         # 读环境变量
│   │   └── model_routing.yaml  # 默认模型、fallback、超时
│   └── infra/            # 基础设施连接
│       ├── db.py               # 数据库连接池
│       └── queue.py            # 异步任务队列
├── tests/                # 测试（对应 30 篇）
├── deployments/          # Docker / K8s（对应 31 篇）
└── pyproject.toml
```
