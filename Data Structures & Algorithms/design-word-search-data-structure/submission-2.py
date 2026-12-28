class TrieNode:
    def __init__(self):
        self.children={}
        self.isEnd=False

class WordDictionary:

    def __init__(self):
        self.root=TrieNode()

    def addWord(self, word: str) -> None:
        temp=self.root
        for c in word:
            if c not in temp.children:
                temp.children[c]=TrieNode()
            temp=temp.children[c]
        temp.isEnd=True

    def search(self, word: str) -> bool:
        def dfs(word,node):
            if not word:
                return node.isEnd
            res=False
            if word[0] == '.':
                for i in node.children.keys():
                    res=res or dfs(word[1:],node.children[i])
            elif word[0] in node.children:
                res=res or dfs(word[1:],node.children[word[0]])
            else:
                return False
            return res
        return dfs(word,self.root)