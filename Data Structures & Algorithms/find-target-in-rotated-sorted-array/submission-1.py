class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        
        while l <= r:
            print((l,r))
            m = (l + r) // 2
            if nums[m] == target:
                return m
            elif nums[m] > target:
                if nums[r] < nums[m] and nums[r] >= target:
                    l = m + 1
                else:
                    r = m - 1
            else:
                if nums[r] > nums[m] and target > nums[r]:
                    r = m - 1
                else:
                    l = m + 1
  
        return -1