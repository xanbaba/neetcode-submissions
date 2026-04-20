class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, max_freq, max_len, cur_sum, freqs = 0, 0, 0, 0, defaultdict(int)

        for r, c in enumerate(s):
            freqs[c] += 1
            cur_sum += 1
            max_freq = max(max_freq, freqs[c])

            while cur_sum - max_freq > k:
                freqs[s[l]] -= 1
                cur_sum -= 1
                l += 1

            max_len = max(max_len, r - l + 1)
        
        return max_len