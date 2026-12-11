class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
def height(root):
    if root is None:
        return 0  # 空树高度
    return max(height(root.left), height(root.right)) + 1  # 较大高度加1
def count_nodes(root):
    if root is None:
        return 0  # 空树节点数
    return count_nodes(root.left) + count_nodes(root.right) + 1  # 加根节点
def count_leaves(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1  # 当前为叶子
    return count_leaves(root.left) + count_leaves(root.right)  # 汇总
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
print("高度：", height(root))
print("节点数量：", count_nodes(root))
print("叶子数量：", count_leaves(root))
