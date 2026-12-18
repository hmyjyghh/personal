## IDE 使用MCP Server实操

### 1. VSCode
#### 1.1 快速上手

1. 安装`Cline` 插件
2. 切换到`Cline` 插件, 点击`+` 右侧的`MCP Servers`

![VSCode 中使用Cline 插件，集成MCP](/assets/images/mcp/cline-usage.jpg)

3. 可在`Marketplace` 里添加需要的 MCP Server
4. 或者切换到`Remote Servers`, 填写`Server Name` 和 `Server URL`
5. 点击`Add Server`，再点击右上角的`Done`, 完成添加。

> 第2种方法，也可通过修改配置文件的形式，完成添加

![VSCode 中使用Cline 插件，集成MCP](/assets/images/mcp/vscode-cline.jpg)

- 点击`Configure MCP Servers` 后，会打开`cline_mcp_settings.json` 文件， 在该文件中，添加对应的`MCP Server` 即可。

```json
{
  "mcpServers": {
    "github.com/modelcontextprotocol/servers/tree/main/src/github": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@modelcontextprotocol/server-github"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "github_pat_00000000000000000000000000000"
      },
      "disabled": false,
      "autoApprove": []
    },
    "filesystem": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\Users\\User\\Desktop"
      ]
    },
    "time": {
      "command": "python",
      "args": [
        "-m",
        "mcp_server_time",
        "--local-timezone=Asia/Shanghai"
      ]
    },
    "browser-tools-mcp": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@agentdeskai/browser-tools-mcp@latest"
      ]
    }
  }
}
```

#### 1.2 好用的MCP Server 插件
- time
- browser-tools-mcp
- GitHub


### 2. 在 Cursor IDE 中使用
#### 以添加`mcp_server_filesystem` 服务为例

1. 打开 Cursor 设置
2. 进入 MCP 配置部分
3. 添加配置：
```json
{
  "mcpServers": {
    "filesystem": {
      "command": "python",
      "args": ["-m", "mcp_server_filesystem"],
      "env": {
        "MCP_SERVER_FILESYSTEM_ROOT": "${workspaceFolder}"
      }
    }
  }
}
```


```json
{
  "mcpServers": {
    "GitHub": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-github"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_xJQVmTve4gg000000000000000000"
      }
    }
  }
}


{
  "mcpServers": {
    "git": {
      "command": "uvx",
      "args": ["mcp-server-git", "--repository", "path/to/git/repo"]
    }
  }
}

// 你是一个Git 专家，擅长使用MCP Server 操作Git 仓库与使用Github
```


### 3. Trae

1. Trae 本身就继承了`@Builder` 和 `@Builder with MCP`
2. AI功能管理-MCP, 自行添加MCP Server
3. AI功能管理-智能体

#### 3.1 AI功能管理-智能体

> 自定义智能体

1. MCP 里面添加 `Git` 和 `GitHub` 这2个 MCP Server
2. AI功能管理-智能体, 自定义智能体
3. 智能体-自定义智能体, 填写智能体名称, 填写提示词, 比如`你是一个Git 专家，擅长使用MCP Server 操作Git 仓库与使用Github`,工具里勾选需要的MCP Server, 比如`Git` 和 `GitHub`
4. 在AI对话框里，使用`@`符号，选择这个智能体, 输入相关的命令, 比如`帮我将当前文件夹下的所有文件添加到Git 仓库`

![MCP Server 自定义智能体](/assets/images/mcp/mcp-server-ide.png)

#### 3.2 使用`rules`
1. AI 功能管理-规则, 

![Trae 规则使用](/assets/images/mcp/mcp-rules-ide.png)

> 以项目规则为例,创建project_rules.md 文件
比如让AI实现， 你画我猜网页游戏
`project_rules.md`文件内容如下：

```Text
## 项目概述
## 技术栈选择
- 脚手架: Vite
- 前端: React +TypeScript
- 画布: HTML5 Canvas
- 后端: Node.js +Express
- AI 集成: openAI Vision API
```


1. 使用  @builder #键盘选 rules文件：project_rules.md 
2. 对话内容, 填入：请根据rules 里面的介绍，拆解任务，任务可以跟踪状态，把所有任务写到task.md 当中去
3. 根据task.md , 用#去选，进行逐项开发，并且标记状态
4. 根据AI指令去接受或者执行
5. 完成各项Task

#### 3.2 `@Builder` 对实际项目带来的赋能/提效

1. 打开所在项目
2. 创建project_rules.md 文件后，填入以下内容
```Text
# 项目规则

# step1 你先帮我在项目根目录，新建一个 operate 目录

# step2 然后在 operate 目录下，新建一个 rewrite.py 文件

# step3 帮我用python 语言，编写 rewrite.py 文件，实现以下功能
1. 需要用到 prompts.py 这个文件里面的REWRITE_SYSTEM_PROMPT, 等会需要用到它
2. 需要使用 requests 库，发送 POST 请求到 DOUBAO_URL
3. 设定最大改写轮数为5轮，MAX_HISTORY
4. 每次改写后，需要将改写后的内容，添加到 history 列表中
5. 改写后的内容，需要添加到 history 列表中，格式为 {"role": "assistant", "content": result}
6. 改写过程中，需要根据 history 列表，构建 messages 列表，格式为 [{"role": "system", "content": REWRITE_SYSTEM_PROMPT}] + history + [{"role": "user", "content": query}]

## 限制：
1. 切记不要改该项目的任何文件
```

#### 3.3 或者聊天框里，输入`@` 选择 `@Builder with MCP` 

