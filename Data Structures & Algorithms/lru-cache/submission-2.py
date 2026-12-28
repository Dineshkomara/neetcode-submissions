class Node:
    def __init__(self,val,key):
        self.val=val
        self.key=key
        self.next=None
        self.prev=None

class LRUCache:

    def __init__(self, capacity: int):
        self.m={}
        self.count=0
        self.c=capacity
        self.head=Node(-1,-1)
        self.tail=Node(-1,-1)
        self.head.next=self.tail
        self.tail.prev=self.head

    def get(self, key: int) -> int:
        if key not in self.m:
            return -1
        n=self.m[key]
        n.prev.next=n.next
        n.next.prev=n.prev
        n.prev=self.tail.prev
        self.tail.prev.next=n
        n.next=self.tail
        self.tail.prev=n
        return n.val
    def put(self, key: int, value: int) -> None:
        if key in self.m:
            n=self.m[key]
            n.val=value
            n.prev.next=n.next
            n.next.prev=n.prev
            n.prev=self.tail.prev
            self.tail.prev.next=n
            n.next=self.tail
            self.tail.prev=n
        else:
            if self.count == self.c:
                n=self.head.next.key
                self.head.next=self.head.next.next
                self.head.next.prev=self.head
                self.count-=1
                del self.m[n]
            self.count+=1
            n=Node(value,key)
            n.prev=self.tail.prev
            self.tail.prev.next=n
            n.next=self.tail
            self.tail.prev=n
            self.m[key]=n

            
            



