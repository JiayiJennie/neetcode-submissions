class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def dfs(i, comb, total, no):
            if target == total:
                res.append(comb.copy())
                return
            if total > target or i > len(candidates)-1:
                return
    
            # not add candidates[i]
            dfs(i+1, comb, total, candidates[i])
            
            # add candidates[i]
            if candidates[i] != no:
                comb.append(candidates[i])
                dfs(i+1, comb, total+candidates[i], no)
                comb.pop()

        dfs(0, [], 0, 0)
        return res