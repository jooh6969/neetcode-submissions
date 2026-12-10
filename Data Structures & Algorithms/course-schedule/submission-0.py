class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # prereq = [a, b], where b is the pre-req of a
        # if every course has a pre-req, then its not possible
        # [0, 1] [2, 3] [3, 2] 
        # if there are any loops, then i can't clear the list of courses anymore
        visited = set()
        adj = {i: [] for i in range(numCourses)}
        for a, b in prerequisites:
            adj[b].append(a)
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
            return False
        for course in range(numCourses):
            if dfs(course):
                return False
        return True
