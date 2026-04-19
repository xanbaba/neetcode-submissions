class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = -1
        for i, h in enumerate(heights):
            w = 1

            j = i - 1
            while j >= 0 and heights[j] >= h:
                w += 1
                j -= 1
            
            k = i + 1
            while k < len(heights) and heights[k] >= h:
                w += 1
                k += 1
            
            area = w * h
            res = max(res, area)
        
        return res
