class Solution:
    def findMin(self, nums: List[int]) -> int:
        minimum = float("inf")

        l = 0
        r = len(nums) - 1

        if nums[l] <= nums[r]:
            return nums[l]

        while l <= r:
            m = (l + r) // 2

            minimum = min(minimum, nums[m])

            if nums[m] > nums[len(nums) - 1]:
                l = m + 1
            elif nums[m] < nums[0]:
                r = m - 1
        
        return int(minimum)