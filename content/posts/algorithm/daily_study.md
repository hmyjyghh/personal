## 每日算法学习

### 贪心算法（Greedy Algorithm）

- 三种注释类型

1. 标题注释`"""函数名称注释等"""`
2. 单行注释
3. 多行注释

```py
def greedy_change(amount, denominations):
    """
    贪心算法找零：优先使用大面额
    :param amount: 需要找零的金额
    :param denominations: 货币面额（已按从大到小排序）
    :return: 找零的货币组合（字典：面额-数量）
    """
    change = {}
    # 遍历每个面额，从大到小
    for coin in denominations:
        if amount >= coin:
            # 计算当前面额的使用数量
            count = amount // coin
            change[coin] = count
            # 更新剩余需要找零的金额
            amount = amount % coin
        # 金额为0时提前退出
        if amount == 0:
            break
    # 若最终金额不为0，说明无法找零
    if amount != 0:
        return "无法用当前面额找零"
    return change

# 测试：人民币面额找零68元
denominations = [100, 50, 20, 10, 5, 1]
amount = 68
print(greedy_change(amount, denominations))  # 输出：{50: 1, 10: 1, 5: 1, 1: 3}
```

### 动态规划（Dynamic Programming, DP）

```py
def dp_change(amount, denominations):
    """
    动态规划找零：适用于任意面额，保证最少货币数量
    :param amount: 需要找零的金额
    :param denominations: 货币面额（任意顺序）
    :return: 最少货币数量（无法找零返回-1）
    """
    # 初始化dp数组：dp[0]=0，其余为无穷大
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    # 遍历每个金额，从1到目标金额
    for i in range(1, amount + 1):
        # 遍历所有面额
        for coin in denominations:
            # 若当前面额可用
            if i >= coin and dp[i - coin] != float('inf'):
                dp[i] = min(dp[i], dp[i - coin] + 1)

    # 若最终dp[amount]仍为无穷大，说明无法找零
    return dp[amount] if dp[amount] != float('inf') else -1

# 测试：非规范面额[1,3,4]找零6元
denominations = [1, 3, 4]
amount = 6
print(dp_change(amount, denominations))  # 输出：2（3+3，而非4+1+1）
```

#### 总结
1. **贪心算法**是找零问题的“快捷解法”，仅适用于面额为规范体系的场景，核心是“每次选最大面额”。
2. **动态规划**是找零问题的“通用解法”，能处理任意面额，核心是通过保存子问题解避免重复计算，保证最少货币数量。
3. 实际应用中，若面额是规范的（如日常货币），优先用贪心；若面额不规范，必须用动态规划。


### 可随时删除，练习使用

```py
amount = 31
l1 = [20, 10, 5, 1]

map_1 = {}


def test_fun(amount, l):
    for i in l:
        if amount >= i:
            # 计算当前面额的使用数量
            count = amount // i
            map_1[i] = count
            # 更新，剩余需要找的金额
            amount = amount % i
        # 金额为0时提前退出
        if amount == 0:
            break

    # 若最终金额不为0，则提示，无法找零
    if amount != 0:
        return "无法用当前面额找零"
    return map_1


print(test_fun(amount, l1))
```
