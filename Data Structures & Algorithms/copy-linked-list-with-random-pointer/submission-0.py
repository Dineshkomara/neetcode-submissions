"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        l={}
        temp=head
        root=Node(-200)
        temp1=root
        while temp:
            temp1.next=Node(temp.val)
            temp=temp.next
            temp1=temp1.next
        root=root.next
        temp=head
        temp1=root
        while temp:
            l[temp]=temp1
            temp=temp.next
            temp1=temp1.next
        l[None]=None
        temp=head
        temp1=root
        while temp:
            temp1.random=l[temp.random]
            temp=temp.next
            temp1=temp1.next
        return root

            