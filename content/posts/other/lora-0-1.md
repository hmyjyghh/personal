`requires_grad` 是 PyTorch 中张量的一个重要属性，用于**控制梯度计算和参数更新**。

## 1. 基本含义

- `requires_grad=True`：**需要计算梯度**，参与反向传播和参数更新
- `requires_grad=False`：**不需要计算梯度**，在训练过程中被冻结

## 2. 在 LoRA 中的作用

在你手撕 LoRA 类的场景中：

```python
# 冻结原来的层的参数
for param in self.base_layer.parameters():
  param.requires_grad = False
```

这意味着：
- ✅ **原始权重被冻结**，不参与训练
- ✅ **只有 LoRA 的适配器参数会被更新**
- ✅ **大幅减少训练参数量和内存占用**

## 3. 实际示例

```python
import torch
import torch.nn as nn

# 假设这是你的原始线性层
class LoRAWrapper(nn.Module):
    def __init__(self, base_layer, rank=4):
        super().__init__()
        self.base_layer = base_layer
        self.lora_A = nn.Linear(base_layer.in_features, rank, bias=False)
        self.lora_B = nn.Linear(rank, base_layer.out_features, bias=False)
        
        # 冻结原始层参数
        for param in self.base_layer.parameters():
            param.requires_grad = False  # 🎯 关键步骤！
        
        # LoRA 参数默认 requires_grad=True
        # 所以只有这些参数会被训练
    
    def forward(self, x):
        base_output = self.base_layer(x)
        lora_output = self.lora_B(self.lora_A(x))
        return base_output + lora_output
```

## 4. 验证效果

```python
# 创建模型
linear_layer = nn.Linear(10, 5)
lora_model = LoRAWrapper(linear_layer)

# 检查参数状态
for name, param in lora_model.named_parameters():
    print(f"{name}: requires_grad = {param.requires_grad}")

# 输出示例：
# base_layer.weight: requires_grad = False  # ❌ 冻结
# base_layer.bias: requires_grad = False    # ❌ 冻结  
# lora_A.weight: requires_grad = True       # ✅ 训练
# lora_B.weight: requires_grad = True       # ✅ 训练
```

## 5. 为什么重要？

1. **参数效率**：只训练少量 LoRA 参数，而不是整个模型
2. **防止灾难性遗忘**：保持预训练权重不变
3. **内存优化**：减少梯度计算的内存开销
4. **训练稳定性**：避免破坏预训练的知识

这就是 LoRA 能够高效微调大模型的核心机制！