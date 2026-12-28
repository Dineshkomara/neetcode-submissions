class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # ensure nums1 is smaller
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        n1, n2 = len(nums1), len(nums2)
        total = n1 + n2
        half = total // 2
        
        left, right = 0, n1
        while True:
            i = (left + right) // 2   # partition index for nums1
            j = half - i              # partition index for nums2
            
            left1 = nums1[i-1] if i > 0 else float("-inf")
            right1 = nums1[i] if i < n1 else float("inf")
            left2 = nums2[j-1] if j > 0 else float("-inf")
            right2 = nums2[j] if j < n2 else float("inf")
            
            if left1 <= right2 and left2 <= right1:
                if total % 2:
                    return min(right1, right2)
                return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                right = i - 1
            else:
                left = i + 1



        