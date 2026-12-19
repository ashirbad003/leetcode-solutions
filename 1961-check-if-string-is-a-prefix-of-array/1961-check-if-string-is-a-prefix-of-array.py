from typing import List

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i = 0  # current position in s
        for w in words:
            # the next word must match s exactly at position i
            if not s.startswith(w, i):
                return False
            i += len(w)
            if i == len(s):
                return True
        return False