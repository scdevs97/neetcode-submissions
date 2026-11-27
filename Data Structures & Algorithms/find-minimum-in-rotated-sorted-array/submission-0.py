class Solution:
    def binarySearch(self, nums, start, end):
        if start == end:
            return start

        middle = (start + end) // 2
        #look for greatest number in array
        if nums[middle] > nums[end]:
            return self.binarySearch(nums, middle, end - 1)
        elif nums[middle] >= nums[start]:
            return end
        else:
            return self.binarySearch(nums, start, middle - 1)
        
    
    def findMin(self, nums: List[int]) -> int:
        maxIndex = self.binarySearch(nums, 0, len(nums) - 1)
        minIndex = (maxIndex + 1) % len(nums)
        return nums[minIndex]