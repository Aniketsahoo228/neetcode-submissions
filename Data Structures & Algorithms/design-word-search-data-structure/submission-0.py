class TrieNode:
    def __init__(self):
        self.children = {}      # letter -> next node
        self.end = False        # True if a word ends at this node

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()    # create the path if missing
            cur = cur.children[ch]               # step forward
        cur.end = True                           # mark the word's last letter

    def search(self, word: str) -> bool:

        def dfs(i, node):
            if i == len(word):
                return node.end                  # all letters used: is this a real word end?

            ch = word[i]

            if ch == ".":
                for child in node.children.values():
                    if dfs(i + 1, child):        # try every possible letter
                        return True
                return False

            if ch not in node.children:
                return False                     # no path for this letter
            return dfs(i + 1, node.children[ch])

        return dfs(0, self.root)