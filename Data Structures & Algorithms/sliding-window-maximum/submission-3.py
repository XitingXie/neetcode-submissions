import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        res = []
        # list_in_window = nums[0:k]
        # heap = [(-num,i) for num, i in enumerate(nums)]
        # heapq.heapify(heap)
        # value, index = heapq.heappop(heap)
        # res.append(-value)
        # prev_max_value = -value
        # prev_max_pos = i
        prev_max_pos = -1
        prev_max_value = -1
        for i in range(len(nums)-k+1):
            # print("prev_max_pos: ", prev_max_pos)
            # print("prev_max_value: ", prev_max_value)
            if prev_max_pos>=i:
                if nums[i+k-1]>prev_max_value:
                    prev_max_value = nums[i+k-1]
                    prev_max_pos = i+k-1
                res.append(prev_max_value)
                
            else:
                # print("nums part: ", nums[i:i+k])
                heap = [(-num,j) for j, num in enumerate(nums[i:i+k])]
                heapq.heapify(heap)
                # print("heap: ", heap)
                value, index = heapq.heappop(heap)
                # print("max_value: ", -value, "index: ", index+i)
                res.append(-value)
                prev_max_value = -value
                prev_max_pos = index+i
        
        return res


        