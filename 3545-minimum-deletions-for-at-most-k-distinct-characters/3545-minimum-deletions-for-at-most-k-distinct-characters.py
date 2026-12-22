from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())   # frequency of each distinct character, ascending
        to_remove = max(0, len(freqs) - k)    # how many distinct characters must go
        return sum(freqs[:to_remove])         # delete the rarest characters entirely