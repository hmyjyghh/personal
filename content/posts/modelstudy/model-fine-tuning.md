## 模型微调需要的库或者方法

### 1. create_and_prepare_model

```py
from utils import create_and_prepare_model, create_datasets
```

`create_and_prepare_model` 是一个从 `utils` 模块导入的工具函数，从函数名推测，它的主要作用是**创建并预处理模型**，通常用于机器学习或深度学习任务中。

具体来说，这个函数可能包含以下功能：
1. **模型创建**：根据任务需求（如分类、回归、生成等）初始化一个模型结构（可能是自定义模型或基于现有框架的预训练模型）
2. **模型配置**：设置模型的超参数（如学习率、优化器、损失函数等）
3. **预处理操作**：
   - 可能包含模型权重的初始化或加载
   - 对模型进行必要的调整（如冻结部分层、修改输出层适应新任务等）
   - 可能还会将模型移动到指定设备（如GPU）

这类函数通常与数据处理函数（如你提到的 `create_datasets`）配合使用，形成"数据准备-模型创建-训练评估"的完整流程。

如果没有具体的实现代码，以上是基于函数命名的合理推测。实际功能可能会根据具体项目的需求有所不同。


### 2. Trainer

```py
from transformers import Trainer, TrainingArguments
```

### 3. 练习 peft 微调 Mathstral-7B-v0.1 模型

#### 3.1 克隆 peft 仓库，安装根目录下相关库，
- 安装 `modelscope` 库，用于下载 Mathstral-7B-v0.1 模型
- 运行 `run_peft.sh` 脚本，微调 Mathstral-7B-v0.1 模型
```Text
git clone https://github.com/huggingface/peft.git

cd peft
pip install -e .

运行 SFT 示例前的准备：

cd examples/sft
pip install -r requirements.txt


然后就可以运行脚本了：

bash run_peft.sh

- 下载模型到本地


- 安装 `modelscope` 库，用于下载 Mathstral-7B-v0.1 模型
- 运行 `run_peft.sh` 脚本，微调 Mathstral-7B-v0.1 模型

pip install modelscope
modelscope download --model mistralai/Mathstral-7B-v0.1


# 推荐使用 huggingface-cli 下载，保持一致性
pip install huggingface-hub
huggingface-cli download --resume-download mistralai/Mathstral-7B-v0.1 --local-dir ./mathstral-7b-model

- 数据集

smangrul/ultrachat-10k-chatml 是一个用于对话微调的数据集，基于 UltraChat 数据，使用 ChatML 格式进行处理。


# 设置镜像环境变量
export HF_ENDPOINT=https://hf-mirror.com

# 使用 huggingface-cli 下载
pip install huggingface-hub
huggingface-cli download --repo-type dataset smangrul/ultrachat-10k-chatml --local-dir ./ultrachat-10k-chatml





/mnt/workspace/.cache/modelscope/models/mistralai/Mathstral-7B-v0.1
./ultrachat-10k-chatml


```

#### 3.2 完整的修正步骤

##### 1. 克隆仓库
git clone https://github.com/huggingface/peft.git
cd peft

##### 2. 安装 PEFT
pip install -e .

##### 3. 进入示例目录并安装依赖
cd examples/sft
pip install -r requirements.txt

##### 4. 设置镜像（如果国内网络需要）
export HF_ENDPOINT=https://hf-mirror.com

##### 5. 下载模型（推荐方式）
pip install huggingface-hub
huggingface-cli download --resume-download mistralai/Mathstral-7B-v0.1 --local-dir ./mathstral-7b-model

##### 6. 下载数据集
huggingface-cli download --repo-type dataset smangrul/ultrachat-10k-chatml --local-dir ./ultrachat-10k-chatml

##### 7. 修改脚本或使用参数指定路径（重要！）
##### 确保 run_peft.sh 脚本中指定了正确的模型路径和数据集路径
##### 例如：
##### --model_name_or_path ./mathstral-7b-model
##### --dataset_name ./ultrachat-10k-chatml


#### AutoDL 4090 环境注意事项

##### 1. 显存优化
4090 有 24GB 显存，但对于 7B 模型还是有些紧张，建议：

```bash
# 减小批次大小，如果出现 OOM 错误
--per_device_train_batch_size 1 \
--gradient_accumulation_steps 4 \

# 启用梯度检查点
--gradient_checkpointing True
```

