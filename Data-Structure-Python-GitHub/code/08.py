class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
from collections import deque  # 双端队列
def level_order(r):
    q = deque([r]) if r else deque()
    out = []
    while q:
        x = q.popleft()  # 队首出队
        out.append(x.val)
        if x.left: q.append(x.left)  # 左孩子入队
        if x.right: q.append(x.right)  # 右孩子入队
    return out
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(level_order(root))
