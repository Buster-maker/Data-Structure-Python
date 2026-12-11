from collections import deque  # 队列
class TreeNode:
    def __init__(self, val):
        self.val = val  # 数据
        self.left = None  # 左孩子
        self.right = None  # 右孩子
def preorder(root):
    if root is None:
        return
    print(root.val, end=" ")  # 根
    preorder(root.left)  # 左
    preorder(root.right)  # 右
def inorder(root):
    if root is None:
        return
    inorder(root.left)  # 左
    print(root.val, end=" ")  # 根
    inorder(root.right)  # 右
def postorder(root):
    if root is None:
        return
    postorder(root.left)  # 左
    postorder(root.right)  # 右
    print(root.val, end=" ")  # 根
def levelorder(root):
    if root is None:
        return
    queue = deque([root])  # 根入队
    while queue:
        node = queue.popleft()  # 出队
        print(node.val, end=" ")
        if node.left:
            queue.append(node.left)  # 左孩子入队
        if node.right:
            queue.append(node.right)  # 右孩子入队
root = TreeNode("A")
root.left = TreeNode("B")
root.right = TreeNode("C")
root.left.left = TreeNode("D")
root.left.right = TreeNode("E")
root.right.left = TreeNode("F")
root.right.right = TreeNode("G")
print("先序：")
preorder(root)
print("\n中序：")
inorder(root)
print("\n后序：")
postorder(root)
print("\n层序：")
levelorder(root)
