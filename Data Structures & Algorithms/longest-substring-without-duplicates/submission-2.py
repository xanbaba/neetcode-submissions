class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # if len(s) <= 1:
        #     return len(s)

        l, r, best = 0, 0, 0
        freq = defaultdict(int)
        while r < len(s):
            freq[s[r]] += 1
            if freq[s[r]] > 1:
                while freq[s[r]] != 1:
                    freq[s[l]] -= 1
                    l += 1
            best = max(best, r - l + 1)
            r += 1
        
        return best