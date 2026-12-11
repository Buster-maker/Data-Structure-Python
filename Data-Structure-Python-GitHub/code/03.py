class ListNode:  # 单链表节点
    def __init__(self, val, next=None):
        self.val = val  # 数据域
        self.next = next  # 指针域
def has_cycle(head):
    slow = fast = head  # 初始化双指针
    while fast and fast.next:
        slow = slow.next  # 慢指针一步
        fast = fast.next.next  # 快指针两步
        if slow is fast:  # 比较节点身份
            return True
    return False  # 到达末尾则无环
head = ListNode(1,ListNode(2,ListNode(3)))
print(has_cycle(head))
head.next.next.next = head.next  # 构造环
print(has_cycle(head))