##### 2. 环境检查
```bash
# 检查 GPU 状态
nvidia-smi

# 检查 CUDA 和 PyTorch
python -c "import torch; print(torch.cuda.is_available()); print(torch.cuda.device_count())"
```

##### 3. 完整的验证流程

```bash
# 1. 环境验证
python -c "
import torch
print(f'CUDA available: {torch.cuda.is_available()}')
print(f'GPU count: {torch.cuda.device_count()}')
print(f'Current GPU: {torch.cuda.current_device()}')
print(f'GPU name: {torch.cuda.get_device_name()}')
print(f'GPU memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB')
"

# 2. 测试模型加载
python -c "
from transformers import AutoModelForCausalLM, AutoTokenizer
model = AutoModelForCausalLM.from_pretrained('./mathstral-7b-model', torch_dtype=torch.bfloat16)
print('模型加载成功！')
"

# 3. 运行训练（先小规模测试）
# 添加 --max_steps 10 进行快速测试
```

## 总结

你的基本步骤是正确的，主要需要：
1. **统一模型下载方式**（建议都用 huggingface-cli）
2. **正确指定本地路径**
3. **根据 4090 的显存适当调整批次大小**
4. **先进行小规模测试验证环境**

按照这个修正后的流程，你应该能在 AutoDL 的 4090 上成功运行 PEFT SFT 示例。

> 只对模型下载使用镜像，其他操作使用官方源：

# 下载模型和数据时使用镜像
export HF_ENDPOINT=https://hf-mirror.com
huggingface-cli download --resume-download mistralai/Mathstral-7B-v0.1 --local-dir ./mathstral-7b-model
huggingface-cli download --repo-type dataset smangrul/ultrachat-10k-chatml --local-dir ./ultrachat-10k-chatml

# 训练时使用官方源
unset HF_ENDPOINT


# 1. 确保已经下载了模型和数据集（使用镜像）
export HF_ENDPOINT=https://hf-mirror.com
pip install huggingface-hub
huggingface-cli download --resume-download mistralai/Mathstral-7B-v0.1 --local-dir ./mathstral-7b-model
huggingface-cli download --repo-type dataset smangrul/ultrachat-10k-chatml --local-dir ./ultrachat-10k-chatml

# 2. 取消镜像设置
unset HF_ENDPOINT

# 3. 创建修正版脚本
cat > run_peft_fixed.sh << 'EOF'
#!/bin/bash

accelerate launch \
  --config_file ../configs/accelerate_configs/multi_gpu.yaml \
  ../sft.py \
  --model_name_or_path ./mathstral-7b-model \
  --dataset_name ./ultrachat-10k-chatml \
  --output_dir ./mathstral-7b-sft-lora \
  --log_with none \
  --use_peft \
  --peft_method lora \
  --lora_r 16 \
  --lora_alpha 32 \
  --lora_target_modules q_proj k_proj v_proj o_proj \
  --per_device_train_batch_size 1 \
  --gradient_accumulation_steps 4 \
  --learning_rate 2e-4 \
  --lr_scheduler_type constant \
  --warmup_ratio 0.03 \
  --weight_decay 0.0 \
  --num_train_epochs 1 \
  --max_steps 50 \
  --logging_steps 5 \
  --save_strategy no \
  --bf16 \
  --tf32 True \
  --packing True \
  --gradient_checkpointing True
EOF

chmod +x run_peft_fixed.sh

# 4. 运行测试（先小规模）
./run_peft_fixed.sh


### 4. 错误收集

- ConnectionError: Couldn't reach 'smangrul/ultrachat-10k-chatml' on the Hub (LocalEntryNotFoundError)

```py
import huggingface_hub

# Check Hub connectivity
print("Hub status:", huggingface_hub.hf_hub_url("smangrul/ultrachat-10k-chatml"))

# Try with different parameters
dataset = load_dataset(
    "smangrul/ultrachat-10k-chatml",
    trust_remote_code=True,
    use_auth_token=True  # if needed
)
```

## PEFT

Hugging Face 的 **PEFT** 代码仓库。

### 1. 项目概览

**PEFT** 的全称是 **Parameter-Efficient Fine-Tuning**。这是一个非常流行且重要的开源库，它的核心目标是让开发者能够**高效地**对大型预训练语言模型进行微调。

