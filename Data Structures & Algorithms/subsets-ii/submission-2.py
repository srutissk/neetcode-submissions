class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        """
        #brute force
        res = set()
        def backtrack(i, subset):
            if i == len(nums):
                res.add(tuple(subset))
                return
            subset.append(nums[i])
            backtrack(i + 1, subset)
            subset.pop()
            backtrack(i + 1, subset)
        nums.sort()
        backtrack(0, [])
        return [list(s) for s in res]
        """
        """
        #2) backtracking
        nums.sort()
        res = []
        def backtrack(i, subset):
            res.append(subset[::])
            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j - 1]:
                    continue
                subset.append(nums[j])
                backtrack(j + 1, subset)
                subset.pop()

        backtrack(0, [])
        return res
        """
        #3) iteration
        nums.sort()
        res = [[]]
        prev_Idx = idx = 0
        for i in range(len(nums)):
            idx = prev_idx if i >= 1 and nums[i] == nums[i - 1] else 0
            prev_idx = len(res)
            for j in range(idx, prev_idx):
                temp = res[j].copy()
                temp.append(nums[i])
                res.append(temp)
        return res