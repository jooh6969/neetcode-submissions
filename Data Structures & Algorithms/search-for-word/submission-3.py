class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        path =[]
        queue = deque()
        starting = word[0]   
        rows = len(board)
        cols = len(board[0])
        dirs = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == starting:
                    queue.append((r, c))
        def backtrack(r, c):
            if not (0 <= r < rows and 0 <= c < cols):
                return False
            if (r, c) in visited:
                return False
            # pruning, if the character doesn't match, just skip this branch
            if board[r][c] != word[len(path)]:
                return False
            visited.add((r, c))
            curr = board[r][c]
            path.append(curr)
            if len(path) == len(word):
                if "".join(path) == word:
                    return True
            for dr, dc in dirs:
                nr = dr + r
                nc = dc + c
                if backtrack(nr, nc):
                    return True
            path.pop()
            visited.remove((r, c))
            return False
        while queue:
            row, col = queue.pop()
            visited = set()
            if backtrack(row, col):
                return True
        return False