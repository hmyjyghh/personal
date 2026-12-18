```py
import torch.nn as nn

def replace_linear_with_lora(
  module: nn.Module,
  r: int = 8,
  alpha: int = 16,
  dropout_p: float = 0.0,
  embed_requires_grad: bool = False,      # embedding 层是否训练
  norm_requires_grad: bool = False,       # norm 层是否训练
  head_requires_grad: bool = False,       # lm_head 层是否训练（Causal LM才有）
  test_mode: bool = False,                # 测试模式，用于控制 lora_B 是否为全零
):
  """
  找到 module 中所有线性层并递归替换
  """
  for name, child in module.named_children():
    # 先处理额外的层，lm_head 也是 linear，所以先处理
    if any(s in name for s in ['embed', 'norm', 'lm_head']):
      requires_grad = embed_requires_grad if 'embed' in name \
                      else norm_requires_grad if 'norm' in name \
                      else head_requires_grad
      for param in child.parameters():
        param.requires_grad = requires_grad
    # 替换所有线性层，QLoRA 做法
    elif isinstance(child, nn.Linear):
      lora_linear = LoraLinear(child, r=r, alpha=alpha, dropout_p=dropout_p, test_mode=test_mode)
      setattr(module, name, lora_linear)
    # 递归向下替换
    else:
        replace_linear_with_lora(
          child, r, alpha, dropout_p,
          embed_requires_grad, norm_requires_grad, head_requires_grad,
          test_mode=test_mode
        )
```