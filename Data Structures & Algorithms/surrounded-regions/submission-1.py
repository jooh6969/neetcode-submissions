class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        queue = deque()
        visited = set()
        dirs = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]
        for i in range(cols):
            if board[0][i] == 'O':
                queue.append((0, i))
                visited.add((0, i))
            if board[rows -1][i] == 'O':
                queue.append((rows - 1, i))
                visited.add((rows - 1, i))
        for i in range(1, rows - 1):
            if board[i][0] == 'O':
                queue.append((i, 0))
                visited.add((i, 0))
            if board[i][cols - 1] == 'O':
                queue.append((i, cols - 1))
                visited.add((i, cols - 1))
        while queue:
            row , col = queue.popleft()
            for dr, dc in dirs:
                nr = dr + row
                nc = dc + col
                if 0 <= nr < rows and 0 <= nc < cols:
                    if (nr, nc) not in visited and board[nr][nc] == 'O':
                        queue.append((nr, nc))
                        visited.add((nr, nc))
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O' and (r, c) not in visited:
                    board[r][c] = 'X'


        