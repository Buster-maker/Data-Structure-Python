class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def height(r):
    if not r: return 0  # 空树
    a,b = height(r.left),height(r.right)  # 左右高度
    if a == -1 or b == -1 or abs(a-b)>1:
        return -1  # 不平衡标记
    return max(a,b)+1
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(height(root)!=-1)
root.left.left.left = TreeNode(8)  # 加长左链
root.left.left.left.left = TreeNode(9)
print(height(root)!=-1)
