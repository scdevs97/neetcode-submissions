class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        totalLength = len(nums1) + len(nums2)
        medianPos = (totalLength - 1) // 2 #position of the first (if two) numbers to be considered for the median

        p1 = 0
        p2 = 0

        firstMedian = 0
        for i in range(totalLength):
            if p1 < len(nums1) and (p2 >= len(nums2) or nums1[p1] < nums2[p2]):
                num = nums1[p1]
                p1 += 1
            else:
                num = nums2[p2]
                p2 += 1
            
            if i == medianPos:
                if totalLength % 2 == 1:
                    return num
                else:
                    firstMedian = num
            elif i == medianPos + 1:
                return (firstMedian + num) / 2
            
        
