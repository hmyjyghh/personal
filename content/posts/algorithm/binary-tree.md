---
title: 二叉树
top: false
cover: false
toc: true
mathjax: true
date: 2021-11-29 18:43:23
password:
summary:
tags:
  - 二叉树
categories:
---

## 二叉树

- 层序遍历的各种变形题目

- 队列相关的例题

### 1. 从上到下打印二叉树

从上到下打印出二叉树的每个节点，同一层的节点按照从左到右的顺序打印。

```js
// eg: 给定二叉树: [3,9,20,null,null,15,7]

//   3
//  / \
// 9  20
//   /  \
//  15   7

// 输出： [3,9,20,15,7]

/**
 * Definition for a binary tree node.
 * function TreeNode(val) {
 *  this.val = val;
 *  this.left = this.right = null
 * }
 */

/**
 * @param {TreeNode} root
 * @return {number[]}
 */
var levelOrder = function(root) {
	if(!root) {
		return []
	}
	
	const quene = [root]
	const res = []
	
	while(quene.length) {
		const node = quene.shift() // 拿到当前要推入的节点
		res.push(node.val)
		
		if(node.left) {
			quene.push(node.left)
		}
		
		if(node.right) {
			quene.push(node.right)
		}
	}
	
	return res
}
```

### 2. 从上到下打印二叉树, 每一层打印到一行

从上到下按层打印出二叉树，同一层的节点按照从左到右的顺序打印， 每一层打印到一行。

```js
// eg: 给定二叉树: [3,9,20,null,null,15,7]

//   3
//  / \
// 9  20
//   /  \
//  15   7

// 输出： 
// [
// 	[3],
// 	[9, 20],
// 	[15, 7]
// ]
```

```js
var levelOrder = function(root) {
	if(!root) {
		return []
	}
	
	const quene = [root]
	const res = []
	
	while(quene.length) {
		const temp = [];
		for(let i = quene.length; i > 0; i--) { // 倒着来  quene.length是固定的 每次都会遍历quene.length次
			const node = quene.shift()
			temp.push(node.val)

			if(node.left) {
				quene.push(node.left)
			}
			
			if(node.right) {
				quene.push(node.right)
			}
		}

		res.push(temp)
	}
	
	return res
}
```

### 4. 二叉树光照节点
从右侧有一束光照过来，请输出光能照到的所有节点。

```js
// eg: 给定二叉树: [3,9,20,null,null,15,7]

//   3
//  / \
// 9  20
//   /  \
//  15   7
// /
// 16


// 输出： 
// [3, 20, 7, 16]
```

其实就是输出每一行的最后一个元素

```js
var levelOrder = function(root) {
	if(!root) {
		return []
	}
	
	const quene = [root]
	const res = []
	
	while(quene.length) {
		let lastVal = null

		for(let i = quene.length; i > 0; i--) { // 倒着来  quene.length是固定的 每次都会遍历quene.length次
			const node = quene.shift()
			lastVal = node.val

			if(node.left) {
				quene.unshift(node.left)
			}
			
			if(node.right) {
				quene.unshift(node.right)
			}
		}
		if(lastVal) {
			res.push(temp)
		}
		
	}
	
	return res
}
```

### 10. 二叉树层序遍历模板

```js
var levelOrder = function(root) {
	if(!root) {
		return []
	}
	
	const quene = [root]
	const res = []
	
	while(quene.length) {
		
	}
	
	return res
}
```