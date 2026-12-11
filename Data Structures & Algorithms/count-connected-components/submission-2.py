class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        rank=[1]*n
        par=[i for i in range(n)]
        def find(node):
            res = node
            while res!=par[res]:
                res = par[res]
            return res
        def union(n1,n2):
            p1,p2=find(n1),find(n2)
            if p1==p2:
                return 0
            if rank[p1]>rank[p2]:
                par[p2]=p1
                rank[p1]+=rank[p2]
            else:
                par[p1]=p2
                rank[p1]+=rank[p1]
            return 1
        ans = n
        for u,v in edges:
            ans-=union(u,v)
        return ans