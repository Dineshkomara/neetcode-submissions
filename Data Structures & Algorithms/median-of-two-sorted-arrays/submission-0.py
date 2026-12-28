class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        f=(len(nums1)+len(nums2))%2
        n,m=len(nums1),len(nums2)
        i,j=0,0
        res=[]
        while i < n and j < m:
            if nums1[i] < nums2[j]:
                res.append(nums1[i])
                i+=1
            else:
                res.append(nums2[j])
                j+=1
        if i==n:
            res.extend(nums2[j:])
        else:
            res.extend(nums1[i:])
        # left1,left2,right1,right2=0,0,len(nums1),len(nums2)
        # while left1 <= right1 and left2 <= right2:
        #     mid1,mid2=(left1+right1)//2,(left2+right2)//2
        #     if nums1[mid1] < nums2[mid2]:
        #         left1=mid1+1
        #         right2=mid2-1
        #     elif nums1[mid1] < nums2[mid2]:
        #         left2=mid2+1
        #         right1=mid1-1
        #     else:
        #             return nums1[mid1]
        if f:
            return res[(n+m)//2]
        else:
            return (res[(n+m)//2]+res[(n+m)//2 -1])/2
        