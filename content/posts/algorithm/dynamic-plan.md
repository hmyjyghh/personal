## 动态规划

### 1. 01背包问题

给你一个可装载重量为W的背包和N个物品, 每个物品有重量和价值两个属性。其中第i个物品的重量为wt[i], 价值为val[i], 现在让你用这个背包装物品, 最多能装的价值是多少？

举例如下：
N = 3(3个物品), W = 4(背包容量4)
wt = [2, 1, 2]
val = [4, 2, 3]
算法返回6, 选择前两件物品装进背包, 总重量 3 小于 W, 可以获得最大价值 6.

### 2. 动态规划解题思路

一、明确 [状态] 和 [选择]
    可选物品
    背包的容量限制

    所以状态有两个:
    1. 可选择的物品
    2. 背包的容量

    所以选择有两个:  非0即1
    1. 装进背包
    2. 不装进背包

```
for 状态1 in 状态1的所有取值
  for 状态2 in 状态2的所有取值
    dp[状态1][状态2] = 选择[选择1, 选择2]
```

二、明确dp数组的定义

状态有两个, 二维dp数组

dp[i][w] = 对于前i个物品, 当前背包的容量为w, 这种情况下可以装的最大价值是dp[i][w];

dp[0][w] = 0
dp[i][0] = 0

dp[3][5] = 6，对于所有物品，如果只对前3个进行选择，当背包容量为5的时候, 最多能装下的价值是6

```
let dp[N+1][W+1]
dp[0][x] = 0
dp[x][0] = 0
for 状态1 in 状态1的所有取值
  for 状态2 in 状态2的所有取值
    dp[状态1][状态2] = 选择[把物品i装进背包, 物品i不装进背包]

return dp[N][W]
```

三、状态转移方程怎么写？

dp[i][w] 对于前i个物品, 当前背包的容量为w,这种情况下可以装下的最大价值是dp[i][w];

1. 如果没有把第i个物品装进背包

dp[i][w] = dp[i-1][w]

2. 如果把第i个物品装进背包了

第i个物品的价值是val[i-1]
第i个物品的重量是wt[i-1]

dp[i][w] = dp[i-1][w-wt[i-1]] + val[i-1]

```
for i in [1..N]
  for w in [1..W]
    dp[i][w] = Math.max(
      dp[i-1][w],
      dp[i-1][w-wt[i-1]] + val[i-1]
    )

```

四、把伪代码转换为代码

```js
/**
 * 0-1背包问题
 * @param {Number} W 背包容量
 * @param {Object} N 物品总数
 * @param {Array} wt 物品重量数组
 * @param {Array} val 物品价值数组
 * @return {Number} 背包能装下的最大价值
 */

function knapsack(W, N, wt = [], val = []) {
	// N + 1 or W + 1  真实的物品不会从0开始
	const dp = Array.from(new Array(N + 1), () => new Array(W + 1).fill(0)); // 声明一个二维数组

	console.log(dp)
	for (let i = 1; i <= N; i++) { // 1 2 3
		for (let w = 1; w <= W; w++) { // 1 2 3 4
      // console.log(w, i - 1, wt[i - 1]) // [2, 1, 3];
			if (w - wt[i - 1] < 0) { // w - wt[i - 1] 这个可能会小于0 
				dp[i][w] = dp[i - 1][w]
			} else {
				dp[i][w] = Math.max(
					dp[i - 1][w],
					dp[i - 1][w - wt[i - 1]] + val[i - 1]
				)
			}
		}
	}

	return dp[N][W]
}

const W = 4;
const N = 3;
const wt = [2, 1, 3];
const val = [4, 2, 3];

console.log(knapsack(W, N, wt, val))
```