*   **核心问题**：直接微调像 Llama、GPT、T5 这样拥有数十亿甚至数百亿参数的大模型，成本极高。它需要庞大的 GPU 显存来存储模型权重、优化器状态、梯度等，这对于大多数研究者和公司来说是不现实的。
*   **PEFT 的解决方案**：PEFT 提供了一系列技术，**只微调模型的一小部分参数**（比如添加一些额外的层或参数），同时保持原始预训练模型的绝大部分参数冻结不变。这种方法能以极小的计算和存储成本，达到接近全参数微调的性能。

**一句话总结：PEFT 让普通开发者也能在自己的硬件上（例如单个消费级 GPU）微调大模型。**

### 2. 核心方法与技术

PEFT 库实现了多种主流的参数高效微调方法，以下是其中最关键的几种：

1.  **LoRA**
    *   **思想**：假设模型在微调过程中的权重变化是低秩的。LoRA 不在原始权重上直接更新，而是为模型中的特定层（通常是注意力层的 Q, K, V, O 矩阵）注入一对小的、可训练的**低秩矩阵**。在推理时，这些小矩阵可以与原始权重合并，因此**不会引入任何延迟**。
    *   **优势**：广泛适用，效果出色，是目前最流行的方法之一。

2.  **QLoRA**
    *   **思想**：LoRA 的进一步优化。它首先将原始模型权重量化为 4-bit（大大减少显存占用），然后在此基础上进行 LoRA 微调。它还引入了分页优化器等技巧来防止显存溢出。
    *   **优势**：**显存需求极低**！使得在单张 24GB 的 GPU 上微调 70B 参数的模型成为可能。

3.  **Prompt Tuning / Prefix Tuning**
    *   **思想**：不修改模型本身，而是在输入序列前添加一些可训练的**软提示向量**。模型通过这些提示向量来适应下游任务。
    *   **区别**：Prompt Tuning 直接训练这些向量；Prefix Tuning 通过一个小型的前馈网络来生成这些向量，训练的是这个网络的参数。

4.  **AdaLoRA**
    *   **思想**：LoRA 的自适应版本。它不是为所有选定的层分配固定的秩，而是根据重要性评分动态地调整每个 LoRA 模块的秩（参数预算），将更多的参数分配给更重要的模块。
    *   **优势**：在相同的参数预算下，通常能获得比标准 LoRA 更好的性能。

5.  **IA³**
    *   **思想**：通过引入可训练的**缩放向量**来放大模型内部激活值的重要部分。这些向量被添加到注意力机制和前馈网络中的特定位置。
    *   **优势**：需要训练的参数比 LoRA 更少，速度更快。

### 3. 项目结构与代码组织

仓库的结构非常清晰，主要部分在 `src/peft` 目录下：

```
src/peft/
├── __init__.py                         # 导出主要类和函数
├── config.py                           # 所有 PEFT 方法的配置类
├── mapping.py                          # 模型名称与自动 PEFT 配置的映射
├── tuners/                             # **核心目录：各种微调方法的实现**
│   ├── __init__.py
│   ├── lora.py                         # LoRA, QLoRA 的实现
│   ├── prefix_tuning.py               # Prefix Tuning 的实现
│   ├── prompt_tuning.py               # Prompt Tuning 的实现
│   ├── adalora.py                     # AdaLoRA 的实现
│   └── ... (其他方法)
├── trainer.py                          # 与 Hugging Face Trainer 的集成
├── utils/                              # 工具函数
│   ├── constants.py                    # 常量定义
│   ├── save_and_load.py               # 模型保存和加载逻辑
│   └── ...
└── import_utils.py                     # 动态导入辅助函数
```

**关键设计模式：**
PEFT 库采用了**配置类** + **模型包装器**的设计模式。
1.  **配置类**（如 `LoraConfig`）：你首先创建一个配置对象，指定要使用的方法（如 `method="lora"`）及其超参数（如 `r=8`, `lora_alpha=16`）。
2.  **模型包装器**：通过 `get_peft_model(model, config)` 函数，该函数会根据配置，将原始模型包装成一个 `PeftModel`。这个 `PeftModel` 内部会冻结原始模型的参数，并注入可训练的参数（如 LoRA 矩阵）。

### 4. 主要特性与优势

