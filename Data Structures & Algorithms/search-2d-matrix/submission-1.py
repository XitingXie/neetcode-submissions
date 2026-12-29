from bisect import bisect_left
from typing import List

class Solution:

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        # 1. 找到第一个首元素 > target 的行，则目标只可能在前一行
        first_col = [row[0] for row in matrix]
        row_idx = bisect_left(first_col, target)

        if row_idx < len(matrix) and matrix[row_idx][0] == target:
            return True
        if row_idx == 0:
            return False

        row = matrix[row_idx - 1]
        # 2. 在候选行内做下界二分，再显式校验越界和相等
        col_idx = bisect_left(row, target)
        return col_idx < len(row) and row[col_idx] == target