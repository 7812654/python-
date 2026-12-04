# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
# @param nums int整型一维数组
# @param target int整型
# @return int整型
#
class Solution:
    def search(self , nums: List[int], target: int) -> int:
        # write code here
        left = 0
        right = len(nums) -1
        while left <= right:
            mid = (left + right) // 2 #整除
            if target > nums[mid]: #mid为下标值，tar需与mid下标值对应的数进行对比，所以是nums[mid]
                left = mid + 1
            elif target < nums[mid]:
                right = mid - 1
            else:
                return mid
        return -1
