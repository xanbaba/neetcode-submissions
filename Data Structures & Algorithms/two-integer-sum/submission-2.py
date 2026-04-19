class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      vals = {}

      for i, n in enumerate(nums):
        comp = target - n
        if comp in vals:
          return [vals[comp], i]
        vals[n] = i
