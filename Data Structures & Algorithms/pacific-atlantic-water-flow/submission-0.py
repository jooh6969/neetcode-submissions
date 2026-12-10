class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ans = []
        rows = len(heights)
        cols = len(heights[0])
        dirs = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]
        pacific_queue = deque()
        atlantic_queue = deque()
        visited_pacific = set()
        visited_atlantic = set()
        for i in range(cols):
            pacific_queue.append((0, i))
            visited_pacific.add((0, i))
            atlantic_queue.append((rows - 1, i))
            visited_atlantic.add((rows - 1, i))
        for i in range(1, rows):
            pacific_queue.append((i, 0))
            visited_pacific.add((i, 0))
            atlantic_queue.append((i - 1, cols - 1))
            visited_atlantic.add((i - 1, cols - 1))
        while pacific_queue:
            row, col = pacific_queue.popleft()
            for dr, dc in dirs:
                nr = dr + row
                nc = dc + col
                if 0 <= nr < rows and 0 <= nc < cols:
                    if (nr, nc) not in visited_pacific and heights[nr][nc] >= heights[row][col]:
                        pacific_queue.append((nr, nc))
                        visited_pacific.add((nr, nc))
        while atlantic_queue:
            row, col = atlantic_queue.popleft()
            for dr, dc in dirs:
                nr = dr + row
                nc = dc + col
                if 0 <= nr < rows and 0 <= nc < cols:
                    if (nr, nc) not in visited_atlantic and heights[nr][nc] >= heights[row][col]:
                        atlantic_queue.append((nr, nc))
                        visited_atlantic.add((nr, nc))
        # & is the intersection operator for sets, can't use and here
        for r, c in visited_pacific & visited_atlantic:
            ans.append([r, c])
        return ans

        
