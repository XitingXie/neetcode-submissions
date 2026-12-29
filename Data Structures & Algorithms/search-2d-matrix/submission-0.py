class Solution:

    def _binary_search(self, row:List[int], target: int)->int:
        start,end = 0, len(row)-1
        while start<end:
            m = start + int((end-start)/2)
            if row[m]> target:
                end = m-1
            elif row[m] < target:
                start = m + 1
            else:
                return m
        return start

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        first_column = [matrix[i][0] for i in range(len(matrix)) ]

        row_index = self._binary_search(first_column, target)
        if matrix[row_index][0] < target:
            column_index = self._binary_search(matrix[row_index], target)
            if matrix[row_index][column_index] == target:
                return True
            else:
                return False
        elif matrix[row_index][0] > target:
            if row_index>0:
                column_index = self._binary_search(matrix[row_index-1], target)
                if matrix[row_index-1][column_index] == target:
                    return True
                else:
                    return False
            else:
                return False
        else:
            return True





        