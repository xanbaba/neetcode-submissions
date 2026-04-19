class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        result = []
        for i, n in enumerate(nums[:-2]):
            nums2 = sorted(nums[(i + 1):])
            l = 0
            r = len(nums2) - 1

            while l < r:
                sum_ = nums2[l] + nums2[r]
                if sum_ == -n:
                    triplet = sorted([n, nums2[l], nums2[r]])
                    if triplet not in result:
                        result.append(triplet)
                if sum_ > -n:
                    r -= 1
                else:
                    l += 1
        return result