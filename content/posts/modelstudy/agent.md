## AI Agent 入门

### AI Agent 

- 使用`Agent`的方式, 通常是人类给一个明确的指令： 问AI 说AI agent的翻译是什么?
- `AI Agent` 是说, 人类不提供明确的行为或步骤的指示， 人类只给AI目标
- 怎么达成目标呢? AI要自己想办法去达成目标

- eg: 给AI Agent 一个议题，期待说一个`AI agent` 就有能力自己提出假设, 自己设计实验，自己进行实验，自己分析结果，如果分析出来的结果跟假设不符合，要回头去修正

- 通常需要AI达成的目标，需要多个步骤，跟环境做很复杂的互动才能够完成， 而环境会有一些不可预测的地方，所以AI agent还要能够做到灵活的，根据现在的状况来调整他的计划

- 待更新后续内容...



### AI Agent 之 Read模组(模块)

Read 模组，对应的方案是：RAG 检索（这个Read 的模组，就可以想成是一个检索的系统）
- 根据Query, 从这个资料库里面检索出相关的资讯。
Write 模组，对应的是写入记忆，让语言模型，有记忆功能，历史对话

1. RAG 检索，检索出，与当前Query 相关的历史对话，比如TopK5
2. 写入记忆，只写入有意义的，不是什么都存
3. Write 模组
- AI Agent Memory
  - 采取下一步行动之前，要先有一个 Read 的模组
  - 33:16, Read 模组，会从 Memory里面, 只选择跟现在要解决的问题有关系的经验
  - 让模型根据这些有关系的经验，跟observation再做文字接龙，接出他应该进行的行为
  - 把这些有关系的经验放在observation的前面
  - 这里的经验，指的是记忆里的，历史对话
4. 让语言模型使用工具
- 使用外部工具(google 搜索引擎)
- 让LLM 自己写Tool （LLM 甚至可以自己打造工具）


### 让语言模型使用工具

1. 语言模型可以把其他工具，当做工具，**也可以自己制造工具**
2. 但要注意并不是永远都是一定要使用工具，比如一些简单的问题

- 以RAG 为例， 不要完全相信工具的结果，
1. 哪怕工具的结果是对的，**也不能保证语言模型不会犯错**
2. 两篇文章，一模一样的内容，`Claude 3模型`更倾向于页面布局好看的文章, 还有就是， 倾向于发布时间晚的文章

- 特性

- 观察(observation)，行动，规划

- 把这个计划放到语言模型的observation里面，它都是根据这个plan来产生 action
- 再根据计划来执行动作，计划，会因为环境而改变
- 计划就是要拿来被改变的东西，与预期不同，导致原有的计划行不通，模型开始思考，还要不要修改它的计划



> 又讲了语言模型，有能力做计划吗

- 所以这个是语言模型设计的，成为百万YOUTUBE的计划

1. 第一阶段
2. 第二阶段
3. 第三阶段
4. 第四阶段

因此，语言模型是有一定程度做计划的能力的

- 语言模型, 具备推理能力


### 语言模型如何使用工具

![语言模型如何使用工具](/assets/images/llm/agent/use-tool.png)


### Agent demo, 使用ReAct 执行流程

1. Question:
2. Thought:
3. Action:
4. Action Input:
5. Observation:
6. Thought:

```Text
1. Action 里面，调用工具
```

- 对话历史，塞入Prompt
- 当前Query, 结合历史QA, 实现多轮对话问答
- LLM Thought，
- 跨域多轮，先查天气，再查周杰伦的歌曲



### 1. agent 基本概念

- LLM + Memory + plan 工具

agent 的大脑
记忆功能，历史对话，多轮对话

规划，让模型主动思考，下一步该干嘛，帮助agent  决定下一步该干嘛

工具调用

### 2. 为什么需要 agent？

- LLM的训练不是实时的，无法获取最新的信息

- 控制力弱，json输出格式，控制不好

- 无法执行复杂任务，本身不具备逻辑规划，分步骤计算

