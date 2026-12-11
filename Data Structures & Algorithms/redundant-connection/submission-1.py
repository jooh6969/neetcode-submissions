class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = list(range(n + 1))
        print(parent)
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(u, v):
            rootU = find(u)
            rootV = find(v)
            parent[rootV] = rootU
            return
        for u, v in edges:
            if find(u) == find(v):
                return [u, v]
            else:
                union(u, v)
        