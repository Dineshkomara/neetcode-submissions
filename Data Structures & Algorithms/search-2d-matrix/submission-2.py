class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top,down=0,len(matrix)-1
        def bs(a,target):
            right=len(a)-1
            left=0
            while left <=right:
                mid= left + (right-left)//2
                if a[mid] < target:
                    left = mid +1
                elif a[mid] > target:
                    right=mid-1
                elif a[mid]==target:
                    return True
            return False
        while top <= down:
            mid = (top + down)//2
            if matrix[mid][0] > target:
                down = mid-1
            elif matrix[mid][-1] < target:
                top = mid+1
            else:
                break
        if not (top<=down):
            return False
        mid = (top+down)//2
        return bs(matrix[mid],target)
        
