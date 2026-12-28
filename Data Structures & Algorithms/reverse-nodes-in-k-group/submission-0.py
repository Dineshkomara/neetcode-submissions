# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        prevhead=ListNode(-10000)
        prevhead.next=head
        temp=head
        count=0
        while temp:
            count+=1
            if not count % k :
                next=temp.next
                temp.next=None
                reversed=self.reverse(prevhead.next)
                prevhead.next=reversed
                while prevhead.next:
                    prevhead=prevhead.next
                prevhead.next=next
                temp=next
                if count==k:
                    head=reversed
            else:
                temp=temp.next
        return head
    def reverse(self,root):
        temp=root
        prev=None
        while temp:
            next=temp.next
            temp.next=prev
            prev=temp
            temp=next
        return prev



