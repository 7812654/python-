
class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

class Solution:
    def reverse(self,head,k):
        fast = head
        slow = head
        pre = None
        while k:
            fast = fast.next
            slow.next = pre
            pre = slow
            slow = fast
            k -= 1
        head.next = fast
        return pre
    def reverseBetween(self , head: ListNode, m: int, n: int) -> ListNode:
        # write code here
        empty = ListNode(0)
        empty.next = head
        cur = empty
        k = n-m+1
        while m -1 and cur:
            cur = cur.next
            m -=1

        cur.next = self.reverse(cur.next,k)
        return empty.next
        