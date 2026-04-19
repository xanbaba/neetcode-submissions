class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      vals = {}
      for i, num in enumerate(nums):
        for j in vals:
          if vals[j] + num == target:
            return ([i, j] if i < j else [j, i])
        vals[i] = num
