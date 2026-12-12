class Trie:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.words = set()

class Solution:
    def trieCreation(self, words):
        node = root = Trie()
        for word in words:
            node = root
            for ch in word:
                if ch not in node.children:
                    node.children[ch] = Trie()
                node = node.children[ch]
            node.is_end = True
            node.words.add(word)
        return root
    
    def printTrie(self, root):
        node = root
        res = set()
        def dfs(node):
            nonlocal res
            # print(node.children, node.is_end, node.words)
            if not node.children:
                return
            if node.is_end:
                # print("end", node)
                [res.add(i) for i in node.words]

            for (i, j) in node.children.items():
                dfs(j)
        dfs(root)
        # print(res)


            
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = self.trieCreation(words)

        res = set()

        self.printTrie(trie)
        
        def backtrack(r, c, node):
            nonlocal res
            if node.is_end == True:
                [res.add(i) for i in node.words]

            if r < 0 or c < 0 or r >= len(board) or c>=len(board[0]) or board[r][c] not in node.children:
                return False
            
            ch = board[r][c]
            board[r][c] = "#"
            found = backtrack(r+1, c, node.children[ch]) or backtrack(r-1, c, node.children[ch]) or backtrack(r, c+1, node.children[ch]) or backtrack(r, c-1, node.children[ch])
            board[r][c] = ch

        
        for r in range(len(board)):
            for c in range(len(board[0])):
                backtrack(r, c, trie)

        return list(res)


        