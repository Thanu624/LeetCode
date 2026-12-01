class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:

        low = 0
        high = len(mat) - 1

        while low <= high:

            
            mid = (low + high) // 2

         
            max_col = 0

            for j in range(len(mat[mid])):
                if mat[mid][j] > mat[mid][max_col]:
                    max_col = j

            current = mat[mid][max_col]

           
            if mid == 0:
                top = -1
            else:
                top = mat[mid - 1][max_col]

            if mid == len(mat) - 1:
                bottom = -1
            else:
                bottom = mat[mid + 1][max_col]

           
            if current > top and current > bottom:
                return [mid, max_col]

            
            elif top > current:
                high = mid - 1


            else:
                low = mid + 1