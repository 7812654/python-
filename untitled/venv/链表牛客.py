class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

class Solution:
    def reverse(self,head,k):
        q = head
        n = k
        while n and q :#当n还未走满k步且q还未到尾节点
            q = q.next
            n  -= 1
        if n > 0 and q == None:#如果n还没走满k步q就到了尾节点则无需反转直接原样输出
            return head
        fast = head##当n还未走满k步且q还未到尾节点，开始反转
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
    def reverseKGroup(self , head: ListNode, k: int) -> ListNode:
        # write code here
        empty = ListNode(0)
        empty.next = head
        cur = empty
        while cur:
            cur.next = self.reverse(cur.next,k)#反转当前组
            n = k
            while n and cur:#反转完一组后，让cur走到组的最后一个节点，以便开始下一组的反转
                cur = cur.next
                n -=1

        return empty.next
        