# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        temp=head
        n=0
        while temp:
            n+=1
            temp=temp.next
        half=n//2
        temp=head
        count=0
        while temp:
            count+=1
            if count == half:
                break
            temp=temp.next
        second=temp.next
        temp.next=None
        prev=None
        while second:
            temp=second.next
            second.next=prev
            prev=second
            second=temp
        temp=head
        while temp and prev:
            pn=prev.next
            tn=temp.next
            temp.next=prev
            prev.next=tn
            st=prev
            prev=pn
            temp=tn
        if prev:
            st.next=prev
