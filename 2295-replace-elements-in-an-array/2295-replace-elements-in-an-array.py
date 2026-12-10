class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # value -> index mapping
        pos = {v: i for i, v in enumerate(nums)}

        for old, new in operations:
            idx = pos.pop(old)   # old value ki index nikalo
            nums[idx] = new      # wahan naya value likho
            pos[new] = idx       # naye value ki index map mein daalo

        return nums