*   **与 Transformers 无缝集成**：这是 PEFT 成功的关键。它可以轻松地与 Hugging Face `transformers` 库中的任何模型结合使用，API 设计非常友好。
*   **支持多种流行方法**：在一个库中集成了多种 SOTA 方法，方便用户比较和选择。
*   **易于使用**：通常只需要几行代码就可以将一个大模型转换为可高效微调的 PEFT 模型。
*   **实用性极强**：
    *   **节省显存**：大幅降低硬件门槛。
    *   **节省时间**：训练参数少，收敛更快。
    *   **便于部署**：多个任务可以共享同一个基础模型，只需加载不同的、体积很小的适配器权重（通常只有几 MB 到几十 MB），大大简化了模型管理。
*   **支持保存和加载适配器**：可以单独保存训练好的“小权重”（适配器），并轻松地加载到基础模型上，实现灵活的任务切换。

### 5. 示例代码

以下是一个典型的使用 LoRA 微调模型的代码片段：

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model

# 1. 加载预训练模型和分词器
model_name = "bigscience/bloomz-560m"
model = AutoModelForCausalLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

# 2. 定义 LoRA 配置
lora_config = LoraConfig(
  r=16,           # LoRA 的秩
  lora_alpha=32,  # 缩放参数
  target_modules=["query_key_value"], # 针对 BLOOM 模型的注意力层
  lora_dropout=0.05,
)

# 3. 包装模型，得到 PeftModel
peft_model = get_peft_model(model, lora_config)
peft_model.print_trainable_parameters() # 打印可训练参数数量，会发现只占原模型的一小部分

# 4. 接下来就可以像往常一样使用 Hugging Face Trainer 进行训练了
# ... (准备数据，设置 TrainingArguments)
# trainer = Trainer(model=peft_model, ...)
# trainer.train()

# 5. 保存适配器（只保存 LoRA 权重）
peft_model.save_pretrained("./my_lora_model")

