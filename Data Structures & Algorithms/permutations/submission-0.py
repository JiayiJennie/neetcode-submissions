class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(perm, candidates):
            if not nums:
                res.append(perm.copy())
                return
            
            for i,n in enumerate(candidates):
                perm.append(n)
                candidates.remove(n)
                dfs(perm, candidates)
                perm.pop()
                candidates.insert(i, n)
                

        
        dfs([], nums)
        return res

        