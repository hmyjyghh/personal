## 删除单链表倒数第K个节点

- 通过两个指针来实现,其中一个指针比另一个指针提前K个节点。
- 这样,当前面的指针到达链表末尾时,后面的指针正好位于需要删除的节点的前一个位置。

```py
# 定义链表节点的类
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val      # 节点存储的值
        self.next = next    # 指向下一个节点的指针

class Solution:
    def removeWithFromEnd(self, head: ListNode, n: int) -> ListNode:
        # 创建一个虚拟头节点，用于处理删除头节点的特殊情况
        dummy = ListNode(0)
        # 将虚拟头节点连接到原链表的头部
        dummy.next = head
        # 初始化两个指针，都指向虚拟头节点
        first = dummy
        second = dummy

        # 将第一个指针向前移动n+1个位置，使两个指针之间保持n个节点的间隔
        for __ in range(n + 1):
            first = first.next

        # 将两个指针同时向前移动，直到第一个指针到达链表末尾
        while first:
            first = first.next      # 第一个指针向前移动
            second = second.next    # 第二个指针向前移动

        # 此时第二个指针指向要删除节点的前一个节点
        # 通过修改指针来删除目标节点
        second.next = second.next.next

        # 返回虚拟头节点的下一个节点（即新链表的头节点）
        return dummy.next
```