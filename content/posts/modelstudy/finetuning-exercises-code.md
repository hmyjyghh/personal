## 利用大模型微调完成中医药命名实体识别的任务

### 整体思路梳理

注意：该任务已提供数据集，若没有，**则需要自己构造数据集**

- 构造数据集，详见：https://hmyjyghh.github.io/hmblog/modelstudy/ner-instruct-task.html#ner-%E4%BB%BB%E5%8A%A1%E6%8C%87%E4%BB%A4%E6%95%B0%E6%8D%AE%E6%9E%84%E9%80%A0

1. 准备好数据集
2. 对数据集格式进行处理，转为微调需要的数据格式
3. 加载模型和tokenizer
4. 预处理训练数据，process_func
5. DataLoader 按 batch  .map 调用 process_function 函数
6. 设置LORA，对模型进行lora 的配置， model = get_peft_model(model, config)
7. 使用配置过lora 的模型，进行微调
8. 配置训练参数：TrainingArguments
9. 定义评估函数
10. 定义训练器: Trainer
11. 调用trainer.train(), 开始训练, (模型训练中加入评估函数，得到评估的指标，转为可视化模型)
  - 可以用matplotlib和seaborn绘制美观的图表。
12. 模型推理/验证


### 训练结果展示