
class Solution:
    def candy(self , arr: List[int]) -> int:
        # write code here
        s =[1] * len(arr)
        for i in range(1,len(arr)):#先从左往右遍历，看右邻居分数是否比较高，若高，右邻居在左邻居的基础上+1
            if arr[i] > arr[i-1]:
                s[i] = s[i-1] + 1
        for i in range(len(arr)-2,-1,-1):#后从右往左看是否递增
            if arr[i] >arr[i+1]:
                s[i] = max(s[i],s[i+1]+1)#此时右邻居已经确定，所以左边的得在自己和（右+1）中选其大
        return sum(s)