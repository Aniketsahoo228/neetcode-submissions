class TrieNode:
    def __init__(self):
        self.child = {}
        self.end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()    

    def addWord(self, word: str) -> None:
        cur  = self.root
        for ch in word:
            if ch not in cur.child:
                cur.child[ch] = TrieNode()
            cur = cur.child[ch]   
        cur.end= True     

    def search(self, word: str) -> bool:
        def dfs(i , node):
            if i == len(word):
                return node.end
            
            ch = word[i]

            if ch == ".":
                for childs in node.child.values():
                    if dfs(i + 1 , childs):
                        return True

                return False

            if ch not in node.child:
                return False
            return dfs(i + 1 , node.child[ch])

        return dfs(0 , self.root)
                    