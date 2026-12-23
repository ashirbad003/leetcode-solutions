class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26   # last[c] = last index where char c was seen
        cur = 0            # sum of appeals of substrings ending at current index
        ans = 0
        for i, ch in enumerate(s):
            c = ord(ch) - ord('a')
            cur += i - last[c]
            last[c] = i
            ans += cur
        return ans