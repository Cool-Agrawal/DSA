class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        d = {}
        for i in range(len(nums)):
            d[nums[i]] = i
        for i,j in operations:
            idx = d[i]
            nums[idx] = j
            d[j] = idx
        return nums