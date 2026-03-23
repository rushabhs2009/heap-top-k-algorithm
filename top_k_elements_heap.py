import heapq

def top_k_elements(nums,k):
    min_heap=[]

    for n in nums:
        heapq.heappush(min_heap,n)

        if len(min_heap)>k:
            heapq.heappop(min_heap)
    
    return min_heap

if __name__ == "__main__":
    nums = [3, 2, 1, 5, 6, 4]
    k = 2
    print("Input:", nums)
    print("Top K elements:", top_k_elements(nums, k))