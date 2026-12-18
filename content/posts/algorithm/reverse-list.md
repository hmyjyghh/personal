```py
# 定义链表节点的类
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val      # 节点存储的值
        self.next = next    # 指向下一个节点的指针

class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        # 初始化前置节点为None（因为反转后原头节点会变成尾节点）
        prev = None
        # 当前节点从链表头开始
        curr = head
        
        # 遍历链表，直到当前节点为空（即到达链表末尾）
        while curr:
            # 临时保存当前节点的下一个节点，防止丢失后续链表
            next_temp = curr.next
            # 反转操作：将当前节点的next指针指向前一个节点
            curr.next = prev
            # 前一个节点移动到当前位置，为下一次反转做准备
            prev = curr
            # 当前节点移动到下一个节点，继续遍历
            curr = next_temp
        
        # 返回反转后的链表头节点（此时prev指向原链表的最后一个节点）
        return prev
```







**算法可视化理解：**

假设链表：`1 -> 2 -> 3 -> 4 -> 5 -> None`

```
初始状态：
prev = None, curr = 1

第1次循环：
保存 next_temp = 2
curr.next = None (1->None)
prev = 1
curr = 2
现在：None <- 1, 2->3->4->5->None

第2次循环：
保存 next_temp = 3
curr.next = 1 (2->1)
prev = 2
curr = 3
现在：None <- 1 <- 2, 3->4->5->None

... 以此类推，直到最后得到：None <- 1 <- 2 <- 3 <- 4 <- 5
返回 prev 指向 5
```