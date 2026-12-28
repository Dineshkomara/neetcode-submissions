class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        m=defaultdict(list)
        for i,j in edges:
            m[i].append(j)
            m[j].append(i)
        visited=set()
        def dfs(node,prev):
            if node in visited:
                return False
            visited.add(node)
            for i in m[node]:
                if i != prev and not dfs(i,node):
                    return False
            return True
        res=dfs(0,-1)
        if len(visited) != n:
            return False
        return res

        
        



            

        