> 常见的3种Agent实现策略

1. `ReAct Prompting`: 结合`推理(Reasoning)`与`行动(Acting)`的提示策略, 模型一边思考一边调用工具完成任务。
2. `Plan & Execute`: 模型先规划整个任务流程(如多个步骤或工具调用顺序), 再逐步执行各个步骤。
3. `OpenAl Functions`: 通过函数调用接口,让LLM能直接调用外部系统的函数(如API、数据库查询等), 增强其工具使用能力。


### Agno AI 框架

**特别适合构建多智能体的 AI 应用！**

#### Agno 官方资源

**GitHub 仓库**（主要文档来源）：
```
https://github.com/agno-agi/agno
```

**PyPI 页面**：
```
https://pypi.org/project/agno/
```

#### 获取渠道？

Agno 是一个相对较新的开源 AI 框架，目前主要通过以下渠道提供信息：

1. **GitHub Repository** - 最完整的文档、示例代码和最新更新
2. **PyPI** - 包发布信息和安装说明
3. **官方文档网站** - 结构化文档和 API 参考

#### 快速入门资源

在 GitHub 仓库中，您可以找到：

- 📖 **完整的使用文档**
- 🚀 **丰富的示例代码**
- 🔧 **安装和配置指南**
- 🤖 **各种模型和工具的集成示例**

#### 建议

如果您遇到任何使用问题，建议：

