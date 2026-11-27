class WordDictionary:

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]

        node['#'] = True
        

    def search(self, word: str) -> bool:
        def dfs(j, root):
            cur = root

            for char in range(j, len(word)):
                c = word[char]

                if c == '.':
                    for key, items in cur.items():
                        if key != '#':
                            if dfs(char + 1, items):
                                return True
                    return False

                else:
                    if c not in cur:
                        return False
                    cur = cur[c]
            return '#' in cur
        return dfs(0, self.root)
        
