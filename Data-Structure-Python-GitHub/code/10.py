class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def count(r):
    if not r:
        return 0  # 空树没有节点
    return 1 + count(r.left) + count(r.right)  # 累加子树
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(count(root))
