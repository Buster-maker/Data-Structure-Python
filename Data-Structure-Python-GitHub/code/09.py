class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def depth(r):
    if not r:
        return 0  # 空树
    return 1 + max(depth(r.left),depth(r.right))  # 取较高子树
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(depth(root))