# 6. 加载适配器进行推理
# from peft import PeftModel
# model = AutoModelForCausalLM.from_pretrained(model_name)
# model = PeftModel.from_pretrained(model, "./my_lora_model")
```

### 6. 总结

**PEFT 仓库是一个设计精良、功能强大且极其实用的工具库。** 它深刻地把握住了大模型时代的关键痛点——微调成本，并通过提供一套统一、易用的 API 来解决这个问题。它的成功不仅在于技术的先进性，更在于其出色的工程实现和与 Hugging Face 生态系统的深度集成，极大地推动了大模型技术的民主化。

**如果你打算在自己的项目中对大模型进行微调，PEFT 绝对是你的首选工具之一。**



## PEFT bash run_peft.sh

执行输出

```Text
Loading checkpoint shards: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 6/6 [05:14<00:00, 52.38s/it]
The new embeddings will be initialized from a multivariate normal distribution that has old embeddings' mean and covariance. As described in this article: https://nlp.stanford.edu/~johnhew/vocab-expansion.html. To disable this, use `mean_resizing=False`
The new lm_head weights will be initialized from a multivariate normal distribution that has old embeddings' mean and covariance. As described in this article: https://nlp.stanford.edu/~johnhew/vocab-expansion.html. To disable this, use `mean_resizing=False`
Size of the train set: 10000. Size of the validation set: 2000
A sample of train dataset: {'content': "<|im_start|>user\nThese instructions apply to section-based themes (Responsive 6.0+, Retina 4.0+, Parallax 3.0+ Turbo 2.0+, Mobilia 5.0+). What theme version am I using?\nOn your Collections pages & Featured Collections sections, you can easily show the secondary image of a product on hover by enabling one of the theme's built-in settings!\nYour Collection pages & Featured Collections sections will now display the secondary product image just by hovering over that product image thumbnail.\nDoes this feature apply to all sections of the theme or just specific ones as listed in the text material?<|im_end|>\n<|im_start|>assistant\nThis feature only applies to Collection pages and Featured Collections sections of the section-based themes listed in the text material.<|im_end|>\n<|im_start|>user\nCan you guide me through the process of enabling the secondary image hover feature on my Collection pages and Featured Collections sections?<|im_end|>\n<|im_start|>assistant\nSure, here are the steps to enable the secondary image hover feature on your Collection pages and Featured Collections sections:\n\n1. Log in to your Shopify account and go to your Online Store.\n2. Click on Customize theme for the section-based theme you are using.\n3. Navigate to the Collection pages or Featured Collections section where you want to enable the secondary image hover feature.\n4. With the section open, click on the section's setting (gear) icon in the top-left corner.\n5. In the settings panel that appears, look for an option labeled 'Image display' or 'Image hover'.\n6. If available, select 'Show secondary image on hover'.\n7. Save the changes and preview the Collection/Featured Collection page to see the effect.\n\nIf you're having trouble finding the setting, the best thing to do is refer to your theme's documentation, since the location and labeling of settings can vary between themes.<|im_end|>\n<|im_start|>user\nCan you provide me with a link to the documentation for my theme?<|im_end|>\n<|im_start|>assistant\nI don't have access to your store's theme information. However, you can usually find the documentation for your theme by going to the shopify theme store, finding your theme and clicking on the 'support' link located in the bottom right corner of the page. Alternatively, you can do a google search for the name of your theme followed by 'documentation' or 'user guide'.<|im_end|>\n<|im_start|>user\nCan you confirm if this feature also works for the Quick Shop section of my theme?<|im_end|>\n<|im_start|>assistant\nThe secondary image hover feature may or may not work for your Quick Shop section, depending on the configuration of your theme. Some themes include this feature in the Quick Shop section by default, while others may require additional customization. To check if this feature is available for the Quick Shop section of your theme, follow these steps:\n\n1. Go to the Quick Shop section where you would like to enable the feature. 2. Click on the Quick Shop settings icon (gear icon) and look for 'Image display' or 'Image hover'. 3. If available, select 'Show secondary image on hover'. 4. Save the changes. If this option is not available in your Quick Shop section settings, you may need to reach out to your theme developer for assistance with customizing your Quick Shop section to include this feature.<|im_end|>\n"}
[2025-09-26 18:18:14,200] [INFO] [real_accelerator.py:254:get_accelerator] Setting ds_accelerator to cuda (auto detect)
[2025-09-26 18:18:16,092] [INFO] [logging.py:107:log_dist] [Rank -1] [TorchCheckpointEngine] Initialized with serialization = False
Using auto half precision backend
PeftModelForCausalLM(
  (base_model): LoraModel(
    (model): MistralForCausalLM(
      (model): MistralModel(
        (embed_tokens): Embedding(32776, 4096)
        (layers): ModuleList(
          (0-31): 32 x MistralDecoderLayer(
            (self_attn): MistralAttention(
              (q_proj): lora.Linear4bit(
                (base_layer): Linear4bit(in_features=4096, out_features=4096, bias=False)
                (lora_dropout): ModuleDict(
                  (default): Dropout(p=0.1, inplace=False)
                )
                (lora_A): ModuleDict(
                  (default): Linear(in_features=4096, out_features=8, bias=False)
                )
                (lora_B): ModuleDict(
                  (default): Linear(in_features=8, out_features=4096, bias=False)
                )
                (lora_embedding_A): ParameterDict()
                (lora_embedding_B): ParameterDict()
                (lora_magnitude_vector): ModuleDict()
              )
              (k_proj): lora.Linear4bit(
                (base_layer): Linear4bit(in_features=4096, out_features=1024, bias=False)
                (lora_dropout): ModuleDict(
                  (default): Dropout(p=0.1, inplace=False)
                )
                (lora_A): ModuleDict(
                  (default): Linear(in_features=4096, out_features=8, bias=False)
                )
                (lora_B): ModuleDict(
                  (default): Linear(in_features=8, out_features=1024, bias=False)
                )
                (lora_embedding_A): ParameterDict()
                (lora_embedding_B): ParameterDict()
                (lora_magnitude_vector): ModuleDict()
              )
              (v_proj): lora.Linear4bit(
                (base_layer): Linear4bit(in_features=4096, out_features=1024, bias=False)
                (lora_dropout): ModuleDict(
                  (default): Dropout(p=0.1, inplace=False)
                )
                (lora_A): ModuleDict(
                  (default): Linear(in_features=4096, out_features=8, bias=False)
                )
                (lora_B): ModuleDict(
                  (default): Linear(in_features=8, out_features=1024, bias=False)
                )
                (lora_embedding_A): ParameterDict()
                (lora_embedding_B): ParameterDict()
                (lora_magnitude_vector): ModuleDict()
              )
              (o_proj): lora.Linear4bit(
                (base_layer): Linear4bit(in_features=4096, out_features=4096, bias=False)
                (lora_dropout): ModuleDict(
                  (default): Dropout(p=0.1, inplace=False)
                )
                (lora_A): ModuleDict(
                  (default): Linear(in_features=4096, out_features=8, bias=False)
                )
                (lora_B): ModuleDict(
                  (default): Linear(in_features=8, out_features=4096, bias=False)
                )
                (lora_embedding_A): ParameterDict()
                (lora_embedding_B): ParameterDict()
                (lora_magnitude_vector): ModuleDict()
              )
            )
            (mlp): MistralMLP(
              (gate_proj): lora.Linear4bit(
                (base_layer): Linear4bit(in_features=4096, out_features=14336, bias=False)
                (lora_dropout): ModuleDict(
                  (default): Dropout(p=0.1, inplace=False)
                )
                (lora_A): ModuleDict(
                  (default): Linear(in_features=4096, out_features=8, bias=False)
                )
                (lora_B): ModuleDict(
                  (default): Linear(in_features=8, out_features=14336, bias=False)
                )
                (lora_embedding_A): ParameterDict()
                (lora_embedding_B): ParameterDict()
                (lora_magnitude_vector): ModuleDict()
              )
              (up_proj): lora.Linear4bit(
                (base_layer): Linear4bit(in_features=4096, out_features=14336, bias=False)
                (lora_dropout): ModuleDict(
                  (default): Dropout(p=0.1, inplace=False)
                )
                (lora_A): ModuleDict(
                  (default): Linear(in_features=4096, out_features=8, bias=False)
                )
                (lora_B): ModuleDict(
                  (default): Linear(in_features=8, out_features=14336, bias=False)
                )
                (lora_embedding_A): ParameterDict()
                (lora_embedding_B): ParameterDict()
                (lora_magnitude_vector): ModuleDict()
              )
              (down_proj): lora.Linear4bit(
                (base_layer): Linear4bit(in_features=14336, out_features=4096, bias=False)
                (lora_dropout): ModuleDict(
                  (default): Dropout(p=0.1, inplace=False)
                )
                (lora_A): ModuleDict(
                  (default): Linear(in_features=14336, out_features=8, bias=False)
                )
                (lora_B): ModuleDict(
                  (default): Linear(in_features=8, out_features=4096, bias=False)
                )
                (lora_embedding_A): ParameterDict()
                (lora_embedding_B): ParameterDict()
                (lora_magnitude_vector): ModuleDict()
              )
              (act_fn): SiLU()
            )
            (input_layernorm): MistralRMSNorm((4096,), eps=1e-05)
            (post_attention_layernorm): MistralRMSNorm((4096,), eps=1e-05)
          )
        )
        (norm): MistralRMSNorm((4096,), eps=1e-05)
        (rotary_emb): MistralRotaryEmbedding()
      )
      (lm_head): Linear(in_features=4096, out_features=32776, bias=False)
    )
  )
)
trainable params: 20,971,520 || all params: 7,269,060,608 || trainable%: 0.2885
The following columns in the Training set don't have a corresponding argument in `PeftModelForCausalLM.forward` and have been ignored: content. If content are not expected by `PeftModelForCausalLM.forward`,  you can safely ignore this message.
***** Running training *****
  Num examples = 10,000
  Num Epochs = 1
  Instantaneous batch size per device = 1
  Total train batch size (w. parallel, distributed & accumulation) = 4
  Gradient Accumulation steps = 4
  Total optimization steps = 2,500
  Number of trainable parameters = 20,971,520
