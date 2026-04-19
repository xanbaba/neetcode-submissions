class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) == 1:
            return 0

        res = 0
        prefixes = [height[0]]
        suffixes = [height[len(height) - 1]]

        max_prefix = height[0]
        for i in range(1, len(height)):
            n = height[i]
            max_prefix = max(n, max_prefix)
            prefixes.append(max_prefix)

        max_suffix = height[len(height) - 1]
        for i in range(len(height) - 2, -1, -1):
            n = height[i]
            max_suffix = max(n, max_suffix)
            suffixes.insert(0, max_suffix)
        
        for i in range(len(height) - 1):
            n = height[i]
            trapped_water = min(prefixes[i], suffixes[i]) - height[i]
            if trapped_water < 0:
                continue
            res += trapped_water
        
        return res

        

