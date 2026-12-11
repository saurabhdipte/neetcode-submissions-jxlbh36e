class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1:
            return False
        par=[i for i in range(n)]
        rank=[1]*n
        def find(node):
            res = node
            while res!=par[res]:
                res = par[res]
            return res
        def union(n1,n2):
            p1,p2=find(n1),find(n2)
            if p1==p2:
                return False
            if rank[p1]>rank[p2]:
                par[p2]=p1
                rank[p1]+=rank[p2]
            else:
                par[p1]=p2
                rank[p2]+=rank[p1]
            return True
        for u,v in edges:
            if union(u,v)==False:
                return False
        return True