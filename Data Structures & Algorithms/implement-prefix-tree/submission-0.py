class TrieNode:
    def __init__(self):
        self.children={}
        self.isend=False
class PrefixTree:

    def __init__(self):
        self.root=TrieNode()

    def insert(self, word: str) -> None:
        temp=self.root
        for c in word:
            if c not in temp.children:
                temp.children[c]=TrieNode()
            temp=temp.children[c]
        temp.isend=True

    def search(self, word: str) -> bool:
        temp=self.root
        for c in word:
            if c not in temp.children:
                return False
            temp=temp.children[c]
        return temp.isend

    def startsWith(self, prefix: str) -> bool:
        temp=self.root
        for c in prefix:
            if c not in temp.children:
                return False
            temp=temp.children[c]
        return True
        