```


---
##  LoRA

![Lora 思想](/assets/images/fine-tuning/Lora1.png)

- 具体做法：在矩阵计算中增加一个旁系分支，旁系分支由两个低秩矩阵A和B组成。

- 做法：对指定参数增加额外的低秩矩阵，也就是在原始的PLM旁边，增加一个旁路(智泊的说法)

![Lora 训练中 和 训练完成发生了什么](/assets/images/fine-tuning/Lora2.png)

- 在优化的过程中，我们是不会对原始权重进行优化的，这也符合参数高效微调的特点：只更新部分参数

- 更新的这部分参数，就是`低秩矩阵A` 和 `低秩矩阵B`

> 训练完成后，是把这2个低秩矩阵和原始模型中的权重，进行合并

- 合并步骤： 将A*B 相乘的，得到的值和 W 是一样的，新的模型，就是合并之后的模型，看起来和 原始模型没有差别了
- 这样做的好处，相较于之前的 prompt-tuning, `不需要额外的计算量`
- 直白点说，一个模型，加了`LoRA` 合并之后，和 没加LoRA 之前，其实是一个模型
- 而 用prompt-tuning  or p-tuning or prefix-tuning 的话，终究是有一些额外的计算量


> LoRA 核心，一句话总结:

- 在每一个要计算的大的矩阵(权重)旁边，新起一条分支，
- 这个分支的话，是由两个小矩阵组成
- 那我更新的时候只更新这两个小矩阵
- 训练完成之后，再把它合并回去，这就是LoRA

### 实战部分

> 所需环境或者依赖: transformer、peft、accelerate

```python
from peft import LoraConfig, TaskType, get_peft_model

