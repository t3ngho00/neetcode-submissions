# - Initialize: Each element starts in its own group, with itself as its parent and a rank of 0.
# - Find: Follow parent links to find an element’s group leader (root), while shortening paths for faster future searches.
# - Union: Find the roots of two elements. If they already share a root, return False. Otherwise, merge their groups by attaching the lower-rank root to the higher-rank root. If ranks are equal, choose one root and increase its rank by 1. Return True.
class UnionFind:
    def __init__(self, n):
        self.par = {}
        self.rank = {}
        for i in range(n):
            self.par[i] = i
            self.rank[i] = 0
    
    def find(self, node):
        p = self.par[node]
        while p != self.par[p]:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p

    def union(self, node1, node2):
        p1, p2 = self.find(node1), self.find(node2)
        if p1 == p2:
            return False
        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
        elif self.rank[p2] > self.rank[p1]:
            self.par[p1] = p2
        else:
            self.par[p1] = p2
            self.rank[p2] += 1
        return True


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        unioned = UnionFind(n)
        res = n
        for node1, node2 in edges:
            if unioned.union(node1, node2):
                res -= 1
        return res
        