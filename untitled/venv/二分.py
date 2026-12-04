class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
# @param root TreeNode类 
# @return int整型一维数组
#
class Solution:
    def qianxu(self,list:List[int],root:TreeNode):
        if root == None:
            return
        else:
            list.append(root.val)
            self.qianxu(list, root.left)
            self.qianxu(list, root.right)
    def preorderTraversal(self , root: TreeNode) -> List[int]:
        # write code here
        list = []
        self.qianxu(list,root)
        return list