## 实战代码

```python
# 安装所需库
# !pip install langchain langchain-experimental langchain-openai pandas matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO
import tempfile
import base64
import numpy as np
from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_openai_functions_agent, AgentExecutor, Tool
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferMemory
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain.tools import BaseTool
from typing import Type, Optional, Dict, Any
from pydantic import BaseModel, Field


class DataAnalysisAgent:
    def __init__(self, csv_path: str):
        """
        初始化数据探索Agent
        """
        self.csv_path = csv_path
        # 读取CSV时指定编码
        self.df = pd.read_csv(csv_path, encoding='utf-8')
        self.llm = ChatOpenAI(model="deepseek-chat", temperature=0.7)
        self.memory = ConversationBufferMemory(memory_key="chat_history")

        # 创建工具
        self.tools = self._create_tools()
        # 尝试新版本方式
        prompt = ChatPromptTemplate.from_messages(
            ("system", self._get_system_prompt())
        )
        # 创建包含必需变量的提示词模板
        prompt = ChatPromptTemplate.from_messages([
            ("system", self._get_system_prompt()),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad")  # 必需变量
        ])

        agent = create_openai_functions_agent(
          tools=self.tools,
          llm=self.llm,
          prompt=prompt
        )
        self.agent = AgentExecutor(
            agent=agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True
        )

    def _get_system_prompt(self) -> str:
        """系统提示词"""
        return f"""你是一个专业的数据科学家助手。你擅长数据探索、统计分析和机器学习。
        你可以帮助用户：
        1. 提供数据的统计摘要（均值、方差、最大最小值等）
        2. 创建数据可视化图表
        3. 训练机器学习模型并进行预测

        当前数据集信息：
        - 数据集路径: {self.csv_path}
        - 数据形状: {self.df.shape}
        - 列名: {list(self.df.columns)}
        - 前5行数据预览: {self.df.head().to_string()}

        请用专业但易懂的方式回答用户问题。如果用户的要求不明确，请询问澄清。
        """

    def _create_tools(self) -> list:
        """创建工具列表"""
        return [
            self._create_statistical_summary_tool(),
            self._create_plotting_tool(),
            self._create_data_query_tool()
        ]

    def _create_statistical_summary_tool(self) -> Tool:
        """创建统计摘要工具"""

        class StatisticalSummaryInput(BaseModel):
            columns: Optional[str] = Field(
                description="需要统计的列名，用逗号分隔。如果为空，则统计所有数值列")

        def statistical_summary(columns: Optional[str] = None) -> str:
            """生成数据的统计摘要"""
            try:
                if columns:
                    column_list = [col.strip() for col in columns.split(',')]
                    # 只选择数值列
                    numeric_columns = self.df[column_list].select_dtypes(
                        include=[np.number]).columns
                    if len(numeric_columns) == 0:
                        return "指定的列中没有数值数据"
                    summary_df = self.df[numeric_columns].describe()
                else:
                    # 统计所有数值列
                    numeric_columns = self.df.select_dtypes(
                        include=[np.number]).columns
                    if len(numeric_columns) == 0:
                        return "数据集中没有数值列"
                    summary_df = self.df[numeric_columns].describe()

                # 添加方差
                variance = self.df[numeric_columns].var()
                summary_df.loc['variance'] = variance

                # 确保输出字符串是utf-8编码
                return f"统计摘要:\n{summary_df.to_string()}"

            except Exception as e:
                return f"生成统计摘要时出错: {str(e)}"

        return Tool(
            name="statistical_summary",
            description="生成数据的统计摘要，包括均值、方差、最大最小值等。输入为需要统计的列名（逗号分隔），如不指定则统计所有数值列。",
            func=statistical_summary,
            args_schema=StatisticalSummaryInput
        )

    def _create_plotting_tool(self) -> Tool:
        """创建绘图工具"""

        class PlottingInput(BaseModel):
            plot_type: str = Field(
                description="图表类型：histogram, bar, box, scatter, count")
            x_column: str = Field(description="x轴列名")
            y_column: Optional[str] = Field(description="y轴列名（适用于散点图等）")
            title: Optional[str] = Field(description="图表标题")

        def create_plot(plot_type: str, x_column: str, y_column: Optional[str] = None,
                        title: Optional[str] = None) -> str:
            """创建数据可视化图表"""
            try:
                plt.figure(figsize=(10, 6))

                if plot_type == "histogram":
                    if x_column not in self.df.columns:
                        return f"列 '{x_column}' 不存在"
                    plt.hist(self.df[x_column].dropna(), bins=20, alpha=0.7)
                    plt.xlabel(x_column)
                    plt.ylabel('Frequency')

                elif plot_type == "bar":
                    if x_column not in self.df.columns:
                        return f"列 '{x_column}' 不存在"
                    value_counts = self.df[x_column].value_counts()
                    value_counts.plot(kind='bar')
                    plt.xlabel(x_column)
                    plt.ylabel('Count')

                elif plot_type == "box":
                    if x_column not in self.df.columns:
                        return f"列 '{x_column}' 不存在"
                    self.df.boxplot(column=x_column)

                elif plot_type == "scatter":
                    if x_column not in self.df.columns or y_column not in self.df.columns:
                        return f"指定的列不存在"
                    plt.scatter(self.df[x_column],
                                self.df[y_column], alpha=0.6)
                    plt.xlabel(x_column)
                    plt.ylabel(y_column)

                elif plot_type == "count":
                    if x_column not in self.df.columns:
                        return f"列 '{x_column}' 不存在"
                    sns.countplot(data=self.df, x=x_column)

                else:
                    return f"不支持的图表类型: {plot_type}. 支持的类型: histogram, bar, box, scatter, count"

                if title:
                    plt.title(title)
                else:
                    plt.title(f"{plot_type.capitalize()} Plot of {x_column}")

                plt.tight_layout()

                # 保存图片到临时文件并返回base64编码
                with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
                    plt.savefig(tmp_file.name, dpi=300, bbox_inches='tight')
                    with open(tmp_file.name, 'rb') as f:
                        img_base64 = base64.b64encode(f.read()).decode('utf-8')

                plt.close()

                return f"图表已生成！![Plot](data:image/png;base64,{img_base64})"

            except Exception as e:
                return f"创建图表时出错: {str(e)}"

        return Tool(
            name="create_plot",
            description="创建数据可视化图表。支持类型：histogram(直方图), bar(条形图), box(箱线图), scatter(散点图), count(计数图)",
            func=create_plot,
            args_schema=PlottingInput
        )


    def _create_data_query_tool(self) -> Tool:
        """创建数据查询工具"""

        class DataQueryInput(BaseModel):
            query: str = Field(description="对数据的自然语言查询")

        def query_data(query: str) -> str:
            """回答关于数据的基本问题"""
            try:
                # 使用pandas agent来处理自然语言查询
                pandas_agent = create_pandas_dataframe_agent(
                  self.llm,
                  self.df,
                  verbose=False,
                  allow_dangerous_code=True
                )

                response = pandas_agent.run(query)
                return response

            except Exception as e:
                return f"查询数据时出错: {str(e)}"

        return Tool(
            name="query_data",
            description="回答关于数据的基本问题，如数据基本信息、特定查询等",
            func=query_data,
            args_schema=DataQueryInput
        )

    def chat(self, message: str) -> str:
        """与Agent对话"""
        try:
            response = self.agent.invoke({"input": message})
            # 确保返回的字符串是utf-8编码
            return str(response['output']).encode('utf-8').decode('utf-8')
        except Exception as e:
            return f"对话过程中出错: {str(e)}"

def load_and_preview_data(csv_path: str):
    """加载数据并预览"""
    try:
        # 读取CSV文件时指定编码
        df = pd.read_csv(csv_path, encoding='utf-8')
        
        print("=== 数据加载成功 ===")
        print(f"数据形状: {df.shape}")
        print(f"列名: {list(df.columns)}")
        print("\n前5行数据:")
        print(df.head())
        print("\n数据基本信息:")
        print(df.info())
        
        return df
        
    except FileNotFoundError:
        print(f"错误: 找不到文件 {csv_path}")
        print("请确保文件路径正确，或者下载Titanic数据集：")
        print("https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/stuff/titanic.csv")
        return None
    except Exception as e:
        print(f"加载数据时出错: {e}")
        return None

# 示例使用
def main():
    # 下载Titanic数据集（如果没有的话）
    try:
      df = pd.read_csv("titanic.csv", encoding='utf-8')
    except:
        # 从网络加载Titanic数据集
        url = "https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/stuff/titanic.csv"
        df = pd.read_csv(url)
        df.to_csv("titanic.csv", index=False, encoding='utf-8')

    # 初始化Agent
    agent = DataAnalysisAgent("titanic.csv")

    print("=== 数据探索Agent已就绪 ===")
    print("你可以询问关于数据的问题，请求统计摘要、图表或机器学习模型训练")
    print("输入 'quit' 退出\n")

    # 交互式对话
    print("\n=== 现在开始交互式对话 ===")
    while True:
        user_input = input("\n你的问题 (输入 'quit' 退出): ")
        if user_input.lower() == 'quit':
            break

        response = agent.chat(user_input)
        print(f"\nAgent: {response}")


if __name__ == "__main__":
    main()

```

## 问题1: 数据集的summary 统计信息
![数据集的summary](/assets/images/langchain/agent/summary.png)

## 问题2: 统计Survived列的分布图
![Survived列的分布图](/assets/images/langchain/agent/Survived-column-1.png)

![Survived列的分布图-可视化图表](/assets/images/langchain/agent/Survived-column-photo.png)

## 问题3: 男女比例统计
![男女比例统计](/assets/images/langchain/agent/sex-1.png)

## 问题4: 统计男女性别对生存率的影响
![男女性别对生存率的影响](/assets/images/langchain/agent/sex-survived.png)
