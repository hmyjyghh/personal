## 模型微调等训练相关

### SwanLab

AI训练记录、分析与可视化工具

> 一个开源的、现代化设计的深度学习训练跟踪与可视化工具


#### 可视化训练过程

- 通过UI界面对实验跟踪数据进行可视化，可以让训练师直观地看到实验每一步的结果，分析指标走势，判断哪些变化导致了模型效果的提升，从而整体性地提升模型迭代效率。

#### usage

```py
# 首先安装依赖, 确保环境中安装了 swanlab：
# pip install swanlab

from swanlab.integration.huggingface import SwanLabCallback
import swanlab

swanlab_callback = SwanLabCallback(
    project="Qwen2-NER-fintune",
    experiment_name="Qwen2-1.5B-Instruct",
    description="使用通义千问Qwen2-1.5B-Instruct模型在NER数据集上微调，实现关键实体识别任务。",
    config={
        "model": model_id,
        "model_dir": model_dir,
        "dataset": "qgyd2021/chinese_ner_sft",
    },
)

trainer = Trainer(
    model=model,
    args=args,
    train_dataset=train_dataset,
    data_collator=DataCollatorForSeq2Seq(tokenizer=tokenizer, padding=True),
    callbacks=[swanlab_callback],
)


# 用测试集的随机20条，测试模型
# 得到测试集
test_df = total_df[:int(len(total_df) * 0.1)].sample(n=20)

test_text_list = []
for index, row in test_df.iterrows():
    instruction = row['instruction']
    input_value = row['input']
    
    messages = [
        {"role": "system", "content": f"{instruction}"},
        {"role": "user", "content": f"{input_value}"}
    ]

    response = predict(messages, model, tokenizer)
    messages.append({"role": "assistant", "content": f"{response}"})
    result_text = f"{messages[0]}\n\n{messages[1]}\n\n{messages[2]}"
    test_text_list.append(swanlab.Text(result_text, caption=response))
    
swanlab.log({"Prediction": test_text_list})
swanlab.finish()
```


#### 2. 代码中SwanLab的实验日志已生成

- 初始化了 `SwanLabCallback` 并传入Trainer，训练过程中会自动记录训练指标（loss、lr等）；
- 训练完成后通过 `swanlab.log` 记录了预测结果，最后 `swanlab.finish()` 正常结束实验；
- 这些操作会在本地生成SwanLab的实验日志文件（默认路径：`./swanlab/logs/`），这是`swanlab watch`能读取的核心。

#### 3. 确认实验日志路径
SwanLab默认的实验日志存储路径是 `./swanlab/logs/`，如果你的代码没有自定义路径，执行`swanlab watch`时会自动读取该路径下的实验。

#### 操作步骤
1. **先运行你的训练脚本**，等待训练完成（`swanlab.finish()` 执行完毕）；
2. **在终端执行**：
```bash
swanlab watch
```
3. 终端会输出可视化面板的访问地址（默认：`http://127.0.0.1:5092`），打开浏览器访问即可。


#### 总结
只要你的训练脚本正常运行并生成了SwanLab日志（`./swanlab/logs/`下有文件），执行`swanlab watch`就能打开可视化界面，查看：
- 训练过程中的指标（loss、学习率等）；
- 你通过`swanlab.log`记录的预测结果（Text类型）；
- 实验的配置参数（model、dataset、lora参数等）；
- 训练时长、硬件资源使用情况等。