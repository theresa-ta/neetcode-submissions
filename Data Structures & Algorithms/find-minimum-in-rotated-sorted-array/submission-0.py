class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            m = l + (r - l) // 2

            if nums[m] > nums[r]:
                l = m + 1      # min is in the right half (after m)
            else:
                r = m          # m could be the min, keep it

        return nums[l]