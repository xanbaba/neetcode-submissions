class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      vals = {}

      for i, n in enumerate(nums):
        comp = target - n
        if comp in vals:
          return [
            min(i, vals[comp]),
            max(i, vals[comp])
          ]
        vals[n] = i