config = LoraConfig(task_type=TaskType.CAUSAL_LM)

# LoraConfig 参数配置， 比如 r：多少秩 ？ 
print(config)

# 为模型引入lora 配置，并打印model
model = get_peft_model(model, config)

model
# 打印这个model，随便看一层，能看到有 input_layernorm, self_attention(里面有query_key_value)
# query_key_value: 是一个 Linear(也就是全连接层) 里面有lora_A  和  lora_B
```

### 原理部分

#### 1. LoraConfig 这个类里，

- 能指定的参数有：`r`, `target_modules`, `lora_alpha`, `lora_dropout`, `bias`, `modules_to_save` 等
  - `target_modules` 是个数组，里面的值可以从导的模块里：`TRANSFORMERS_MODELS_TO_LORA_TARGET_MODULES_MAPPING`，点进去能看到好多，比如：`bloom`
  - `target_modules` 还支持指定正则表达式，config = LoraConfig(task_type=TaskType.CAUSAL_LM, target_modules=[".*\.1.*query_key_value"])
- `lora_alpha` 是对lora 这部分的权重，进行缩放的一个控制，lora的更新占的比重更大一些，就可以调整这个值
- `modules_to_save` 可以把你想训练的那部分存进去，它就会进行训练，而且会把这部分的权重保留下来，
- `modules_to_save` 你除了lora 部分以外，你还要训练哪些参数config = LoraConfig(..., modules_to_save=["word_embeddings"])

#### 2. 训练完之后，怎么进行合并的

- 权重合并

```py
merge_model = peft_model.merge_and_unload()

# 得到merge 之后的model, 和之前是一样的
# 用一个Question 去验证(或者叫推理) ，看结果是否一样
```

---


## IA3

- 通过可学习的向量对激活值进行抑制或放大。
- 具体来说，会对`K、V、FFN 三部分`的值进行调整
- 训练过程中同样冻结原始模型的权重，只更新可学习的向量部分。
- 训练完成后，与LoRA 类似，也可以将学习部分的参数与原始权重合并，没有额外的推理开销。

> 一句话描述： 通过一个`可学习的向量`, 然后对计算过程中的激活值, 进行抑制或放大，从而达到对整个模型进行调整的一个效果。

![Lora](/assets/images/fine-tuning/IA3-1.png)


1. 图中的lv lk  lff  就是对应上述提到的，会对`K、V、FFN 三部分`的值进行调整


- 优势： 真的调了非常非常少的参数，就可以让模型的效果非常好
- 具体使用哪种方案，看任务需求

### 实战部分
```python
from peft import IA3Config, TaskType, get_peft_model

config = IA3Config(task_type=TaskType.CAUSAL_LM)

# 注意里面的 feedforward_modules=
# 还有target_modules
print(config)


# 配置训练参数，重点注意：学习率:`learning_rate`, 官方推荐的是:3e-3
```

### 原理部分

#### 1. IA3Config 这个类里，

- 能指定的参数有：`target_modules`, `feedforward_modules`, `modules_to_save` 等
- 这些参数来自： `TRANSFORMERS_MODELS_TO_IA3_FEEDFORWARD_MODULES_MAPPIING` 和 `TRANSFORMERS_MODELS_TO_IA3_TARGET_MODULES_MAPPING`
- 这2个MAPPING 就是来指定，我在当前这个模型里面，哪一部分`是我要去进行IA3 这个适配的`

#### 2. 看里面的 `Linear`

- 看它的`forward`方法， 看 if self.is_feedforward  和 else 部分
  - 不是的话：先把数据经过这个全连接层, `F.linear(x, )`，再进行这个IA3 的Scale(或者叫 抑制或放大)
  - 是的话： 先对x 进行一个调整，然后再经过全连接层`F.linear()`, 相当于就是把可学习的向量lff， 先进行一个调整


#### 3.  调整`learning_rate`为: 3e-3, loss 下降会更明显


#### 4. 跟LoRA 很相似




