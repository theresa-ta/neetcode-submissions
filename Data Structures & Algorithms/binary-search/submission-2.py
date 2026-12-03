class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = l + (r - l) // 2

            if nums[m] == target:
                return m #accidently did return target. this wouldnt work bc return target returns the value vs return returns the index and we need the index. 
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1
        
        return -1