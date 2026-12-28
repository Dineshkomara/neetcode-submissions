class TrieNode:
    def __init__(self):
        self.children={}
        self.isend=False
class Trie:
    def __init__(self):
        self.root=TrieNode()
    def addword(self,word: str) -> None:
        temp=self.root
        for c in word:
            if c not in temp.children:
                temp.children[c]=TrieNode()
            temp=temp.children[c]
        temp.isend=True
    def ispresent(self,word: str) -> bool:
        temp=self.root
        for c in word:
            if c not in temp.children:
                return False
            temp=temp.children[c]
        return temp.isend
    def isprefix(self,word: str) -> bool:
        temp=self.root
        for c in word:
            if c not in temp.children:
                return False
            temp=temp.children[c]
        return True
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        res=set()
        ob=Trie()
        for word in words:
            ob.addword(word)
        visited=set()
        row,col=len(board),len(board[0])
        def dfs(i,j,c):
            if not 0<=i<row or not 0<=j<col:
                return
            word=c+board[i][j]
            if (i,j) in visited or not ob.isprefix(word):
                return
            if ob.ispresent(word):
                res.add(word)
            visited.add((i,j))
            dfs(i+1,j,word)
            dfs(i-1,j,word)
            dfs(i,j+1,word)
            dfs(i,j-1,word)
            visited.remove((i,j))

        for i in range(row):
            for j in range(col):
                dfs(i,j,"")
        return list(res)
        








