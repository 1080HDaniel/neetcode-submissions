class WordDictionary:

    def __init__(self):
        self.jon = PrefixTree()

    def addWord(self, word: str) -> None:
        self.jon.insert(word)

    def search(self, word: str) -> bool:
        def dfs(j, root):
            cur = root

            for i in range(j, len(word)):
                c = word[i]

                if c == ".":
                    for key, child in cur.items():
                        if key != "#":
                            if dfs(i + 1, child):
                                return True
                    return False

                else:
                    if c not in cur:
                        return False
                    cur = cur[c]
            return "#" in cur
        return dfs(0, self.jon.root)
        
class PrefixTree:

    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        
        node['#'] = True


    def search(self, word: str) -> bool:
        node = self.root

        for char in word:
            if char not in node:
                return False
            node = node[char]

        return '#' in node


    def startsWith(self, prefix: str) -> bool:
        node = self.root

        for char in prefix:
            if char not in node:
                return False
            node = node[char]

        return True
        
        