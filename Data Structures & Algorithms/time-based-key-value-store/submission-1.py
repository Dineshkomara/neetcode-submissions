class newNode():
    def __init__(self,val,time):
        self.time=time
        self.val=val
        self.next=None

class TimeMap:

    def __init__(self):
        self.m={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.m:
            root=self.m[key] 
            while root.next:
                root=root.next
            root.next=newNode(value,timestamp)
        else:
            self.m[key]=newNode(value,timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key in self.m:
            root=self.m[key]
            while root.next:
                if root.time <= timestamp and root.next.time > timestamp:
                    return root.val
                root=root.next
            if timestamp >= root.time:
                return root.val
        return str("")