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
def reverse(head):
    prev = None  # 已逆置部分的头
    curr = head  # 待处理节点
    while curr:
        nxt = curr.next  # 保存后继
        curr.next = prev  # 反转指针
        prev = curr  # 更新已逆置部分
        curr = nxt  # 继续处理
    return prev  # 新头节点
head = make_list([1,2,3,4])
show(reverse(head))  # 输出逆置结果
