class Node:
    def __init__(self,val):
        self.val=val
        self.next=set()
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not prerequisites:
            return True
        m={}
        for i,j in prerequisites:
            if i not in m:
                m[i]=Node(i)
            if j not in m:
                m[j]=Node(j)
            m[i].next.add(m[j])
        def dfs(root,visited):
            if root in visited:
                return False
            visited.add(root)
            for i in root.next:
                if not dfs(i,visited):
                    return False
                visited.remove(i)
            return True

        for i in m.keys():
            visited=set()
            if not dfs(m[i],visited):
                return False
        return True