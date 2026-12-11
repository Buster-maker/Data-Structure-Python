class Node:
    def __init__(self, val):
        self.val = val  # 数据域
        self.next = None  # 指针域
def reverse(head):
    prev = None  # 前驱
    curr = head  # 当前节点
    while curr is not None:
        next_node = curr.next  # 保存后继
        curr.next = prev  # 反转指针
        prev = curr  # 前驱后移
        curr = next_node  # 当前节点后移
    return prev  # 新头节点
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head = reverse(head)
while head is not None:
    print(head.val, end=" -> ")
    head = head.next
print("None")
