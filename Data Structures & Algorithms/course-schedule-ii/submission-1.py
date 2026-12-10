class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        ans = []
        visited = set()
        adj = {i: [] for i in range(numCourses)}
        for a, b in prerequisites:
            adj[a].append(b)
        visiting = set()
        visited = set()
        def dfs(node):
            if node in visiting:
                return True
            # cannot be part if cycle if added to visited
            if node in visited:
                return False
            visiting.add(node)
            for neighbor in adj[node]:
                if dfs(neighbor):
                    return True
            visiting.remove(node)
            visited.add(node)
            ans.append(node)
            return False
        for course in range(numCourses):
            if dfs(course):
                return []
        return ans