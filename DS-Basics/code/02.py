class Node:
    def __init__(self, val):
        self.val = val  # 数据域
        self.next = None  # 指针域
def insert(node, value):
    new_node = Node(value)  # 创建节点
    new_node.next = node.next  # 连接后继
    node.next = new_node  # 连接新节点
def delete(node):
    if node.next is not None:
        node.next = node.next.next  # 跳过待删除节点
def traverse(head):
    while head is not None:
        print(head.val, end=" -> ")  # 输出节点
        head = head.next  # 后移
    print("None")
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
traverse(head)
insert(head, 15)
traverse(head)
delete(head)
traverse(head)
