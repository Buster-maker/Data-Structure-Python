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
def middle(head):
    slow = fast = head  # 同时从头出发
    while fast and fast.next:
        slow = slow.next  # 一步
        fast = fast.next.next  # 两步
    return slow  # 中间节点
head = make_list([1,2,3,4,5])
print(middle(head).val)
