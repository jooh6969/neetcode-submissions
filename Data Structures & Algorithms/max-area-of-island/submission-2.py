class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dirs = [
            (0, -1),
            (0, 1),
            (1, 0),
            (-1, 0)
        ]
        queue = deque()
        visited = set()
        maxArea = 0
        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited and grid[r][c] == 1:
                    queue.append((r, c))
                    visited.add((r, c))
                    currArea = 1
                    while queue:
                        row, col = queue.popleft()
                        for dr, dc in dirs:
                            nr = row + dr
                            nc = col + dc
                            if 0 <= nr < rows and 0 <= nc < cols:
                                if (nr, nc) not in visited and grid[nr][nc] == 1:
                                    queue.append((nr, nc))
                                    visited.add((nr, nc))
                                    currArea += 1
                    maxArea = max(maxArea, currArea)
        return maxArea