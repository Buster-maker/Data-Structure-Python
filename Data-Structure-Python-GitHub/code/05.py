class ListNode:  # 单链表节点
    def __init__(self, val, next=None):
        self.val = val  # 数据域
        self.next = next  # 指针域
def make_list(values):  # 根据数组创建链表
    head = None
    for x in reversed(values):  # 从后往前连接
        head = ListNode(x, head)
    return head
def show(head):  # 输出链表
    result = []
    while head:
        result.append(head.val)  # 保存当前值
        head = head.next  # 移到下一节点
    print(result)
def remove(head,k):
    dummy = ListNode(0,head)  # 处理删除头节点的情况
    slow = fast = dummy
    if k <= 0:
        return head  # 非法K
    for _ in range(k):
        if not fast.next:
            return head  # K超过长度
        fast = fast.next  # 快指针先行
    while fast.next:
        fast = fast.next
        slow = slow.next  # 同步移动
    slow.next = slow.next.next  # 跳过待删除节点
    return dummy.next
show(remove(make_list([1,2,3,4,5]),2))
