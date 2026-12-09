from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # allowed[c] = characters that sub's c can be replaced with
        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)

        # pos[c] = bitmask of indices in s where character c appears
        pos = defaultdict(int)
        for i, ch in enumerate(s):
            pos[ch] |= 1 << i

        n, m = len(s), len(sub)
        # bit i set means start index i is still a possible match
        result = (1 << (n - m + 1)) - 1

        for j, ch in enumerate(sub):
            # characters of s acceptable at sub[j]: ch itself, or any replacement of ch
            ok_mask = pos[ch]
            for rep in allowed[ch]:
                ok_mask |= pos[rep]
            # for start i, we need s[i + j] to be acceptable, so shift right by j
            result &= ok_mask >> j
            if result == 0:
                return False

        return result != 0