class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        #we have to do row = and col = so we can determine the size of the matrix regardless of what the input is. for the problem, row = 3 and col = 4. if we did row = 3 and col = 4, thats hardcoding. if we did row = len(matrix) and col = len(matrix[0]) then we are doing dynamic approach that lets us reuse it to convert any 2d matrix regardless of size into 1d. 

        l, r = 0, rows * cols - 1 #cant do len(matrix) - 1 because this will give us len of row. flattening 2d = we need number of elements & to do this we must row * col

        while l <= r:
            m = l + (r - l) // 2

            row = m // cols
            col = m % cols
            val = matrix[row][col] 
            #we divide by cols bc the # of cols determine how many elements fit in each row
            #this 3 line ties our 1d matrix use to search to the 2d matrix given


            if val == target:
                return True

            elif val < target:
                l = m + 1

            else: 
                r = m - 1

        return False