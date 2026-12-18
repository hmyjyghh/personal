## 最长上升子序列

最长上升子序列算法： 就是在一个序列中，求长度最长且顺序是升序的子序列

```js
// 1, 5, 2, 4, 6, 0, 7 -> 1, 2, 4, 6, 7

// 0 8 4 12 2 10 6 4 1 9 5 13
// 0
// 0 8
// 0 8 4 ❌
// 0 8 12 
// 0 8 12 2 ❌
// ...
// 0 8 12 13 | 0 4 9 13 | ... 

function lis(arr) {
	let len = arr.length,
		result = [],
		dp = new Array(len).fill(1);

	for (let i = 0; i < len; i++) {
		result.push([i])
	}

	for (let i = len - 1; i >= 0; i--) {
		let cur = arr[i],
			nextIndex = undefined
		if (cur === -1) continue

		for (let j = i + 1; j < len; j++) {
			let next = arr[j]
			if (cur < next) {
				let max = dp[j] + 1
				if (max > dp[i]) {
					nextIndex = j
					dp[i] = max
				}
			}
		}
		if (nextIndex !== undefined) result[i] = [...result[i], ...result[nextIndex]]
	}
	let index = dp.reduce((prev, cur, i, arr) => cur > arr[prev] ? i : prev, dp.length - 1)
	return result[index]
}
```

### 简单示例
```js
// [a, b, c, d]  
// [d, a, b, c]
// 最快的 d 移动到第一个，a b c 不要动 （最长上升子序列算法）
// 不动的 d，d a ... d a b  ... d a b c
```

```js
const lengthOfLIS = (nums) => {
	let dp = Array(nums.length).fill(1);
	let result = 1;

	for(let i = 1; i < nums.length; i++) {
		for(let j = 0; j < i; j++) {
			if(nums[i] > nums[j]) {
				dp[i] = Math.max(dp[i], dp[j]+1);
			}
		}
		result = Math.max(result, dp[i]);
	}

	return result;
};
```

## 参考资料
- [最长上升子序列算法](https://en.wikipedia.org/wiki/Longest_increasing_subsequence)