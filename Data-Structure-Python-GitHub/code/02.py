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
def merge(a,b):
    dummy = ListNode(0)  # 虚拟头节点
    tail = dummy  # 合并链表尾部
    while a and b:
        if a.val <= b.val:
            tail.next = a  # 连接较小节点
            a = a.next  # 移动A指针
        else:
            tail.next = b  # 连接B节点
            b = b.next  # 移动B指针
        tail = tail.next  # 更新尾部
    tail.next = a if a else b  # 接上剩余部分
    return dummy.next
show(merge(make_list([1,3,5]),make_list([2,4,6])))
