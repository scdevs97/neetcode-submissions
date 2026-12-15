class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        totalLength = len(nums1) + len(nums2)

        l = 0
        r = len(nums1)

        while l < r:
            print((l,r))
            i = (l + r) // 2 
            j = totalLength // 2 - i 

            if j < 0 or (i > 0 and j < len(nums2) and nums1[i-1] > nums2[j]):
                r = i - 1
            elif j > len(nums2) or (j > 0 and nums1[i] < nums2[j-1]):
                l = i + 1
            else:
                break;
        print((l,r))
        i = (l + r) // 2 
        j = totalLength // 2 - i 
        
        print((i,j))
        if i == len(nums1):
            firstMedian = nums2[j]
        elif j == len(nums2):
            firstMedian = nums1[i]
        else:
            firstMedian = min(nums1[i], nums2[j])
            
        if totalLength % 2 == 1:
            return firstMedian
        else:
            if i == 0:
                secondMedian = nums2[j-1]
            elif j == 0:
                secondMedian = nums1[i-1]
            else:
                secondMedian = max(nums1[i-1], nums2[j-1]) 
            return (firstMedian + secondMedian) / 2
