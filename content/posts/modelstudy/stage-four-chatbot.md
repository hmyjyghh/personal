## 预训练模型问答

![成语接龙](/assets/images/other/stage-four/pre-trained.png)

## sft 模型问答

![sft 模型问答](/assets/images/other/stage-four/sft-1.png)
![sft 模型问答](/assets/images/other/stage-four/sft-2.png)

## reason 模型问答

![reason 模型问答](/assets/images/other/stage-four/reason-1.png)

![reason 模型问答](/assets/images/other/stage-four/reason-2.png)

![reason 模型问答](/assets/images/other/stage-four/reason-3.png)

![reason 模型问答](/assets/images/other/stage-four/reason-4.png)

### 这里很明显是错误的回答
![reason 模型问答](/assets/images/other/stage-four/langchain的六大核心组件是什么.png)



## ppo 模型问答

![ppo 模型问答](/assets/images/other/stage-four/ppo-1.png)

![ppo 模型问答](/assets/images/other/stage-four/ppo-2.png)

![ppo 模型问答](/assets/images/other/stage-four/ppo-3-1.png)
![ppo 模型问答](/assets/images/other/stage-four/ppo-3-2.png)
![ppo 模型问答](/assets/images/other/stage-four/ppo-3-3.png)

![ppo 模型问答](/assets/images/other/stage-four/马克思主义基本原理-1.png)
![ppo 模型问答](/assets/images/other/stage-four/马克思主义基本原理-2.png)


## grpo 模型问答

![grpo 模型问答](/assets/images/other/stage-four/grpo-1.png)

![grpo 模型问答](/assets/images/other/stage-four/grpo-2.png)

![grpo 模型问答](/assets/images/other/stage-four/grpo-3.png)

## 超出模型范围的问答
![超出模型范围的问答](/assets/images/other/stage-four/reason-out-of-range-1.png)

![超出模型范围的问答](/assets/images/other/stage-four/reason-out-of-range-2.png)


## 总结一下

1. 经过 pretrain 训练，模型具备了预测下一个词，具有了成语接龙的能力
2. 经过 sft 之后，模型具备了一个基本的对话的能力
3. 经过PPO 或者 GRPO, 模型已经能正常的对话，并输出符合人类偏好的数据
4. 具有推理能力的模型的回答，会先思考，或者叫推理，再给出答案
5. 超出训练数据集之外的问答，回答是错误的。



