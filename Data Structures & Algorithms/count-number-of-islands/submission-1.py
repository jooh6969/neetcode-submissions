class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dirs = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]
        visited = set()
        queue = deque()
        islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '0':
                    continue
                if (r, c) not in visited:
                    queue.append((r, c))
                    visited.add((r, c))
                    while queue:
                        row, col = queue.popleft()
                        for dr, dc in dirs:
                            nr = row + dr
                            nc = col + dc
                            if 0 <= nr < rows and 0 <= nc < cols:
                                if grid[nr][nc] == '1' and (nr, nc) not in visited:
                                    queue.append((nr, nc))
                                    visited.add((nr, nc))
                    islands += 1
        return islands