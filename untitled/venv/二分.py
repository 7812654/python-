from re import S
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
# @param root TreeNode类 
# @return int整型一维数组
class Solution:
    def zhongxu(self,list:List[int],root:TreeNode):
        if root == None:
            return
        else:
            self.zhongxu(list,root.left)#先遍历左子树
            list.append(root.val)#再遍历根
            self.zhongxu(list,root.right)#最后遍历右子树
    def inorderTraversal(self , root: TreeNode) -> List[int]:#返回整型列表
        # write code here
        list = []#添加遍历结果的list
        self.zhongxu(list,root)#调用中序遍历
        return list#输出结果