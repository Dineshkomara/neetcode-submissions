# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        temp=l1
        n1=0
        while temp:
            n1 = n1 * 10 + temp.val
            temp=temp.next
        temp=l2
        n2=0
        while temp:
            n2 = n2*10 +temp.val
            temp=temp.next
        n1=int(str(n1)[::-1])
        n2=int(str(n2)[::-1])
        n3=n1+n2
        root =temp = ListNode(0)
        if not n3: return root
        while n3:
            rem=n3%10
            temp.next=ListNode(rem)
            n3=n3//10
            temp=temp.next
        return root.next