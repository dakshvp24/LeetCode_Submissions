class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        n=len(nums)
        cur_max=0
        for i in range(k):
            cur_max+=nums[i]
        max_cur=cur_max/k
        for i in range(k,n):
            cur_max+=nums[i]
            cur_max-=nums[i-k]
            avg=cur_max/k
            max_cur=max(max_cur,avg)
        return max_cur
