from collections import deque
import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        if not nums or k <= 0:
            return []

        dq: deque[int] = deque()  # 存储下标，保证对应 nums 的值单调递减
        res: list[int] = []

        for i, val in enumerate(nums):
            # 1. 移除已滑出窗口左边界（i - k + 1）的队头下标
            while dq and dq[0] < i - k + 1:
                dq.popleft()

            # 2. 维护单调递减：队尾元素若小于等于当前值，未来不可能成为最大值，弹出
            while dq and nums[dq[-1]] <= val:
                dq.pop()

            # 3. 当前下标入队
            dq.append(i)

            # 4. 窗口形成后（i >= k - 1），队头即为当前窗口最大值
            if i >= k - 1:
                res.append(nums[dq[0]])

        return res

        