class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        LAND = (2 ** 31) - 1
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        visited = set()
        dirs = [
            (1, 0), 
            (-1, 0),
            (0, 1),
            (0, -1)
        ]
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r, c))
        distance = 1
        while queue:
            for _ in range(len(queue)):
                row, col = queue.popleft()
                for dr, dc in dirs:
                    nr = row + dr
                    nc = col + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if grid[nr][nc] == LAND:
                            grid[nr][nc] = distance
                            queue.append((nr, nc))
            distance += 1
            # alternatively, i can use the neighbour's value and increment by 1 to obtain this
        