1. 首先查看 GitHub 仓库的 **Issues** 部分
2. 阅读 **README.md** 文件获取最新信息
3. 查看 **examples/** 目录中的完整示例

这个框架看起来功能很强大，特别适合构建多智能体的 AI 应用！🎯


### 使用ango 里面的 OpenAIEmbedder 报错

```Text
Document processing error: Error code: 403 - {'error': {'code': 'unsupported_country_region_territory', 'message': 'Country, region, or territory not supported', 'param': None, 'type': 'request_forbidden'}}
```

这个错误仍然是 **OpenAIEmbedder** 导致的！即使您已经将对话模型换成了 DeepSeek，但嵌入模型仍然在使用 OpenAI，而 OpenAI 在您所在地区不可用。

> 解决方案

#### 方案1：使用本地嵌入模型（推荐）

```python
import streamlit as st
from agno.agent import Agent
from agno.knowledge.pdf import PDFKnowledgeBase, PDFReader
from agno.vectordb.qdrant import Qdrant
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.models.deepseek import DeepSeek
# 移除 OpenAIEmbedder
import tempfile
import os
from agno.document.chunking.document import DocumentChunking

def init_qdrant():
    """Initialize Qdrant with local embedder"""
    if not all([st.session_state.qdrant_api_key, st.session_state.qdrant_url]):
        return None
    try:
        # 使用 Ollama 本地嵌入模型
        from agno.embedder.ollama import OllamaEmbedder

        vector_db = Qdrant(
            collection=COLLECTION_NAME,
            url=st.session_state.qdrant_url,
            api_key=st.session_state.qdrant_api_key,
            embedder=OllamaEmbedder(
                model="nomic-embed-text",  # 推荐的嵌入模型
                base_url="http://localhost:11434"  # Ollama 默认地址
            )
        )
        return vector_db
    except Exception as e:
        st.error(f"Ollama embedder failed: {str(e)}")
        return None
```

#### 方案3：修改侧边栏配置

在您的 Streamlit 侧边栏中添加嵌入模型配置：

```python
with st.sidebar:
    st.header("🔑 API Configuration")

    # DeepSeek API Key (用于对话)
    deepseek_key = st.text_input(
        "DeepSeek API Key",
        type="password",
        help="用于对话模型的 DeepSeek API Key"
    )
    if deepseek_key:
        st.session_state.deepseek_api_key = deepseek_key

    # 嵌入模型选择
    st.header("🔤 嵌入模型配置")
    embedder_choice = st.selectbox(
        "选择嵌入模型",
        ["Ollama本地模型", "Azure OpenAI", "其他服务"]
    )

    if embedder_choice == "Ollama本地模型":
        ollama_url = st.text_input(
            "Ollama Base URL",
            value="http://localhost:11434",
            help="Ollama 服务地址"
        )
        ollama_model = st.text_input(
            "嵌入模型名称",
            value="nomic-embed-text",
            help="推荐: nomic-embed-text, all-minilm"
        )

    elif embedder_choice == "Azure OpenAI":
        azure_api_key = st.text_input("Azure API Key", type="password")
        azure_endpoint = st.text_input("Azure Endpoint")
        azure_embedding_model = st.text_input("嵌入模型", value="text-embedding-ada-002")

    elif embedder_choice == "其他服务":
        other_embedder_key = st.text_input("嵌入服务 API Key", type="password")
        other_embedder_url = st.text_input("嵌入服务 Base URL")

    # Qdrant 配置保持不变...
    qdrant_key = st.text_input("Qdrant API Key", type="password")
    qdrant_url = st.text_input("Qdrant URL")
```


## 推荐的完整解决方案

我建议使用 **方案1（Ollama本地模型）**，因为：

1. **完全本地运行**，没有地区限制
2. **免费使用**
3. **数据隐私性好**

### 安装 Ollama

```bash
# 访问 https://ollama.ai 下载安装
# 或者使用命令行安装
curl -fsSL https://ollama.ai/install.sh | sh
```

### 拉取嵌入模型

```bash
# 拉取嵌入模型
ollama pull nomic-embed-text
```

### 检查模型是否运行

```bash
# 检查 Ollama 服务
ollama list
```


## agent 框架

### autogen


### 多agent 框架 metagpt



### Skills

三、典型应用场景

- 企业级模板复用：预存品牌视觉规范，AI生成PPT时自动应用公司LOGO和配色。
- 开发者效率工具：封装API调用脚本，减少重复编码。


使用 `Skill-Creator` 生成简单技能需遵循其定义的标准化流程:

```bash
# 克隆仓库（若未克隆）
git clone https://github.com/anthropics/skills.git
cd skills/skills/skill-creator
```

先通过具体示例定义技能的用途，避免模糊化。
#### 核心问题（需明确回答）：
1. 技能要解决什么问题？（如：「生成Slack专属的简约欢迎GIF」）
2. 触发场景是什么？（如：用户说「帮我做一个Slack欢迎新成员的GIF」）
3. 预期输出/行为？（如：生成尺寸≤1MB、循环动画、Slack适配的GIF）


#### 实操（生成「simple-slack-welcome-gif」技能）：
```bash
# 生成技能目录到 skills/public 下
python scripts/init_skill.py simple-slack-welcome-gif --path ../../public
```
### 执行成功后，生成的目录结构：
```
simple-slack-welcome-gif/
├── SKILL.md          # 核心配置文件（含YAML元数据+指令）
├── scripts/          # 可执行脚本目录
│   └── example.py    # 示例脚本（需替换为实际逻辑）
├── references/       # 参考文档目录（本例不用，可删除）
│   └── api_reference.md
└── assets/           # 资源文件目录（本例不用，可删除）
    └── example_asset.txt
```

五、步骤4：编辑技能（核心步骤）
需修改 `SKILL.md` 和自定义脚本，遵循 `Skill-Creator` 的规范：

1. 编辑 SKILL.md（关键）
打开 `simple-slack-welcome-gif/SKILL.md`，按以下规则修改：
#### （1）YAML前置元数据（必填，决定技能触发逻辑）
```markdown
---
name: simple-slack-welcome-gif  # 小写+连字符，唯一标识
description: 生成Slack专属的简约欢迎新成员GIF，尺寸500x300像素、大小≤1MB、循环动画。当用户请求「Slack欢迎GIF」「新成员欢迎动图」时使用本技能。
---
```
#### （2）Markdown主体（技能执行指令）
使用「命令式语气」（动词开头），明确技能的执行逻辑：
```markdown
# Simple Slack Welcome GIF

## Overview
快速生成Slack新成员欢迎GIF，满足以下约束：
1. 尺寸：500x300像素
2. 大小：≤1MB（适配Slack上传限制）
3. 动画：循环播放、时长2秒

## Workflow
1. 接收用户请求后，执行 scripts/generate_welcome_gif.py 脚本；
2. 脚本自动应用尺寸/大小限制，生成简约欢迎动画（文字：「Welcome! 🎉」）；
3. 输出GIF文件，并提示用户「已适配Slack格式，可直接上传」。

## Resources
仅使用 scripts/generate_welcome_gif.py 脚本，无需加载其他资源。
```

### 2. 自定义脚本（替换 scripts/example.py）
删除 `scripts/example.py`，创建 `generate_welcome_gif.py`（示例逻辑）：
```python
#!/usr/bin/env python3
"""生成Slack欢迎GIF的脚本"""
from PIL import Image, ImageDraw, ImageSequence
import io

def generate_welcome_gif() -> bytes:
    # 设置GIF参数（适配Slack）
    width, height = 500, 300
    duration = 200  # 每一帧时长（ms）
    frames = []

    # 生成2帧循环动画
    for i in range(2):
        frame = Image.new('RGB', (width, height), color='#4A154B')  # Slack紫色
        draw = ImageDraw.Draw(frame)
        draw.text((150, 120), "Welcome! 🎉", font_size=40, fill='white')
        frames.append(frame)

    # 保存为GIF，限制大小≤1MB
    output = io.BytesIO()
    frames[0].save(
        output,
        format='GIF',
        append_images=frames[1:],
        save_all=True,
        duration=duration,
        loop=0,  # 无限循环
        optimize=True
    )
    return output.getvalue()

if __name__ == "__main__":
    gif_data = generate_welcome_gif()
    with open("slack_welcome.gif", "wb") as f:
        f.write(gif_data)
    print("✅ 已生成Slack欢迎GIF：slack_welcome.gif")
```

3. 清理无用文件
删除不需要的示例文件（本例删除 `references/` 和 `assets/` 目录）：
```bash
rm -rf simple-slack-welcome-gif/references
rm -rf simple-slack-welcome-gif/assets
```

六、步骤5：**打包技能（执行 package_skill.py）**
打包为 `.skill` 格式（可直接导入Claude使用），打包前会自动验证技能合法性。



```bash
# 打包技能，输出到dist目录
python scripts/package_skill.py ../../public/simple-slack-welcome-gif ./dist
```
- 验证成功标志：

```
🔍 Validating skill...
✅ Skill is valid!

  Added: public/simple-slack-welcome-gif/SKILL.md
  Added: public/simple-slack-welcome-gif/scripts/generate_welcome_gif.py

✅ Successfully packaged skill to: dist/simple-slack-welcome-gif.skill
```

七、步骤6：测试与迭代
1. **导入Claude测试**：在Claude.ai（付费版）/Claude Code中上传 `.skill` 文件，触发技能（如输入「帮我做一个Slack欢迎新成员的GIF」）；
2. **迭代优化**：若生成的GIF不符合预期，调整 `SKILL.md` 中的指令或脚本逻辑，重新打包测试。

- 关键规范（避免踩坑）
1. **命名规则**：技能名必须是「小写+连字符」（如 `simple-slack-welcome-gif`，不能有大写/下划线）；
2. **描述规范**：`description` 需包含「用途+触发场景」，不能有`<>`符号，长度≤1024字符；
3. **语气要求**：SKILL.md主体必须用「命令式/不定式」（如「执行脚本」而非「你应该执行脚本」）；
4. **资源精简**：简单技能无需保留 `references/`/`assets/` 空目录，避免冗余。

- 最终成果
生成的 `simple-slack-welcome-gif.skill` 可直接导入Claude，用户触发后会自动执行脚本，生成符合Slack规范的欢迎GIF。


