class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = set()
        count = 0

        for i in range(len(hamsters)):
            if hamsters[i] == 'H':
                if i - 1 in buckets:
                    continue

                if i + 1 < len(hamsters) and hamsters[i + 1] == '.':
                    buckets.add(i + 1)
                    count += 1
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets.add(i - 1)
                    count += 1
                else:
                    return -1

        return count