class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        m=defaultdict(set)
        res=[]
        for i,j in prerequisites:
            m[i].add(j)
        visited=set()
        added={x:False for x in range(numCourses)}
        def dfs(i):
            if i in visited: return False
            if not m[i]:
                if not added[i]:
                    res.append(i)
                    added[i]=True
                return True
            visited.add(i)
            for j in m[i]:
                if not dfs(j):
                    return False
            visited.remove(i)
            if not added[i]:
                res.append(i)
                added[i]=True
            m[i]=set()
            return True
        for i in range(numCourses):
            if not dfs(i):
                return []
        return res