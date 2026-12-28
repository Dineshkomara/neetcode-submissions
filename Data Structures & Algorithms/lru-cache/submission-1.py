class LRUCache:

    def __init__(self, capacity: int):
        self.m={}
        self.c=capacity
        self.keys=[]

    def get(self, key: int) -> int:
        if key not in self.keys:
            print(self.keys)
            return -1
        self.keys.remove(key)
        self.keys.insert(0,key)
        self.keys
        return self.m[key]
    def put(self, key: int, value: int) -> None:
        if key not in self.keys:
            self.keys.insert(0,key)
            self.m[key]=value
            if len(self.keys)>self.c:
                self.keys.pop()
        else:
            self.keys.remove(key)
            self.keys.insert(0,key)
            self.m[key]=value