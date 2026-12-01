import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        res = []
        # list_in_window = nums[0:k]
        heap = [(-num,i) for i, num in enumerate(nums[:k])]
        heapq.heapify(heap)
        
        res.append(-heap[0][0])
        prev_max_value = -heap[0][0]
        prev_max_pos = heap[0][1]
        # prev_max_pos = -1
        # prev_max_value = -1
        for i in range(1,len(nums)-k+1):
            # print("prev_max_pos: ", prev_max_pos)
            # print("prev_max_value: ", prev_max_value)
            while heap and heap[0][1]<i:
                # heap = [(-num,j) for j, num in enumerate(nums[i:i+k])]
                # heapq.heapify(heap)
                # print("heap: ", heap)
                    heapq.heappop(heap)
            
                # print("max_value: ", -value, "index: ", index+i)
            heapq.heappush(heap,(-nums[i+k-1], i+k-1))
                
            res.append(-heap[0][0])
            prev_max_value = -heap[0][0]
            prev_max_pos = heap[0][1]
        
        return res

        