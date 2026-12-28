class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        m={chr(ord('A')+x):0 for x in range(26)}
        for i in tasks:
            m[i]+=1
        maxi=max(m.values())
        c=0
        for i in m.values():
            if i == maxi:
                c+=1
        if n*maxi >= len(tasks):
            return (maxi-1)*n + maxi + c-1
        return len(tasks)