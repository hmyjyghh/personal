## MCP

### 模型上下文协议

[github 上的仓库地址](https://github.com/modelcontextprotocol)

- MCP，简单来说，就是AI大模型的标准化工具箱
- MCP server本质上是运行在电脑上的一段nodejs或者Python程序
- MCP server有两种形式，@tool，@resource。

- @mcp.tool()的话是类似于`post请求`, 会产生副作用, eg: 写入等操作;
    - @mcp.tool()装饰器是给下面的函数增加功能
    - 函数里面的注释需要保留，目的是`使用自然语言告诉AI大模型`，`可以帮助大模型更精准的调用MCP工具`
- @mcp.resource()的话，嗯，就是类似于`get请求`，只会获得获得只读数据，然后不会产生副作用。

![MCP Server](/assets/images/mcp/mcp-server-2.png)

### MCP协议的底层原理

> 众所周知，DeepSeek R1是不支持Function Calling

- 5ire 选DeepSeek R1模型报错, 不支持Function Calling
- cline客户端，选择DeepSeek R1, 调用function calling 是正常的
- cline客户端是直接把各种tools函数写在了`系统提示词`里
- 5ire, 5ire并没有把MCP信息放到系统提示词里, 这个AI客户端依赖了模型的function call功能
- 5ire， 一段json里使用了tools 字段、`也就是依赖了模型的function call功能`

**MCP与AI对接的时候, 根据客户端的实现方式不同,对接方式也有所不同**

### 上面是MCP和function call的关系是什么?

- 所以MCP协议是一种灵活的协议,这也解释了为什么MCP的道用性会这么强

- 根据客户端实现的不同, MCP可以依赖function call, 也可以不依赖function call


### MCP 底层调用原理

**Client 调用完MCP server之后拿到返回结果, 加上之前的上下文,再次传递给大模型, 大模型进行最后的整理,然后把最终结果呈现给用户**

### MCP Server

作为AI与外部工具的中间层

![MCP Server](/assets/images/mcp/mcp-server.png)

### MCP Server 发布

通过UV发布一个工MCP工具到Pypi 官网

- uv add "mcp[cli]"
- uv publish --token

### MCP server有三种协议, STDIO, SSE还有Streamable Http

![MCP STDIO](/assets/images/mcp/stdio.jpg)



### MCP 服务启动和使用

```py
from contextlib import AsyncExitStack

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# 初始化客户端
exit_stack = AsyncExitStack()

server_params = StdioServerParameters(
    command=command,
    args=[server_script_path],
    env=None
)

# 启动 MCP 服务器并建立通信
stdio_transport = await exit_stack.enter_async_context(
    stdio_client(server_params)
)
self.stdio, self.write = stdio_transport
self.session = await exit_stack.enter_async_context(
    ClientSession(self.stdio, self.write)
)
await self.session.initialize()

# 列出 MCP 服务器上的工具
response = await self.session.list_tools()
tools = response.tools
```


```py
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("amap-maps")
```