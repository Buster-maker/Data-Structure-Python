class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def count_degree(r,k):
    if not r:
        return 0  # 空树
    degree = int(r.left is not None) + int(r.right is not None)  # 孩子数
    return int(degree == k) + count_degree(r.left,k) + count_degree(r.right,k)
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
for k in range(3):
    print(k,count_degree(root,k))  # 输出各度数节点数量
