class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        """
        #brute force
        res = set()
        candidates.sort()

        def generate_subsets(i, curr, total):
            if total == target:
                res.add(tuple(curr))
                return
            if total > target or i == len(candidates):
                return
            
            curr.append(candidates[i])
            generate_subsets(i + 1, curr, total + candidates[i])
            curr.pop()
            generate_subsets(i + 1, curr, total)
        
        generate_subsets(0, [], 0)
        return [list(combination) for combination in res]
        """
        res = []
        candidates.sort()
        def dfs(idx, path, curr):
            if curr == target:
                res.append(path.copy())
                return
            for i in range(idx, len(candidates)):
                if i > idx and candidates[i] == candidates[i - 1]:
                    continue
                if curr + candidates[i] > target:
                    break
                
                path.append(candidates[i])
                dfs(i + 1, path, curr + candidates[i])
                path.pop()
        dfs(0, [], 0)
        return res
